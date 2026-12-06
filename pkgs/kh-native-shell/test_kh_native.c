#include "kh_core.h"
#include "kh_render.h"

#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int write_ppm(const char *path, const uint32_t *argb, int w, int h) {
    FILE *f = fopen(path, "wb");
    int i, n = w * h;
    if (!f) return -1;
    fprintf(f, "P6\n%d %d\n255\n", w, h);
    for (i = 0; i < n; i++) {
        uint32_t c = argb[i];
        uint8_t rgb[3];
        uint8_t a = (uint8_t)((c >> 24) & 0xFFu);
        uint32_t r = (c >> 16) & 0xFFu;
        uint32_t g = (c >> 8) & 0xFFu;
        uint32_t b = c & 0xFFu;
        if (a < 255) {
            r = (r * a + 16u * (255u - a)) / 255u;
            g = (g * a + 24u * (255u - a)) / 255u;
            b = (b * a + 43u * (255u - a)) / 255u;
        }
        rgb[0] = (uint8_t)r;
        rgb[1] = (uint8_t)g;
        rgb[2] = (uint8_t)b;
        fwrite(rgb, 1, 3, f);
    }
    fclose(f);
    return 0;
}

static char *read_entire_file(const char *path) {
    FILE *f = fopen(path, "rb");
    long sz;
    char *buf;
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    buf = (char *)malloc((size_t)sz + 1);
    if (!buf) {
        fclose(f);
        return NULL;
    }
    if (sz > 0 && fread(buf, 1, (size_t)sz, f) != (size_t)sz) {
        free(buf);
        fclose(f);
        return NULL;
    }
    buf[sz] = '\0';
    fclose(f);
    return buf;
}

int main(int argc, char **argv) {
    const char *pal_path;
    const char *out_dir;
    char *json;
    KhPalette pal;
    KhState st;
    KhGreeterState gr;
    uint32_t *hud_buf;
    uint32_t *cmd_buf;
    uint32_t *pause_buf;
    uint32_t *sit_buf;
    uint32_t *gr_buf;
    uint8_t wire[512];
    size_t wlen = 0, cons = 0;
    char out_json[256];
    char path_buf[512];

    if (argc < 3) {
        fprintf(stderr, "usage: test_kh_native <palette.json> <out_ppm_dir>\n");
        return 2;
    }
    pal_path = argv[1];
    out_dir = argv[2];
    json = read_entire_file(pal_path);
    assert(json != NULL);
    assert(kh_palette_load_json(json, &pal) == 0);
    assert(pal.surface0 != 0 && pal.gauge_hp_emerald != 0 && pal.light_canvas != 0);
    free(json);

    kh_state_init(&st);
    assert(kh_state_ingest_niri_line(&st,
        "{\"WindowOpenedOrChanged\":{\"window\":{\"id\":18446744073709551610,\"title\":\"foot\",\"is_focused\":true}}}") == 0);
    assert(st.window_count == 1);
    assert(st.windows[0].id == 18446744073709551610ULL);
    assert(strcmp(st.focused_title, "foot") == 0);

    assert(kh_state_dispatch_ipc(&st, "lockOn cycle", 100) == 0);
    assert(st.lock_on_id == 18446744073709551610ULL);

    assert(kh_state_dispatch_ipc(&st, "driveForm setForm FOCUS", 100) == 0);
    assert(st.drive_form == KH_DRIVE_FOCUS);
    assert(st.active_workspace == 3);
    assert(st.dnd == 1);

    assert(kh_state_dispatch_ipc(&st, "commandMenu toggle", 100) == 0);
    assert(st.cmd_menu_open == 1);
    assert(kh_state_handle_key(&st, 0, 2) == 0);
    assert(st.cmd_selected == 1);
    assert(kh_state_handle_key(&st, 0, 3) == 0);
    assert(st.cmd_menu_open == 0);
    assert(strcmp(st.pending_spawn, "foot -e yazi") == 0);

    assert(kh_state_dispatch_ipc(&st, "pauseMenu open", 200) == 0);
    assert(kh_state_handle_key(&st, 0, 2) == 0);
    assert(kh_state_handle_key(&st, 0, 3) == 0);
    assert(st.pause_confirm_idx == 1);
    assert(st.pause_menu_open == 1);
    assert(kh_state_handle_key(&st, 0, 4) == 0);
    assert(st.pause_confirm_idx == -1);
    st.pause_selected = 2;
    assert(kh_state_handle_key(&st, 0, 3) == 0);
    assert(strcmp(st.pending_spawn, "systemctl --user start swaylock.service && systemctl suspend") == 0);

    assert(kh_state_dispatch_ipc(&st, "situation push REBUILD|Ready|nixos-rebuild", 1000) == 0);
    assert(st.situation_active == 1);
    assert(kh_state_tick(&st, 15000, 0.1f) == 1);
    assert(st.situation_active == 0);
    assert(kh_state_dispatch_ipc(&st, "notifications toggle", 1000) == 0);

    assert(kh_state_ingest_niri_line(&st,
        "{\"WindowsChanged\":{\"windows\":[{\"id\":1,\"title\":null,\"is_focused\":false},{\"id\":2,\"title\":\"yazi\",\"is_focused\":true}]}}") == 0);
    assert(st.window_count == 2);
    assert(st.windows[0].title[0] == '\0');
    assert(strcmp(st.windows[1].title, "yazi") == 0);
    assert(strcmp(st.focused_title, "yazi") == 0);

    assert(kh_greetd_pack("{\"type\":\"create_session\",\"username\":\"gluppler\"}", wire, sizeof(wire), &wlen) == 0);
    assert(kh_greetd_unpack(wire, wlen, out_json, sizeof(out_json), &cons) == 0);
    assert(cons == wlen);
    assert(strstr(out_json, "\"create_session\"") != NULL);

    st.cmd_menu_open = 1;
    st.cmd_selected = 0;
    st.pause_menu_open = 1;
    st.pause_selected = 0;
    st.situation_active = 1;
    snprintf(st.situation_title, sizeof(st.situation_title), "REBUILD");

    memset(&gr, 0, sizeof(gr));
    snprintf(gr.username, sizeof(gr.username), "gluppler");
    gr.password_len = 8;
    snprintf(gr.status, sizeof(gr.status), "SELECT SESSION AND PRESS ENTER");

    hud_buf = (uint32_t *)calloc(360 * 160, sizeof(uint32_t));
    cmd_buf = (uint32_t *)calloc(268 * 226, sizeof(uint32_t));
    pause_buf = (uint32_t *)calloc(280 * 292, sizeof(uint32_t));
    sit_buf = (uint32_t *)calloc(268 * 54, sizeof(uint32_t));
    gr_buf = (uint32_t *)calloc(640 * 420, sizeof(uint32_t));
    assert(hud_buf && cmd_buf && pause_buf && sit_buf && gr_buf);

    kh_render_hud(&st, &pal, hud_buf, 360, 160);
    kh_render_command_menu(&st, &pal, cmd_buf, 268, 226);
    kh_render_pause_menu(&st, &pal, pause_buf, 280, 292);
    kh_render_situation(&st, &pal, sit_buf, 268, 54);
    kh_render_greeter(&gr, &pal, gr_buf, 640, 420);

    snprintf(path_buf, sizeof(path_buf), "%s/native_hud.ppm", out_dir);
    assert(write_ppm(path_buf, hud_buf, 360, 160) == 0);
    snprintf(path_buf, sizeof(path_buf), "%s/native_cmd.ppm", out_dir);
    assert(write_ppm(path_buf, cmd_buf, 268, 226) == 0);
    snprintf(path_buf, sizeof(path_buf), "%s/native_pause.ppm", out_dir);
    assert(write_ppm(path_buf, pause_buf, 280, 292) == 0);
    snprintf(path_buf, sizeof(path_buf), "%s/native_greeter.ppm", out_dir);
    assert(write_ppm(path_buf, gr_buf, 640, 420) == 0);

    free(hud_buf);
    free(cmd_buf);
    free(pause_buf);
    free(sit_buf);
    free(gr_buf);
    printf("kh_native_core_and_render_tests: PASS\n");
    return 0;
}
