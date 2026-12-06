#include "kh_core.h"

#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int hex_val(char c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}

int kh_palette_parse_hex(const char *s, uint32_t *out_argb) {
    uint32_t v = 0;
    int i;
    if (!s || !out_argb || s[0] != '#') return -1;
    if (strlen(s) < 7) return -1;
    for (i = 1; i <= 6; i++) {
        int d = hex_val(s[i]);
        if (d < 0) return -1;
        v = (v << 4) | (uint32_t)d;
    }
    *out_argb = 0xFF000000u | v;
    return 0;
}

static int json_get_string(const char *json, const char *key, char *out, size_t cap) {
    char pat[96];
    const char *p;
    size_t i = 0;
    snprintf(pat, sizeof(pat), "\"%s\"", key);
    p = strstr(json, pat);
    if (!p) return -1;
    p += strlen(pat);
    while (*p && (*p == ' ' || *p == '\t' || *p == '\n' || *p == '\r' || *p == ':')) p++;
    if (*p != '"') return -1;
    p++;
    while (*p && *p != '"') {
        if (*p == '\\' && p[1]) p++;
        if (i + 1 < cap) out[i++] = *p;
        p++;
    }
    out[i] = '\0';
    return 0;
}

int kh_palette_load_json(const char *json, KhPalette *out) {
    struct {
        const char *key;
        uint32_t *dst;
    } map[24];
    int i;
    int loaded = 0;
    if (!json || !out) return -1;
    memset(out, 0, sizeof(*out));
    map[0].key = "surface0"; map[0].dst = &out->surface0;
    map[1].key = "surface1"; map[1].dst = &out->surface1;
    map[2].key = "surface2"; map[2].dst = &out->surface2;
    map[3].key = "surface3"; map[3].dst = &out->surface3;
    map[4].key = "border"; map[4].dst = &out->border;
    map[5].key = "textPrimary"; map[5].dst = &out->text_primary;
    map[6].key = "textHighlight"; map[6].dst = &out->text_highlight;
    map[7].key = "textMuted"; map[7].dst = &out->text_muted;
    map[8].key = "accentGold"; map[8].dst = &out->accent_gold;
    map[9].key = "accentMutedGold"; map[9].dst = &out->accent_muted_gold;
    map[10].key = "accentInfo"; map[10].dst = &out->accent_info;
    map[11].key = "gaugeHpEmerald"; map[11].dst = &out->gauge_hp_emerald;
    map[12].key = "gaugeMpCobalt"; map[12].dst = &out->gauge_mp_cobalt;
    map[13].key = "gaugeDriveCyan"; map[13].dst = &out->gauge_drive_cyan;
    map[14].key = "stateDanger"; map[14].dst = &out->state_danger;
    map[15].key = "lightCanvas"; map[15].dst = &out->light_canvas;
    map[16].key = "lightWatermark"; map[16].dst = &out->light_watermark;
    map[17].key = "lightRule"; map[17].dst = &out->light_rule;
    map[18].key = "lightTextActive"; map[18].dst = &out->light_text_active;
    map[19].key = "lightTextMuted"; map[19].dst = &out->light_text_muted;
    map[20].key = "lightSelectBarStart"; map[20].dst = &out->light_select_start;
    map[21].key = "lightSelectBarMid"; map[21].dst = &out->light_select_mid;
    map[22].key = "lightCursorGlow"; map[22].dst = &out->light_cursor_glow;
    map[23].key = "lightDescStrip"; map[23].dst = &out->light_desc_strip;
    for (i = 0; i < 24; i++) {
        char val[32];
        if (json_get_string(json, map[i].key, val, sizeof(val)) == 0 &&
            kh_palette_parse_hex(val, map[i].dst) == 0) {
            loaded++;
        }
    }
    return loaded > 0 ? 0 : -1;
}

void kh_state_init(KhState *st) {
    if (!st) return;
    memset(st, 0, sizeof(*st));
    st->active_workspace = 1;
    st->hp_ratio = 0.94f;
    st->mp_ratio = 0.85f;
    st->drive_ratio = 0.35f;
    st->pause_confirm_idx = -1;
    st->dirty_hud = 1;
    snprintf(st->focused_title, sizeof(st->focused_title), "Desktop");
}

const char *kh_drive_form_name(KhDriveForm form) {
    switch (form) {
        case KH_DRIVE_ENGINEERING: return "ENGINEERING";
        case KH_DRIVE_RESEARCH: return "RESEARCH";
        case KH_DRIVE_FOCUS: return "FOCUS";
        case KH_DRIVE_PRESENTATION: return "PRESENTATION";
        default: return "ENGINEERING";
    }
}

static void apply_drive_form(KhState *st, int idx) {
    int ws[4] = { 1, 2, 3, 4 };
    int dnd[4] = { 0, 0, 1, 1 };
    int m = idx % KH_DRIVE_COUNT;
    if (m < 0) m += KH_DRIVE_COUNT;
    st->drive_form = (KhDriveForm)m;
    st->dnd = dnd[m];
    st->active_workspace = ws[m];
    st->pending_focus_workspace = ws[m];
    st->dirty_hud = 1;
}

static int parse_u64_after(const char *p, const char *key, uint64_t *out) {
    char pat[64];
    const char *q;
    char *endptr = NULL;
    snprintf(pat, sizeof(pat), "\"%s\"", key);
    q = strstr(p, pat);
    if (!q) return -1;
    q += strlen(pat);
    while (*q && (*q == ' ' || *q == ':' || *q == '\t')) q++;
    if (!isdigit((unsigned char)*q)) return -1;
    *out = (uint64_t)strtoull(q, &endptr, 10);
    return endptr != q ? 0 : -1;
}

static void recalc_drive(KhState *st) {
    float r = (float)st->window_count / 8.0f;
    if (r > 1.0f) r = 1.0f;
    st->drive_ratio = r;
    st->dirty_hud = 1;
}

int kh_state_ingest_niri_line(KhState *st, const char *line) {
    uint64_t id = 0;
    uint64_t idx = 0;
    const char *p;
    if (!st || !line || !line[0]) return -1;
    if (strstr(line, "\"WorkspaceActivated\"")) {
        if (strstr(line, "\"focused\":true") || strstr(line, "\"focused\": true")) {
            if (parse_u64_after(line, "id", &id) == 0) {
                st->active_workspace = (int)((id % 9) ? (id % 9) : 1);
                st->dirty_hud = 1;
            }
        }
        return 0;
    }
    if (strstr(line, "\"WorkspacesChanged\"")) {
        p = strstr(line, "\"is_focused\":true");
        if (!p) p = strstr(line, "\"is_focused\": true");
        if (p) {
            const char *b = p;
            while (b > line && *b != '{') b--;
            if (parse_u64_after(b, "idx", &idx) == 0 && idx > 0) {
                st->active_workspace = (int)idx;
                st->dirty_hud = 1;
            }
        }
        return 0;
    }
    if (strstr(line, "\"WindowClosed\"")) {
        if (parse_u64_after(line, "id", &id) == 0) {
            int i, w = 0;
            for (i = 0; i < st->window_count; i++) {
                if (st->windows[i].id == id) continue;
                st->windows[w++] = st->windows[i];
            }
            st->window_count = w;
            if (st->lock_on_id == id) st->lock_on_id = 0;
            recalc_drive(st);
        }
        return 0;
    }
    if (strstr(line, "\"WindowOpenedOrChanged\"")) {
        p = strstr(line, "\"window\"");
        if (p && parse_u64_after(p, "id", &id) == 0) {
            int i, found = -1;
            char title[KH_MAX_TITLE_LEN];
            int focused = (strstr(p, "\"is_focused\":true") || strstr(p, "\"is_focused\": true")) ? 1 : 0;
            if (json_get_string(p, "title", title, sizeof(title)) != 0) title[0] = '\0';
            for (i = 0; i < st->window_count; i++) {
                if (st->windows[i].id == id) {
                    found = i;
                    break;
                }
            }
            if (found < 0 && st->window_count < KH_MAX_WINDOWS) {
                found = st->window_count++;
            }
            if (found >= 0) {
                st->windows[found].id = id;
                st->windows[found].focused = focused;
                snprintf(st->windows[found].title, sizeof(st->windows[found].title), "%s", title);
                if (focused && title[0]) {
                    snprintf(st->focused_title, sizeof(st->focused_title), "%s", title);
                }
            }
            recalc_drive(st);
        }
        return 0;
    }
    if (strstr(line, "\"WindowsChanged\"")) {
        const char *cur = line;
        st->window_count = 0;
        st->focused_title[0] = '\0';
        while ((cur = strstr(cur, "\"id\"")) != NULL && st->window_count < KH_MAX_WINDOWS) {
            uint64_t wid = 0;
            const char *obj_end = strchr(cur, '}');
            char obj_buf[512];
            size_t obj_len = obj_end ? (size_t)(obj_end - cur) : strlen(cur);
            if (obj_len >= sizeof(obj_buf)) obj_len = sizeof(obj_buf) - 1;
            memcpy(obj_buf, cur, obj_len);
            obj_buf[obj_len] = '\0';
            if (parse_u64_after(obj_buf, "id", &wid) == 0) {
                int focused = (strstr(obj_buf, "\"is_focused\":true") || strstr(obj_buf, "\"is_focused\": true")) ? 1 : 0;
                st->windows[st->window_count].id = wid;
                st->windows[st->window_count].focused = focused;
                if (json_get_string(obj_buf, "title", st->windows[st->window_count].title, KH_MAX_TITLE_LEN) != 0) {
                    st->windows[st->window_count].title[0] = '\0';
                }
                if (focused && st->windows[st->window_count].title[0]) {
                    snprintf(st->focused_title, sizeof(st->focused_title), "%s", st->windows[st->window_count].title);
                }
                st->window_count++;
            }
            cur = obj_end ? (obj_end + 1) : (cur + 4);
        }
        recalc_drive(st);
        return 0;
    }
    return 0;
}

static void activate_command_slot(KhState *st, int slot) {
    const char *cmds[4] = {
        "foot",
        "foot -e yazi",
        "librewolf",
        "foot -e tmux"
    };
    if (slot < 0 || slot >= 4) return;
    snprintf(st->pending_spawn, sizeof(st->pending_spawn), "%s", cmds[slot]);
    st->cmd_menu_open = 0;
    st->dirty_cmd = 1;
}

static void activate_pause_slot(KhState *st, int slot) {
    const char *cmds[6] = {
        "systemctl --user start swaylock.service",
        "niri msg action quit --skip-confirmation",
        "systemctl --user start swaylock.service && systemctl suspend",
        "systemctl reboot",
        "systemctl poweroff",
        ""
    };
    int confirm[6] = { 0, 1, 0, 1, 1, 0 };
    if (slot < 0 || slot >= 6) return;
    if (slot == 5) {
        st->pause_keymap_open = !st->pause_keymap_open;
        st->dirty_pause = 1;
        return;
    }
    if (confirm[slot] && st->pause_confirm_idx != slot) {
        st->pause_confirm_idx = slot;
        st->dirty_pause = 1;
        return;
    }
    snprintf(st->pending_spawn, sizeof(st->pending_spawn), "%s", cmds[slot]);
    st->pause_confirm_idx = -1;
    st->pause_menu_open = 0;
    st->dirty_pause = 1;
}

int kh_state_dispatch_ipc(KhState *st, const char *cmd, uint64_t now_ms) {
    if (!st || !cmd) return -1;
    if (strncmp(cmd, "commandMenu ", 12) == 0) {
        const char *a = cmd + 12;
        if (strcmp(a, "open") == 0) st->cmd_menu_open = 1;
        else if (strcmp(a, "close") == 0) st->cmd_menu_open = 0;
        else st->cmd_menu_open = !st->cmd_menu_open;
        if (st->cmd_menu_open) st->pause_menu_open = 0;
        st->dirty_cmd = 1;
        st->dirty_pause = 1;
        return 0;
    }
    if (strncmp(cmd, "pauseMenu ", 10) == 0) {
        const char *a = cmd + 10;
        if (strcmp(a, "open") == 0) st->pause_menu_open = 1;
        else if (strcmp(a, "close") == 0) st->pause_menu_open = 0;
        else st->pause_menu_open = !st->pause_menu_open;
        st->pause_confirm_idx = -1;
        st->pause_keymap_open = 0;
        if (st->pause_menu_open) st->cmd_menu_open = 0;
        st->dirty_pause = 1;
        st->dirty_cmd = 1;
        return 0;
    }
    if (strncmp(cmd, "driveForm ", 10) == 0) {
        const char *a = cmd + 10;
        if (strcmp(a, "cycle") == 0) {
            apply_drive_form(st, (int)st->drive_form + 1);
            return 0;
        }
        if (strncmp(a, "setForm ", 8) == 0) {
            const char *name = a + 8;
            int i;
            for (i = 0; i < KH_DRIVE_COUNT; i++) {
                if (strcmp(kh_drive_form_name((KhDriveForm)i), name) == 0) {
                    apply_drive_form(st, i);
                    return 0;
                }
            }
        }
        return -1;
    }
    if (strncmp(cmd, "dnd ", 4) == 0) {
        st->dnd = !st->dnd;
        st->dirty_hud = 1;
        return 0;
    }
    if (strncmp(cmd, "lockOn ", 7) == 0) {
        if (st->window_count == 0) {
            st->lock_on_id = 0;
        } else {
            int i, next = 0;
            for (i = 0; i < st->window_count; i++) {
                if (st->windows[i].id == st->lock_on_id) {
                    next = (i + 1) % st->window_count;
                    break;
                }
            }
            st->lock_on_id = st->windows[next].id;
        }
        st->dirty_hud = 1;
        return 0;
    }
    if (strncmp(cmd, "situation push ", 15) == 0) {
        const char *spec = cmd + 15;
        const char *b1 = strchr(spec, '|');
        const char *b2 = b1 ? strchr(b1 + 1, '|') : NULL;
        size_t l1 = b1 ? (size_t)(b1 - spec) : strlen(spec);
        if (l1 >= KH_MAX_TITLE_LEN) l1 = KH_MAX_TITLE_LEN - 1;
        memcpy(st->situation_title, spec, l1);
        st->situation_title[l1] = '\0';
        if (b1 && b2) {
            size_t l2 = (size_t)(b2 - (b1 + 1));
            if (l2 >= KH_MAX_TITLE_LEN) l2 = KH_MAX_TITLE_LEN - 1;
            memcpy(st->situation_detail, b1 + 1, l2);
            st->situation_detail[l2] = '\0';
            snprintf(st->situation_cmd, sizeof(st->situation_cmd), "%s", b2 + 1);
        } else {
            st->situation_detail[0] = '\0';
            st->situation_cmd[0] = '\0';
        }
        st->situation_active = 1;
        st->situation_expires_ms = now_ms + 12000;
        st->dirty_situation = 1;
        return 0;
    }
    if (strcmp(cmd, "situation trigger") == 0) {
        if (!st->situation_active) return 0;
        if (st->situation_cmd[0]) {
            snprintf(st->pending_spawn, sizeof(st->pending_spawn), "%s", st->situation_cmd);
        }
        st->situation_active = 0;
        st->dirty_situation = 1;
        return 0;
    }
    if (strcmp(cmd, "situation dismiss") == 0) {
        st->situation_active = 0;
        st->dirty_situation = 1;
        return 0;
    }
    if (strncmp(cmd, "notifications ", 14) == 0) {
        st->dirty_hud = 1;
        return 0;
    }
    return -1;
}

int kh_state_handle_key(KhState *st, uint32_t code, int key_kind) {
    if (!st) return -1;
    if (st->pause_menu_open) {
        if (key_kind == 1) {
            st->pause_confirm_idx = -1;
            st->pause_selected = (st->pause_selected + 5) % 6;
            st->dirty_pause = 1;
        } else if (key_kind == 2) {
            st->pause_confirm_idx = -1;
            st->pause_selected = (st->pause_selected + 1) % 6;
            st->dirty_pause = 1;
        } else if (key_kind == 3) {
            activate_pause_slot(st, st->pause_selected);
        } else if (key_kind == 4) {
            if (st->pause_keymap_open) {
                st->pause_keymap_open = 0;
            } else if (st->pause_confirm_idx >= 0) {
                st->pause_confirm_idx = -1;
            } else {
                st->pause_menu_open = 0;
            }
            st->dirty_pause = 1;
        } else if (code == 'j') {
            return kh_state_handle_key(st, 0, 2);
        } else if (code == 'k') {
            return kh_state_handle_key(st, 0, 1);
        }
        return 0;
    }
    if (st->cmd_menu_open) {
        if (key_kind == 1 || code == 'k') {
            st->cmd_selected = (st->cmd_selected + 3) % 4;
            st->dirty_cmd = 1;
        } else if (key_kind == 2 || code == 'j') {
            st->cmd_selected = (st->cmd_selected + 1) % 4;
            st->dirty_cmd = 1;
        } else if (key_kind == 3) {
            activate_command_slot(st, st->cmd_selected);
        } else if (key_kind == 4) {
            st->cmd_menu_open = 0;
            st->dirty_cmd = 1;
        } else if (code >= '1' && code <= '4') {
            activate_command_slot(st, (int)(code - '1'));
        }
        return 0;
    }
    return 0;
}

int kh_state_tick(KhState *st, uint64_t now_ms, float dt_sec) {
    int changed = 0;
    if (!st) return 0;
    if (st->situation_active && now_ms >= st->situation_expires_ms) {
        st->situation_active = 0;
        st->dirty_situation = 1;
        changed = 1;
    }
    if (st->cmd_menu_open || st->pause_menu_open) {
        st->glove_phase += dt_sec * 4.5f;
        if (st->glove_phase > 6.283185f) st->glove_phase -= 6.283185f;
        if (st->cmd_menu_open) st->dirty_cmd = 1;
        if (st->pause_menu_open) st->dirty_pause = 1;
        changed = 1;
    }
    return changed;
}

int kh_greetd_pack(const char *json, uint8_t *out_buf, size_t cap, size_t *out_len) {
    uint32_t n;
    if (!json || !out_buf || !out_len) return -1;
    n = (uint32_t)strlen(json);
    if (cap < (size_t)n + 4) return -1;
    memcpy(out_buf, &n, 4);
    memcpy(out_buf + 4, json, n);
    *out_len = (size_t)n + 4;
    return 0;
}

int kh_greetd_unpack(const uint8_t *buf, size_t len, char *out_json, size_t out_cap, size_t *consumed) {
    uint32_t n = 0;
    if (!buf || !out_json || !consumed || len < 4) return -1;
    memcpy(&n, buf, 4);
    if (len < (size_t)n + 4 || (size_t)n + 1 > out_cap) return -1;
    memcpy(out_json, buf + 4, n);
    out_json[n] = '\0';
    *consumed = (size_t)n + 4;
    return 0;
}
