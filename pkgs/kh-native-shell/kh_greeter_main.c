#include "kh_core.h"
#include "kh_render.h"
#include "wlr-layer-shell-unstable-v1-client-protocol.h"

#include <poll.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <unistd.h>
#include <wayland-client.h>
#include <xkbcommon/xkbcommon.h>

typedef struct {
    struct wl_display *display;
    struct wl_compositor *compositor;
    struct wl_shm *shm;
    struct zwlr_layer_shell_v1 *layer_shell;
    struct wl_seat *seat;
    struct wl_keyboard *keyboard;
    struct wl_surface *surface;
    struct zwlr_layer_surface_v1 *layer;
    struct wl_buffer *buffer;
    uint32_t *pixels;
    struct xkb_context *xkb_ctx;
    struct xkb_keymap *xkb_keymap;
    struct xkb_state *xkb_state;
    KhPalette pal;
    KhGreeterState gr;
    int configured;
    int dirty;
} KhGreeterApp;

static void layer_configure(void *data, struct zwlr_layer_surface_v1 *ls, uint32_t serial, uint32_t w, uint32_t h) {
    KhGreeterApp *app = (KhGreeterApp *)data;
    (void)w; (void)h;
    zwlr_layer_surface_v1_ack_configure(ls, serial);
    app->configured = 1;
    app->dirty = 1;
}

static void layer_closed(void *data, struct zwlr_layer_surface_v1 *ls) {
    KhGreeterApp *app = (KhGreeterApp *)data;
    (void)ls;
    app->gr.done = 1;
}

static const struct zwlr_layer_surface_v1_listener layer_listener = {
    .configure = layer_configure,
    .closed = layer_closed,
};

static int greetd_transact(int fd, const char *req_json, char *resp_json, size_t resp_cap) {
    uint8_t wire[1024];
    size_t wlen = 0, cons = 0;
    ssize_t r;
    if (kh_greetd_pack(req_json, wire, sizeof(wire), &wlen) != 0) return -1;
    if (write(fd, wire, wlen) != (ssize_t)wlen) return -1;
    r = read(fd, wire, sizeof(wire));
    if (r <= 0) return -1;
    return kh_greetd_unpack(wire, (size_t)r, resp_json, resp_cap, &cons);
}

static void json_escape(const char *src, char *dst, size_t cap) {
    size_t j = 0;
    if (!cap) return;
    while (src && *src && j + 1 < cap) {
        unsigned char c = (unsigned char)*src++;
        if (c == '"' || c == '\\') {
            if (j + 2 >= cap) break;
            dst[j++] = '\\';
            dst[j++] = (char)c;
        } else if (c >= 0x20) {
            dst[j++] = (char)c;
        }
    }
    dst[j] = '\0';
}

static void submit_login(KhGreeterApp *app) {
    const char *sock = getenv("GREETD_SOCK");
    struct sockaddr_un addr;
    int fd;
    char req[768], resp[512], esc_user[192], esc_pass[320];
    if (!sock || !sock[0]) {
        snprintf(app->gr.status, sizeof(app->gr.status), "NO GREETD SOCKET");
        app->dirty = 1;
        return;
    }
    fd = socket(AF_UNIX, SOCK_STREAM, 0);
    if (fd < 0) return;
    memset(&addr, 0, sizeof(addr));
    addr.sun_family = AF_UNIX;
    snprintf(addr.sun_path, sizeof(addr.sun_path), "%s", sock);
    if (connect(fd, (struct sockaddr *)&addr, sizeof(addr)) < 0) {
        close(fd);
        snprintf(app->gr.status, sizeof(app->gr.status), "GREETD CONNECT ERROR");
        app->dirty = 1;
        return;
    }
    json_escape(app->gr.username, esc_user, sizeof(esc_user));
    snprintf(req, sizeof(req), "{\"type\":\"create_session\",\"username\":\"%s\"}", esc_user);
    if (greetd_transact(fd, req, resp, sizeof(resp)) != 0 || strstr(resp, "\"error\"")) {
        snprintf(app->gr.status, sizeof(app->gr.status), "AUTHENTICATION FAILED");
        close(fd);
        app->dirty = 1;
        return;
    }
    json_escape(app->gr.password, esc_pass, sizeof(esc_pass));
    snprintf(req, sizeof(req), "{\"type\":\"post_auth_message_response\",\"response\":\"%s\"}", esc_pass);
    memset(esc_pass, 0, sizeof(esc_pass));
    if (greetd_transact(fd, req, resp, sizeof(resp)) != 0 || strstr(resp, "\"error\"")) {
        snprintf(app->gr.status, sizeof(app->gr.status), "AUTHENTICATION FAILED");
        app->gr.password_len = 0;
        app->gr.password[0] = '\0';
        close(fd);
        app->dirty = 1;
        return;
    }
    snprintf(req, sizeof(req), "{\"type\":\"start_session\",\"cmd\":[\"niri-session\"]}");
    if (greetd_transact(fd, req, resp, sizeof(resp)) == 0 && strstr(resp, "\"success\"")) {
        app->gr.done = 1;
    } else {
        snprintf(app->gr.status, sizeof(app->gr.status), "SESSION START FAILED");
        app->dirty = 1;
    }
    close(fd);
}

static void kbd_keymap(void *data, struct wl_keyboard *k, uint32_t fmt, int32_t fd, uint32_t size) {
    KhGreeterApp *app = (KhGreeterApp *)data;
    char *map;
    (void)k;
    if (fmt != WL_KEYBOARD_KEYMAP_FORMAT_XKB_V1) { close(fd); return; }
    map = (char *)mmap(NULL, size, PROT_READ, MAP_PRIVATE, fd, 0);
    if (map != MAP_FAILED) {
        if (app->xkb_state) xkb_state_unref(app->xkb_state);
        if (app->xkb_keymap) xkb_keymap_unref(app->xkb_keymap);
        app->xkb_keymap = xkb_keymap_new_from_string(app->xkb_ctx, map, XKB_KEYMAP_FORMAT_TEXT_V1, XKB_KEYMAP_COMPILE_NO_FLAGS);
        app->xkb_state = app->xkb_keymap ? xkb_state_new(app->xkb_keymap) : NULL;
        munmap(map, size);
    }
    close(fd);
}
static void kbd_enter(void *d, struct wl_keyboard *k, uint32_t s, struct wl_surface *sf, struct wl_array *keys) { (void)d; (void)k; (void)s; (void)sf; (void)keys; }
static void kbd_leave(void *d, struct wl_keyboard *k, uint32_t s, struct wl_surface *sf) { (void)d; (void)k; (void)s; (void)sf; }
static void kbd_modifiers(void *d, struct wl_keyboard *k, uint32_t s, uint32_t md, uint32_t ml, uint32_t mg, uint32_t gr) {
    KhGreeterApp *app = (KhGreeterApp *)d;
    (void)k; (void)s;
    if (app->xkb_state) xkb_state_update_mask(app->xkb_state, md, ml, mg, 0, 0, gr);
}
static void kbd_repeat(void *d, struct wl_keyboard *k, int32_t r, int32_t dl) { (void)d; (void)k; (void)r; (void)dl; }

static void kbd_key(void *data, struct wl_keyboard *k, uint32_t serial, uint32_t t, uint32_t key, uint32_t st) {
    KhGreeterApp *app = (KhGreeterApp *)data;
    xkb_keysym_t sym;
    char utf[8];
    int n;
    (void)k; (void)serial; (void)t;
    if (st != WL_KEYBOARD_KEY_STATE_PRESSED || !app->xkb_state) return;
    sym = xkb_state_key_get_one_sym(app->xkb_state, key + 8u);
    if (sym == XKB_KEY_Return || sym == XKB_KEY_KP_Enter) {
        submit_login(app);
        return;
    }
    if (sym == XKB_KEY_BackSpace) {
        if (app->gr.password_len > 0) {
            app->gr.password[--app->gr.password_len] = '\0';
            app->dirty = 1;
        }
        return;
    }
    n = xkb_state_key_get_utf8(app->xkb_state, key + 8u, utf, sizeof(utf));
    if (n == 1 && (unsigned char)utf[0] >= 32 && app->gr.password_len + 1 < sizeof(app->gr.password)) {
        app->gr.password[app->gr.password_len++] = utf[0];
        app->gr.password[app->gr.password_len] = '\0';
        app->dirty = 1;
    }
}

static const struct wl_keyboard_listener kbd_listener = {
    .keymap = kbd_keymap,
    .enter = kbd_enter,
    .leave = kbd_leave,
    .key = kbd_key,
    .modifiers = kbd_modifiers,
    .repeat_info = kbd_repeat,
};

static void seat_caps(void *data, struct wl_seat *seat, uint32_t caps) {
    KhGreeterApp *app = (KhGreeterApp *)data;
    if ((caps & WL_SEAT_CAPABILITY_KEYBOARD) && !app->keyboard) {
        app->keyboard = wl_seat_get_keyboard(seat);
        wl_keyboard_add_listener(app->keyboard, &kbd_listener, app);
    }
}
static void seat_name(void *d, struct wl_seat *s, const char *n) { (void)d; (void)s; (void)n; }
static const struct wl_seat_listener seat_listener = { .capabilities = seat_caps, .name = seat_name };

static void reg_global(void *data, struct wl_registry *reg, uint32_t id, const char *iface, uint32_t ver) {
    KhGreeterApp *app = (KhGreeterApp *)data;
    (void)ver;
    if (strcmp(iface, wl_compositor_interface.name) == 0) {
        app->compositor = (struct wl_compositor *)wl_registry_bind(reg, id, &wl_compositor_interface, 4);
    } else if (strcmp(iface, wl_shm_interface.name) == 0) {
        app->shm = (struct wl_shm *)wl_registry_bind(reg, id, &wl_shm_interface, 1);
    } else if (strcmp(iface, zwlr_layer_shell_v1_interface.name) == 0) {
        app->layer_shell = (struct zwlr_layer_shell_v1 *)wl_registry_bind(reg, id, &zwlr_layer_shell_v1_interface, 1);
    } else if (strcmp(iface, wl_seat_interface.name) == 0) {
        app->seat = (struct wl_seat *)wl_registry_bind(reg, id, &wl_seat_interface, 5);
        wl_seat_add_listener(app->seat, &seat_listener, app);
    }
}
static void reg_remove(void *d, struct wl_registry *r, uint32_t id) { (void)d; (void)r; (void)id; }
static const struct wl_registry_listener reg_listener = { .global = reg_global, .global_remove = reg_remove };

int main(void) {
    KhGreeterApp app;
    FILE *f;
    char jbuf[8192];
    size_t n, sz;
    char tmpl[] = "/tmp/kh-greeter-shm-XXXXXX";
    int fd;
    struct wl_shm_pool *pool;

    memset(&app, 0, sizeof(app));
    snprintf(app.gr.username, sizeof(app.gr.username), "gluppler");
    snprintf(app.gr.status, sizeof(app.gr.status), "SELECT SESSION AND PRESS ENTER");
    f = fopen("/etc/kh-shell/palette.json", "rb");
    if (!f) return 1;
    n = fread(jbuf, 1, sizeof(jbuf) - 1, f);
    fclose(f);
    jbuf[n] = '\0';
    if (kh_palette_load_json(jbuf, &app.pal) != 0) return 1;

    app.xkb_ctx = xkb_context_new(XKB_CONTEXT_NO_FLAGS);
    app.display = wl_display_connect(NULL);
    if (!app.display) return 1;
    wl_registry_add_listener(wl_display_get_registry(app.display), &reg_listener, &app);
    wl_display_roundtrip(app.display);
    if (!app.compositor || !app.shm || !app.layer_shell) return 1;

    sz = 640u * 420u * 4u;
    fd = mkstemp(tmpl);
    if (fd < 0) return 1;
    unlink(tmpl);
    if (ftruncate(fd, (off_t)sz) < 0) { close(fd); return 1; }
    app.pixels = (uint32_t *)mmap(NULL, sz, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (app.pixels == MAP_FAILED) {
        close(fd);
        return 1;
    }
    pool = wl_shm_create_pool(app.shm, fd, (int32_t)sz);
    app.buffer = wl_shm_pool_create_buffer(pool, 0, 640, 420, 640 * 4, WL_SHM_FORMAT_ARGB8888);
    wl_shm_pool_destroy(pool);
    close(fd);

    app.surface = wl_compositor_create_surface(app.compositor);
    app.layer = zwlr_layer_shell_v1_get_layer_surface(app.layer_shell, app.surface, NULL,
                                                      ZWLR_LAYER_SHELL_V1_LAYER_TOP, "kh-greeter");
    zwlr_layer_surface_v1_set_size(app.layer, 640, 420);
    zwlr_layer_surface_v1_set_keyboard_interactivity(app.layer, ZWLR_LAYER_SURFACE_V1_KEYBOARD_INTERACTIVITY_EXCLUSIVE);
    zwlr_layer_surface_v1_add_listener(app.layer, &layer_listener, &app);
    wl_surface_commit(app.surface);
    wl_display_roundtrip(app.display);

    while (!app.gr.done) {
        struct pollfd pfd;
        if (app.configured && app.dirty) {
            kh_render_greeter(&app.gr, &app.pal, app.pixels, 640, 420);
            wl_surface_attach(app.surface, app.buffer, 0, 0);
            wl_surface_damage_buffer(app.surface, 0, 0, 640, 420);
            wl_surface_commit(app.surface);
            app.dirty = 0;
        }
        wl_display_flush(app.display);
        pfd.fd = wl_display_get_fd(app.display);
        pfd.events = POLLIN;
        if (poll(&pfd, 1, 50) > 0 && (pfd.revents & POLLIN)) {
            if (wl_display_dispatch(app.display) < 0) break;
        }
        app.gr.glove_phase += 0.22f;
        app.dirty = 1;
    }
    return 0;
}
