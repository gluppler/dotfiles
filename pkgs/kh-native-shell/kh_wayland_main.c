#include "kh_core.h"
#include "kh_render.h"
#include "wlr-layer-shell-unstable-v1-client-protocol.h"

#include <errno.h>
#include <fcntl.h>
#include <poll.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>
#include <wayland-client.h>
#include <xkbcommon/xkbcommon.h>

typedef struct {
    struct wl_surface *surface;
    struct zwlr_layer_surface_v1 *layer;
    struct wl_buffer *buffer;
    uint32_t *pixels;
    int width;
    int height;
    int configured;
    int visible;
} KhSurface;

typedef struct {
    struct wl_display *display;
    struct wl_registry *registry;
    struct wl_compositor *compositor;
    struct wl_shm *shm;
    struct zwlr_layer_shell_v1 *layer_shell;
    struct wl_seat *seat;
    struct wl_keyboard *keyboard;
    struct xkb_context *xkb_ctx;
    struct xkb_keymap *xkb_keymap;
    struct xkb_state *xkb_state;
    KhPalette pal;
    KhState state;
    KhSurface hud;
    KhSurface cmd_menu;
    KhSurface pause_menu;
    KhSurface situation;
    int niri_fd;
    int ctl_srv_fd;
    int running;
} KhApp;

static KhApp g_app;

static uint64_t now_ms(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000u + (uint64_t)(ts.tv_nsec / 1000000L);
}

static void handle_sigchld(int sig) {
    (void)sig;
    while (waitpid(-1, NULL, WNOHANG) > 0) { }
}

static void spawn_async(const char *cmd) {
    pid_t pid;
    if (!cmd || !cmd[0]) return;
    pid = fork();
    if (pid == 0) {
        setsid();
        execl("/bin/sh", "sh", "-c", cmd, (char *)NULL);
        _exit(127);
    }
}

static int create_shm_file(size_t size) {
    const char *rt = getenv("XDG_RUNTIME_DIR");
    char tmpl[256];
    int fd;
    if (!rt) rt = "/tmp";
    snprintf(tmpl, sizeof(tmpl), "%s/kh-shell-shm-XXXXXX", rt);
    fd = mkstemp(tmpl);
    if (fd < 0) return -1;
    unlink(tmpl);
    if (ftruncate(fd, (off_t)size) < 0) {
        close(fd);
        return -1;
    }
    return fd;
}

static void release_surface(KhSurface *s) {
    if (s->pixels) munmap(s->pixels, (size_t)s->width * (size_t)s->height * 4u);
    if (s->buffer) wl_buffer_destroy(s->buffer);
    if (s->layer) zwlr_layer_surface_v1_destroy(s->layer);
    if (s->surface) wl_surface_destroy(s->surface);
    s->pixels = NULL;
    s->buffer = NULL;
    s->layer = NULL;
    s->surface = NULL;
    s->configured = 0;
    s->visible = 0;
}

static void layer_configure(void *data, struct zwlr_layer_surface_v1 *ls, uint32_t serial, uint32_t w, uint32_t h) {
    KhSurface *s = (KhSurface *)data;
    (void)w;
    (void)h;
    zwlr_layer_surface_v1_ack_configure(ls, serial);
    s->configured = 1;
}

static void layer_closed(void *data, struct zwlr_layer_surface_v1 *ls) {
    KhSurface *s = (KhSurface *)data;
    (void)ls;
    release_surface(s);
}

static const struct zwlr_layer_surface_v1_listener layer_listener = {
    .configure = layer_configure,
    .closed = layer_closed,
};

static int ensure_surface(KhApp *app, KhSurface *s, int w, int h, uint32_t anchor,
                          int margin_top, int margin_left, int margin_bottom, uint32_t kbd, const char *ns) {
    int fd;
    size_t sz;
    struct wl_shm_pool *pool;
    if (s->surface) return 0;
    s->width = w;
    s->height = h;
    sz = (size_t)w * (size_t)h * 4u;
    fd = create_shm_file(sz);
    if (fd < 0) return -1;
    s->pixels = (uint32_t *)mmap(NULL, sz, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (s->pixels == MAP_FAILED) {
        s->pixels = NULL;
        close(fd);
        return -1;
    }
    pool = wl_shm_create_pool(app->shm, fd, (int32_t)sz);
    s->buffer = wl_shm_pool_create_buffer(pool, 0, w, h, w * 4, WL_SHM_FORMAT_ARGB8888);
    wl_shm_pool_destroy(pool);
    close(fd);

    s->surface = wl_compositor_create_surface(app->compositor);
    s->layer = zwlr_layer_shell_v1_get_layer_surface(app->layer_shell, s->surface, NULL,
                                                     ZWLR_LAYER_SHELL_V1_LAYER_TOP, ns);
    zwlr_layer_surface_v1_set_size(s->layer, (uint32_t)w, (uint32_t)h);
    zwlr_layer_surface_v1_set_anchor(s->layer, anchor);
    zwlr_layer_surface_v1_set_margin(s->layer, margin_top, 0, margin_bottom, margin_left);
    zwlr_layer_surface_v1_set_keyboard_interactivity(s->layer, kbd);
    zwlr_layer_surface_v1_add_listener(s->layer, &layer_listener, s);
    wl_surface_commit(s->surface);
    s->visible = 1;
    return 0;
}

static void commit_surface(KhSurface *s) {
    if (!s->surface || !s->configured || !s->pixels || !s->buffer) return;
    wl_surface_attach(s->surface, s->buffer, 0, 0);
    wl_surface_damage_buffer(s->surface, 0, 0, s->width, s->height);
    wl_surface_commit(s->surface);
}

static void sync_ui(KhApp *app) {
    if (app->state.pending_spawn[0]) {
        spawn_async(app->state.pending_spawn);
        app->state.pending_spawn[0] = '\0';
    }
    if (app->state.pending_focus_workspace > 0) {
        char buf[96];
        snprintf(buf, sizeof(buf), "niri msg action focus-workspace %d", app->state.pending_focus_workspace);
        spawn_async(buf);
        app->state.pending_focus_workspace = 0;
    }
    if (ensure_surface(app, &app->hud, 360, 160,
                       ZWLR_LAYER_SURFACE_V1_ANCHOR_TOP | ZWLR_LAYER_SURFACE_V1_ANCHOR_LEFT,
                       12, 12, 0, ZWLR_LAYER_SURFACE_V1_KEYBOARD_INTERACTIVITY_NONE, "workstation-hud") == 0) {
        if (app->hud.configured && app->state.dirty_hud) {
            kh_render_hud(&app->state, &app->pal, app->hud.pixels, 360, 160);
            commit_surface(&app->hud);
            app->state.dirty_hud = 0;
        }
    }
    if (app->state.cmd_menu_open) {
        if (ensure_surface(app, &app->cmd_menu, 268, 226,
                           ZWLR_LAYER_SURFACE_V1_ANCHOR_BOTTOM | ZWLR_LAYER_SURFACE_V1_ANCHOR_LEFT,
                           0, 16, 16, ZWLR_LAYER_SURFACE_V1_KEYBOARD_INTERACTIVITY_EXCLUSIVE, "workstation-command") == 0 &&
            app->cmd_menu.configured && app->state.dirty_cmd) {
            kh_render_command_menu(&app->state, &app->pal, app->cmd_menu.pixels, 268, 226);
            commit_surface(&app->cmd_menu);
            app->state.dirty_cmd = 0;
        }
    } else if (app->cmd_menu.surface) {
        release_surface(&app->cmd_menu);
    }
    if (app->state.pause_menu_open) {
        if (ensure_surface(app, &app->pause_menu, 280, 292, 0, 0, 0, 0,
                           ZWLR_LAYER_SURFACE_V1_KEYBOARD_INTERACTIVITY_EXCLUSIVE, "workstation-pause") == 0 &&
            app->pause_menu.configured && app->state.dirty_pause) {
            kh_render_pause_menu(&app->state, &app->pal, app->pause_menu.pixels, 280, 292);
            commit_surface(&app->pause_menu);
            app->state.dirty_pause = 0;
        }
    } else if (app->pause_menu.surface) {
        release_surface(&app->pause_menu);
    }
    if (app->state.situation_active) {
        if (ensure_surface(app, &app->situation, 268, 54,
                           ZWLR_LAYER_SURFACE_V1_ANCHOR_BOTTOM | ZWLR_LAYER_SURFACE_V1_ANCHOR_LEFT,
                           0, 16, 248, ZWLR_LAYER_SURFACE_V1_KEYBOARD_INTERACTIVITY_NONE, "workstation-situation") == 0 &&
            app->situation.configured && app->state.dirty_situation) {
            kh_render_situation(&app->state, &app->pal, app->situation.pixels, 268, 54);
            commit_surface(&app->situation);
            app->state.dirty_situation = 0;
        }
    } else if (app->situation.surface) {
        release_surface(&app->situation);
    }
}

static void kbd_keymap(void *data, struct wl_keyboard *k, uint32_t fmt, int32_t fd, uint32_t size) {
    KhApp *app = (KhApp *)data;
    char *map;
    (void)k;
    if (fmt != WL_KEYBOARD_KEYMAP_FORMAT_XKB_V1) {
        close(fd);
        return;
    }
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
    KhApp *app = (KhApp *)d;
    (void)k; (void)s;
    if (app->xkb_state) xkb_state_update_mask(app->xkb_state, md, ml, mg, 0, 0, gr);
}
static void kbd_repeat(void *d, struct wl_keyboard *k, int32_t r, int32_t dl) { (void)d; (void)k; (void)r; (void)dl; }

static void kbd_key(void *data, struct wl_keyboard *k, uint32_t serial, uint32_t t, uint32_t key, uint32_t state_ev) {
    KhApp *app = (KhApp *)data;
    xkb_keysym_t sym;
    (void)k; (void)serial; (void)t;
    if (state_ev != WL_KEYBOARD_KEY_STATE_PRESSED || !app->xkb_state) return;
    sym = xkb_state_key_get_one_sym(app->xkb_state, key + 8u);
    if (sym == XKB_KEY_Up) kh_state_handle_key(&app->state, 0, 1);
    else if (sym == XKB_KEY_Down) kh_state_handle_key(&app->state, 0, 2);
    else if (sym == XKB_KEY_Return || sym == XKB_KEY_KP_Enter) kh_state_handle_key(&app->state, 0, 3);
    else if (sym == XKB_KEY_Escape) kh_state_handle_key(&app->state, 0, 4);
    else if (sym < 128u) kh_state_handle_key(&app->state, (uint32_t)sym, 0);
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
    KhApp *app = (KhApp *)data;
    if ((caps & WL_SEAT_CAPABILITY_KEYBOARD) && !app->keyboard) {
        app->keyboard = wl_seat_get_keyboard(seat);
        wl_keyboard_add_listener(app->keyboard, &kbd_listener, app);
    }
}
static void seat_name(void *d, struct wl_seat *s, const char *n) { (void)d; (void)s; (void)n; }
static const struct wl_seat_listener seat_listener = { .capabilities = seat_caps, .name = seat_name };

static void reg_global(void *data, struct wl_registry *reg, uint32_t id, const char *iface, uint32_t ver) {
    KhApp *app = (KhApp *)data;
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

static int load_palette_config(KhPalette *pal) {
    const char *cfg = getenv("XDG_CONFIG_HOME");
    const char *home = getenv("HOME");
    char path[512];
    FILE *f;
    char buf[8192];
    size_t n;
    f = NULL;
    if (cfg && cfg[0]) {
        snprintf(path, sizeof(path), "%s/kh-shell/palette.json", cfg);
        f = fopen(path, "rb");
    } else if (home && home[0]) {
        snprintf(path, sizeof(path), "%s/.config/kh-shell/palette.json", home);
        f = fopen(path, "rb");
    }
    if (!f) f = fopen("/etc/kh-shell/palette.json", "rb");
    if (!f) return -1;
    n = fread(buf, 1, sizeof(buf) - 1, f);
    fclose(f);
    buf[n] = '\0';
    return kh_palette_load_json(buf, pal);
}

static int connect_niri_stream(void) {
    const char *sock = getenv("NIRI_SOCKET");
    struct sockaddr_un addr;
    int fd;
    const char *req = "\"EventStream\"\n";
    if (!sock || !sock[0]) return -1;
    fd = socket(AF_UNIX, SOCK_STREAM | SOCK_NONBLOCK, 0);
    if (fd < 0) return -1;
    memset(&addr, 0, sizeof(addr));
    addr.sun_family = AF_UNIX;
    snprintf(addr.sun_path, sizeof(addr.sun_path), "%s", sock);
    if (connect(fd, (struct sockaddr *)&addr, sizeof(addr)) < 0) {
        close(fd);
        return -1;
    }
    (void)write(fd, req, strlen(req));
    return fd;
}

static int open_ctl_socket(void) {
    const char *rt = getenv("XDG_RUNTIME_DIR");
    struct sockaddr_un addr;
    int fd;
    if (!rt) rt = "/tmp";
    fd = socket(AF_UNIX, SOCK_STREAM | SOCK_NONBLOCK, 0);
    if (fd < 0) return -1;
    memset(&addr, 0, sizeof(addr));
    addr.sun_family = AF_UNIX;
    snprintf(addr.sun_path, sizeof(addr.sun_path), "%s/kh-shell.sock", rt);
    unlink(addr.sun_path);
    if (bind(fd, (struct sockaddr *)&addr, sizeof(addr)) < 0 || listen(fd, 8) < 0) {
        close(fd);
        return -1;
    }
    return fd;
}

int main(void) {
    struct sigaction sa;
    char niri_buf[16384];
    size_t niri_len = 0;
    uint64_t last_tick = now_ms();

    memset(&g_app, 0, sizeof(g_app));
    memset(&sa, 0, sizeof(sa));
    sa.sa_handler = handle_sigchld;
    sigaction(SIGCHLD, &sa, NULL);
    signal(SIGPIPE, SIG_IGN);

    if (load_palette_config(&g_app.pal) != 0) {
        fprintf(stderr, "kh-shell: missing palette.json\n");
        return 1;
    }
    kh_state_init(&g_app.state);
    g_app.xkb_ctx = xkb_context_new(XKB_CONTEXT_NO_FLAGS);
    g_app.display = wl_display_connect(NULL);
    if (!g_app.display) return 1;
    g_app.registry = wl_display_get_registry(g_app.display);
    wl_registry_add_listener(g_app.registry, &reg_listener, &g_app);
    wl_display_roundtrip(g_app.display);
    if (!g_app.compositor || !g_app.shm || !g_app.layer_shell) return 1;

    g_app.niri_fd = connect_niri_stream();
    g_app.ctl_srv_fd = open_ctl_socket();
    g_app.running = 1;
    sync_ui(&g_app);
    wl_display_roundtrip(g_app.display);

    while (g_app.running) {
        struct pollfd fds[3];
        int timeout_ms = -1;
        uint64_t tnow;
        sync_ui(&g_app);
        wl_display_flush(g_app.display);
        if (g_app.state.cmd_menu_open || g_app.state.pause_menu_open) timeout_ms = 50;
        else if (g_app.state.situation_active) {
            tnow = now_ms();
            timeout_ms = tnow >= g_app.state.situation_expires_ms ? 0 : (int)(g_app.state.situation_expires_ms - tnow);
        }
        fds[0].fd = wl_display_get_fd(g_app.display);
        fds[0].events = POLLIN;
        fds[1].fd = g_app.niri_fd;
        fds[1].events = g_app.niri_fd >= 0 ? POLLIN : 0;
        fds[2].fd = g_app.ctl_srv_fd;
        fds[2].events = g_app.ctl_srv_fd >= 0 ? POLLIN : 0;

        if (poll(fds, 3, timeout_ms) < 0 && errno != EINTR) break;
        if (fds[0].revents & POLLIN) {
            if (wl_display_dispatch(g_app.display) < 0) break;
        }
        if (g_app.niri_fd >= 0 && (fds[1].revents & (POLLHUP | POLLERR | POLLNVAL))) {
            close(g_app.niri_fd);
            g_app.niri_fd = -1;
            niri_len = 0;
        } else if (g_app.niri_fd >= 0 && (fds[1].revents & POLLIN)) {
            size_t avail = sizeof(niri_buf) - niri_len - 1;
            ssize_t r;
            if (avail == 0) {
                niri_len = 0;
                avail = sizeof(niri_buf) - 1;
            }
            r = read(g_app.niri_fd, niri_buf + niri_len, avail);
            if (r > 0) {
                char *nl;
                niri_len += (size_t)r;
                niri_buf[niri_len] = '\0';
                while ((nl = strchr(niri_buf, '\n')) != NULL) {
                    *nl = '\0';
                    kh_state_ingest_niri_line(&g_app.state, niri_buf);
                    niri_len -= (size_t)(nl - niri_buf + 1);
                    memmove(niri_buf, nl + 1, niri_len + 1);
                }
            } else if (r == 0 || (r < 0 && errno != EAGAIN && errno != EWOULDBLOCK)) {
                close(g_app.niri_fd);
                g_app.niri_fd = -1;
                niri_len = 0;
            }
        }
        if (g_app.ctl_srv_fd >= 0 && (fds[2].revents & POLLIN)) {
            int cfd = accept(g_app.ctl_srv_fd, NULL, NULL);
            if (cfd >= 0) {
                char cmd[512];
                ssize_t r = read(cfd, cmd, sizeof(cmd) - 1);
                close(cfd);
                if (r > 0) {
                    cmd[r] = '\0';
                    while (r > 0 && (cmd[r - 1] == '\n' || cmd[r - 1] == '\r')) cmd[--r] = '\0';
                    kh_state_dispatch_ipc(&g_app.state, cmd, now_ms());
                }
            }
        }
        tnow = now_ms();
        kh_state_tick(&g_app.state, tnow, (float)(tnow - last_tick) / 1000.0f);
        last_tick = tnow;
    }
    return 0;
}
