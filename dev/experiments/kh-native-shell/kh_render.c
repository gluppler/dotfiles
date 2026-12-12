#include "kh_render.h"

#include <math.h>
#include <stdio.h>
#include <string.h>

static uint32_t lerp_argb(uint32_t a, uint32_t b, float t) {
    uint32_t aa, ar, ag, ab, ba, br, bg, bb;
    uint32_t oa, or_, og, ob;
    if (t <= 0.0f) return a;
    if (t >= 1.0f) return b;
    aa = (a >> 24) & 0xFFu; ar = (a >> 16) & 0xFFu; ag = (a >> 8) & 0xFFu; ab = a & 0xFFu;
    ba = (b >> 24) & 0xFFu; br = (b >> 16) & 0xFFu; bg = (b >> 8) & 0xFFu; bb = b & 0xFFu;
    oa = (uint32_t)((float)aa + ((float)ba - (float)aa) * t);
    or_ = (uint32_t)((float)ar + ((float)br - (float)ar) * t);
    og = (uint32_t)((float)ag + ((float)bg - (float)ag) * t);
    ob = (uint32_t)((float)ab + ((float)bb - (float)ab) * t);
    return (oa << 24) | (or_ << 16) | (og << 8) | ob;
}

static void blend_px(uint32_t *buf, int w, int h, int x, int y, uint32_t src, uint8_t cov) {
    uint32_t dst, sa, sr, sg, sb, da, dr, dg, db, oa, or_, og, ob, inv;
    if (x < 0 || y < 0 || x >= w || y >= h || cov == 0) return;
    sa = (((src >> 24) & 0xFFu) * (uint32_t)cov) / 255u;
    if (sa == 0) return;
    if (sa == 255) {
        buf[y * w + x] = 0xFF000000u | (src & 0x00FFFFFFu);
        return;
    }
    dst = buf[y * w + x];
    da = (dst >> 24) & 0xFFu; dr = (dst >> 16) & 0xFFu; dg = (dst >> 8) & 0xFFu; db = dst & 0xFFu;
    sr = (src >> 16) & 0xFFu; sg = (src >> 8) & 0xFFu; sb = src & 0xFFu;
    inv = 255u - sa;
    or_ = (sr * sa + dr * inv) / 255u;
    og = (sg * sa + dg * inv) / 255u;
    ob = (sb * sa + db * inv) / 255u;
    oa = sa + (da * inv) / 255u;
    buf[y * w + x] = (oa << 24) | (or_ << 16) | (og << 8) | ob;
}

static void clear_buf(uint32_t *buf, int w, int h, uint32_t color) {
    int i, n = w * h;
    for (i = 0; i < n; i++) buf[i] = color;
}

static void fill_checker_rect(uint32_t *buf, int w, int h, int rx, int ry, int rw, int rh, uint32_t c0, uint32_t c1, int cell) {
    int x, y;
    for (y = ry; y < ry + rh; y++) {
        for (x = rx; x < rx + rw; x++) {
            int cx = (x - rx) / cell;
            int cy = (y - ry) / cell;
            uint32_t c = ((cx ^ cy) & 1) ? c1 : c0;
            blend_px(buf, w, h, x, y, c, 255);
        }
    }
}

static void fill_rect(uint32_t *buf, int w, int h, int rx, int ry, int rw, int rh, uint32_t c, uint8_t alpha) {
    int x, y;
    for (y = ry; y < ry + rh; y++) {
        for (x = rx; x < rx + rw; x++) {
            blend_px(buf, w, h, x, y, c, alpha);
        }
    }
}

static void fill_grad_h(uint32_t *buf, int w, int h, int rx, int ry, int rw, int rh, uint32_t c0, uint32_t c1, uint32_t c2) {
    int x, y;
    for (y = ry; y < ry + rh; y++) {
        for (x = rx; x < rx + rw; x++) {
            float t = rw > 1 ? (float)(x - rx) / (float)(rw - 1) : 0.0f;
            uint32_t c = t < 0.55f ? lerp_argb(c0, c1, t / 0.55f) : lerp_argb(c1, c2, (t - 0.55f) / 0.45f);
            blend_px(buf, w, h, x, y, c, 255);
        }
    }
}

static void stroke_rect(uint32_t *buf, int w, int h, int rx, int ry, int rw, int rh, int bw, uint32_t c) {
    fill_rect(buf, w, h, rx, ry, rw, bw, c, 255);
    fill_rect(buf, w, h, rx, ry + rh - bw, rw, bw, c, 255);
    fill_rect(buf, w, h, rx, ry, bw, rh, c, 255);
    fill_rect(buf, w, h, rx + rw - bw, ry, bw, rh, c, 255);
}

static void draw_circle(uint32_t *buf, int w, int h, float cx, float cy, float r, uint32_t c) {
    int x0 = (int)floorf(cx - r - 1.5f), x1 = (int)ceilf(cx + r + 1.5f);
    int y0 = (int)floorf(cy - r - 1.5f), y1 = (int)ceilf(cy + r + 1.5f);
    int x, y;
    for (y = y0; y <= y1; y++) {
        for (x = x0; x <= x1; x++) {
            float d = hypotf((float)x + 0.5f - cx, (float)y + 0.5f - cy) - r;
            if (d < -0.5f) blend_px(buf, w, h, x, y, c, 255);
            else if (d < 0.5f) blend_px(buf, w, h, x, y, c, (uint8_t)((0.5f - d) * 255.0f));
        }
    }
}

static void draw_capsule(uint32_t *buf, int w, int h, float x0, float y0, float x1, float y1, float rad, uint32_t c) {
    int bx0 = (int)floorf((x0 < x1 ? x0 : x1) - rad - 2.0f);
    int bx1 = (int)ceilf((x0 > x1 ? x0 : x1) + rad + 2.0f);
    int by0 = (int)floorf((y0 < y1 ? y0 : y1) - rad - 2.0f);
    int by1 = (int)ceilf((y0 > y1 ? y0 : y1) + rad + 2.0f);
    float vx = x1 - x0, vy = y1 - y0;
    float vv = vx * vx + vy * vy;
    int x, y;
    for (y = by0; y <= by1; y++) {
        for (x = bx0; x <= bx1; x++) {
            float px = (float)x + 0.5f - x0, py = (float)y + 0.5f - y0;
            float t = vv > 1e-6f ? (px * vx + py * vy) / vv : 0.0f;
            float d;
            if (t < 0.0f) t = 0.0f;
            if (t > 1.0f) t = 1.0f;
            d = hypotf(px - t * vx, py - t * vy) - rad;
            if (d < -0.5f) blend_px(buf, w, h, x, y, c, 255);
            else if (d < 0.5f) blend_px(buf, w, h, x, y, c, (uint8_t)((0.5f - d) * 255.0f));
        }
    }
}

static void draw_arc(uint32_t *buf, int w, int h, float cx, float cy, float r, float a0_deg, float a1_deg, float thick, uint32_t c) {
    float step = 1.2f;
    float a = a0_deg;
    int dir = a1_deg >= a0_deg ? 1 : -1;
    while ((dir > 0 && a <= a1_deg) || (dir < 0 && a >= a1_deg)) {
        float rad = a * 0.0174532925f;
        float nxt = a + (float)dir * step;
        float rad2;
        if ((dir > 0 && nxt > a1_deg) || (dir < 0 && nxt < a1_deg)) nxt = a1_deg;
        rad2 = nxt * 0.0174532925f;
        draw_capsule(buf, w, h, cx + r * cosf(rad), cy + r * sinf(rad),
                     cx + r * cosf(rad2), cy + r * sinf(rad2), thick * 0.5f, c);
        if (nxt == a1_deg) break;
        a = nxt;
    }
}

static const uint8_t *glyph5x7(char ch) {
    static const uint8_t font[][5] = {
        {0x00,0x00,0x00,0x00,0x00}, {0x3E,0x51,0x49,0x45,0x3E},
        {0x00,0x42,0x7F,0x40,0x00}, {0x42,0x61,0x51,0x49,0x46},
        {0x21,0x41,0x45,0x4B,0x31}, {0x18,0x14,0x12,0x7F,0x10},
        {0x27,0x45,0x45,0x45,0x39}, {0x3C,0x4A,0x49,0x49,0x30},
        {0x01,0x71,0x09,0x05,0x03}, {0x36,0x49,0x49,0x49,0x36},
        {0x06,0x49,0x49,0x29,0x1E}, {0x7E,0x11,0x11,0x11,0x7E},
        {0x7F,0x49,0x49,0x49,0x36}, {0x3E,0x41,0x41,0x41,0x22},
        {0x7F,0x41,0x41,0x22,0x1C}, {0x7F,0x49,0x49,0x49,0x41},
        {0x7F,0x09,0x09,0x09,0x01}, {0x3E,0x41,0x49,0x49,0x7A},
        {0x7F,0x08,0x08,0x08,0x7F}, {0x00,0x41,0x7F,0x41,0x00},
        {0x20,0x40,0x41,0x3F,0x01}, {0x7F,0x08,0x14,0x22,0x41},
        {0x7F,0x40,0x40,0x40,0x40}, {0x7F,0x02,0x0C,0x02,0x7F},
        {0x7F,0x04,0x08,0x10,0x7F}, {0x3E,0x41,0x41,0x41,0x3E},
        {0x7F,0x09,0x09,0x09,0x06}, {0x3E,0x41,0x51,0x21,0x5E},
        {0x7F,0x09,0x19,0x29,0x46}, {0x46,0x49,0x49,0x49,0x31},
        {0x01,0x01,0x7F,0x01,0x01}, {0x3F,0x40,0x40,0x40,0x3F},
        {0x1F,0x20,0x40,0x20,0x1F}, {0x3F,0x40,0x38,0x40,0x3F},
        {0x63,0x14,0x08,0x14,0x63}, {0x07,0x08,0x70,0x08,0x07},
        {0x61,0x51,0x49,0x45,0x43}, {0x00,0x36,0x36,0x00,0x00},
        {0x08,0x08,0x08,0x08,0x08}, {0x00,0x60,0x60,0x00,0x00},
        {0x20,0x10,0x08,0x04,0x02}, {0x32,0x49,0x79,0x41,0x3E},
        {0x00,0x00,0x18,0x18,0x00}, {0x14,0x7F,0x14,0x7F,0x14},
        {0x00,0x00,0x00,0x00,0x00}
    };
    if (ch >= 'a' && ch <= 'z') ch = (char)(ch - 'a' + 'A');
    if (ch >= '0' && ch <= '9') return font[1 + (ch - '0')];
    if (ch >= 'A' && ch <= 'Z') return font[11 + (ch - 'A')];
    if (ch == ':') return font[37];
    if (ch == '-') return font[38];
    if (ch == '.') return font[39];
    if (ch == '/') return font[40];
    if (ch == '%') return font[41];
    if (ch == '*') return font[42];
    if (ch == '#') return font[43];
    return font[0];
}

static void draw_text(uint32_t *buf, int w, int h, int x, int y, const char *s, int scale, uint32_t c) {
    int cx = x;
    while (s && *s) {
        const uint8_t *cols = glyph5x7(*s);
        int col, row;
        for (col = 0; col < 5; col++) {
            for (row = 0; row < 7; row++) {
                if (cols[col] & (1u << row)) {
                    fill_rect(buf, w, h, cx + col * scale, y + row * scale, scale, scale, c, 255);
                }
            }
        }
        cx += 6 * scale;
        s++;
    }
}

void kh_render_disney_glove(uint32_t *buf, int w, int h, float x, float y, float scale, const KhPalette *pal) {
    uint32_t fill = pal->light_canvas;
    uint32_t ink = pal->light_text_active;
    uint32_t shade = pal->light_watermark;
    float s = scale;
    fill_rect(buf, w, h, (int)(x + 2 * s), (int)(y + 11 * s), (int)(7 * s), (int)(12 * s), ink, 90);
    draw_capsule(buf, w, h, x + 12 * s, y + 17 * s, x + 26 * s, y + 17 * s, 6.2f * s, ink);
    draw_capsule(buf, w, h, x + 23 * s, y + 12 * s, x + 42 * s, y + 12 * s, 3.0f * s, ink);
    draw_capsule(buf, w, h, x + 22 * s, y + 11 * s, x + 26 * s, y + 3 * s, 2.8f * s, ink);
    fill_rect(buf, w, h, (int)(x), (int)(y + 10 * s), (int)(8 * s), (int)(13 * s), fill, 255);
    stroke_rect(buf, w, h, (int)(x), (int)(y + 10 * s), (int)(8 * s), (int)(13 * s), 1, ink);
    fill_rect(buf, w, h, (int)(x + 3.5f * s), (int)(y + 11 * s), 1, (int)(11 * s), ink, 255);
    draw_capsule(buf, w, h, x + 12 * s, y + 17 * s, x + 25 * s, y + 17 * s, 5.2f * s, fill);
    draw_capsule(buf, w, h, x + 22 * s, y + 11 * s, x + 25.5f * s, y + 3.5f * s, 2.0f * s, fill);
    draw_capsule(buf, w, h, x + 23 * s, y + 12 * s, x + 41.5f * s, y + 12 * s, 2.2f * s, fill);
    draw_capsule(buf, w, h, x + 12 * s, y + 21 * s, x + 21 * s, y + 23 * s, 1.5f * s, shade);
    draw_capsule(buf, w, h, x + 13 * s, y + 13 * s, x + 17 * s, y + 15 * s, 0.7f * s, ink);
    draw_capsule(buf, w, h, x + 12 * s, y + 17 * s, x + 16 * s, y + 19 * s, 0.7f * s, ink);
}

void kh_render_hud(const KhState *st, const KhPalette *pal, uint32_t *buf, int w, int h) {
    float cx = 294.0f, cy = 74.0f, ring_r = 50.0f;
    float ring_y = cy + ring_r;
    float tail_left = 40.0f;
    float arc_len = 3.1415926f * ring_r;
    float total_len = (cx - tail_left) + arc_len;
    float hp = st->hp_ratio < 0.04f ? 0.04f : (st->hp_ratio > 1.0f ? 1.0f : st->hp_ratio);
    float mp = st->mp_ratio < 0.04f ? 0.04f : (st->mp_ratio > 1.0f ? 1.0f : st->mp_ratio);
    float dr = st->drive_ratio < 0.06f ? 0.06f : (st->drive_ratio > 1.0f ? 1.0f : st->drive_ratio);
    float fill_len = total_len * hp;
    uint32_t silver = lerp_argb(pal->light_canvas, pal->border, 0.35f);
    char label_buf[32];
    int n_len;

    clear_buf(buf, w, h, 0x00000000u);
    draw_capsule(buf, w, h, tail_left, ring_y, cx, ring_y, 10.0f, pal->surface0);
    draw_arc(buf, w, h, cx, cy, ring_r, 90.0f, -90.0f, 20.0f, pal->surface0);
    draw_capsule(buf, w, h, tail_left, ring_y, cx, ring_y, 8.5f, silver);
    draw_arc(buf, w, h, cx, cy, ring_r, 90.0f, -90.0f, 17.0f, silver);
    draw_capsule(buf, w, h, tail_left, ring_y, cx, ring_y, 6.0f, pal->surface2);
    draw_arc(buf, w, h, cx, cy, ring_r, 90.0f, -90.0f, 12.0f, pal->surface2);

    if (fill_len <= arc_len) {
        float deg = 180.0f * (fill_len / arc_len);
        draw_arc(buf, w, h, cx, cy, ring_r, -90.0f, -90.0f + deg, 11.0f,
                 (st->on_battery && hp < 0.2f) ? pal->state_danger : pal->gauge_hp_emerald);
    } else {
        float tail = fill_len - arc_len;
        uint32_t hp_col = (st->on_battery && hp < 0.2f) ? pal->state_danger : pal->gauge_hp_emerald;
        draw_capsule(buf, w, h, cx - tail, ring_y, cx, ring_y, 5.5f, hp_col);
        draw_arc(buf, w, h, cx, cy, ring_r, 90.0f, -90.0f, 11.0f, hp_col);
    }

    draw_capsule(buf, w, h, 46.0f, 146.0f, 248.0f, 146.0f, 7.0f, pal->surface0);
    draw_capsule(buf, w, h, 46.0f, 146.0f, 248.0f, 146.0f, 5.5f, silver);
    draw_capsule(buf, w, h, 46.0f, 146.0f, 248.0f, 146.0f, 4.0f, pal->surface2);
    draw_capsule(buf, w, h, 48.0f, 146.0f, 48.0f + 198.0f * mp, 146.0f, 3.5f,
                 st->audio_muted ? pal->text_muted : pal->gauge_mp_cobalt);

    draw_arc(buf, w, h, cx, cy, 66.0f, -112.0f, -25.0f, 9.0f, silver);
    draw_arc(buf, w, h, cx, cy, 66.0f, -112.0f, -112.0f + 87.0f * dr, 5.0f,
             dr >= 0.75f ? pal->accent_gold : pal->gauge_drive_cyan);

    draw_circle(buf, w, h, cx, cy, 44.0f, silver);
    draw_circle(buf, w, h, cx, cy, 40.0f, pal->surface0);
    draw_circle(buf, w, h, cx, cy, 38.0f, st->lock_on_id ? pal->light_cursor_glow : pal->accent_gold);
    draw_circle(buf, w, h, cx, cy, 36.5f, pal->surface1);

    draw_text(buf, w, h, (int)cx - 15, 50, "DRIVE", 1, pal->accent_gold);
    snprintf(label_buf, sizeof(label_buf), "%.9s", kh_drive_form_name(st->drive_form));
    n_len = (int)strlen(label_buf);
    draw_text(buf, w, h, (int)cx - n_len * 3, 68, label_buf, 1, pal->text_highlight);
    snprintf(label_buf, sizeof(label_buf), "WS %d", st->active_workspace);
    n_len = (int)strlen(label_buf);
    draw_text(buf, w, h, (int)cx - n_len * 3, 84, label_buf, 1, pal->accent_info);
    draw_text(buf, w, h, 14, 119, "HP", 1, pal->gauge_hp_emerald);
    draw_text(buf, w, h, 14, 141, "MP", 1, pal->accent_info);
    if (st->dnd) draw_text(buf, w, h, 266, 141, "DND", 1, pal->text_muted);
}

void kh_render_command_menu(const KhState *st, const KhPalette *pal, uint32_t *buf, int w, int h) {
    const char *labels[4] = { "1 FOOT", "2 YAZI", "3 LIBREWOLF", "4 TMUX" };
    int i;
    float bob = 4.0f * (0.5f + 0.5f * sinf(st->glove_phase));
    clear_buf(buf, w, h, 0x00000000u);
    fill_checker_rect(buf, w, h, 2, 2, w - 4, h - 4, pal->surface0, pal->surface1, 12);
    stroke_rect(buf, w, h, 0, 0, w, h, 2, pal->border);
    fill_grad_h(buf, w, h, 6, 6, w - 12, 26, pal->gauge_mp_cobalt, pal->surface2, pal->surface1);
    draw_text(buf, w, h, 14, 15, "COMMAND", 1, pal->light_canvas);
    for (i = 0; i < 4; i++) {
        int ry = 38 + i * 38;
        int sel = (i == st->cmd_selected);
        if (sel) {
            fill_grad_h(buf, w, h, 8, ry, w - 16, 32,
                        pal->gauge_mp_cobalt, pal->light_select_start, pal->gauge_mp_cobalt);
            stroke_rect(buf, w, h, 8, ry, w - 16, 32, 2, pal->light_canvas);
            kh_render_disney_glove(buf, w, h, 4.0f + bob, (float)(ry + 6), 0.52f, pal);
            draw_text(buf, w, h, 36, ry + 12, labels[i], 1, pal->light_canvas);
        } else {
            fill_rect(buf, w, h, 8, ry, w - 16, 32, pal->surface1, 225);
            stroke_rect(buf, w, h, 8, ry, w - 16, 32, 1, pal->border);
            draw_text(buf, w, h, 36, ry + 12, labels[i], 1, pal->text_primary);
        }
    }
    fill_rect(buf, w, h, 8, h - 32, w - 16, 24, pal->surface0, 255);
    stroke_rect(buf, w, h, 8, h - 32, w - 16, 24, 1, pal->border);
    draw_text(buf, w, h, 14, h - 24, "ENTER LAUNCH  ESC CLOSE", 1, pal->accent_info);
}

void kh_render_pause_menu(const KhState *st, const KhPalette *pal, uint32_t *buf, int w, int h) {
    const char *labels[6] = { "LOCK", "LOG OUT", "SUSPEND", "REBOOT", "POWER OFF", "KEY MAP" };
    int i;
    float bob = 4.0f * (0.5f + 0.5f * sinf(st->glove_phase));
    clear_buf(buf, w, h, 0x00000000u);
    fill_checker_rect(buf, w, h, 2, 2, w - 4, h - 4, pal->surface0, pal->surface1, 12);
    stroke_rect(buf, w, h, 0, 0, w, h, 2, pal->accent_gold);
    draw_text(buf, w, h, 14, 12, st->pause_keymap_open ? "KEY MAP" : "PAUSE", 1, pal->accent_gold);
    if (st->pause_keymap_open) {
        draw_text(buf, w, h, 14, 42, "MOD+SPACE COMMAND", 1, pal->text_primary);
        draw_text(buf, w, h, 14, 64, "MOD+ESC   PAUSE", 1, pal->text_primary);
        draw_text(buf, w, h, 14, 86, "MOD+R     REACTION", 1, pal->text_primary);
        draw_text(buf, w, h, 14, 108, "MOD+SH+F  DRIVE", 1, pal->text_primary);
        draw_text(buf, w, h, 14, 130, "MOD+T     LOCK-ON", 1, pal->text_primary);
        return;
    }
    for (i = 0; i < 6; i++) {
        int ry = 36 + i * 36;
        int sel = (i == st->pause_selected);
        int conf = (i == st->pause_confirm_idx);
        if (conf) {
            fill_rect(buf, w, h, 10, ry, w - 20, 30, pal->state_danger, 240);
            stroke_rect(buf, w, h, 10, ry, w - 20, 30, 2, pal->light_canvas);
        } else if (sel) {
            fill_grad_h(buf, w, h, 10, ry, w - 20, 30,
                        pal->gauge_mp_cobalt, pal->light_select_start, pal->gauge_mp_cobalt);
            stroke_rect(buf, w, h, 10, ry, w - 20, 30, 2, pal->light_canvas);
        } else {
            fill_rect(buf, w, h, 10, ry, w - 20, 30, pal->surface1, 225);
            stroke_rect(buf, w, h, 10, ry, w - 20, 30, 1, pal->border);
        }
        if (sel) kh_render_disney_glove(buf, w, h, 6.0f + bob, (float)(ry + 5), 0.5f, pal);
        draw_text(buf, w, h, 36, ry + 11, conf ? "CONFIRM ACTION" : labels[i], 1,
                  sel ? pal->light_canvas : pal->text_primary);
    }
}

void kh_render_situation(const KhState *st, const KhPalette *pal, uint32_t *buf, int w, int h) {
    clear_buf(buf, w, h, 0x00000000u);
    fill_rect(buf, w, h, 2, 2, w - 4, h - 4, pal->surface1, 245);
    stroke_rect(buf, w, h, 0, 0, w, h, 2, pal->gauge_hp_emerald);
    fill_rect(buf, w, h, 10, 12, 28, 28, pal->surface0, 255);
    stroke_rect(buf, w, h, 10, 12, 28, 28, 2, pal->gauge_hp_emerald);
    draw_text(buf, w, h, 18, 22, "R", 1, pal->gauge_hp_emerald);
    draw_text(buf, w, h, 48, 12, st->situation_title[0] ? st->situation_title : "SITUATION", 1, pal->text_highlight);
    draw_text(buf, w, h, 48, 30, "MOD+R TRIGGER", 1, pal->gauge_hp_emerald);
}

void kh_render_greeter(const KhGreeterState *gr, const KhPalette *pal, uint32_t *buf, int w, int h) {
    char dots[48];
    size_t n = gr->password_len < 16 ? gr->password_len : 16;
    size_t i;
    float bob = 4.0f * (0.5f + 0.5f * sinf(gr->glove_phase));
    for (i = 0; i < n; i++) dots[i] = '*';
    dots[n] = '\0';
    clear_buf(buf, w, h, pal->light_canvas);
    fill_rect(buf, w, h, 36, 134, 480, 2, pal->light_rule, 255);
    draw_circle(buf, w, h, 180.0f, 64.0f, 28.0f, pal->light_select_start);
    draw_circle(buf, w, h, 180.0f, 64.0f, 23.0f, pal->light_canvas);
    draw_capsule(buf, w, h, 166.0f, 46.0f, 194.0f, 46.0f, 2.5f, pal->accent_gold);
    draw_capsule(buf, w, h, 166.0f, 46.0f, 163.0f, 31.0f, 2.2f, pal->accent_gold);
    draw_capsule(buf, w, h, 180.0f, 46.0f, 180.0f, 28.0f, 2.5f, pal->accent_gold);
    draw_capsule(buf, w, h, 194.0f, 46.0f, 197.0f, 31.0f, 2.2f, pal->accent_gold);
    draw_text(buf, w, h, 86, 106, "NIXOS NIRI GREETER", 2, pal->light_text_active);
    fill_rect(buf, w, h, 86, 160, 320, 34, pal->light_canvas, 255);
    stroke_rect(buf, w, h, 86, 160, 320, 34, 2, pal->light_select_start);
    draw_text(buf, w, h, 98, 173, gr->username[0] ? gr->username : "GLUPPLER", 1, pal->light_text_active);
    fill_rect(buf, w, h, 86, 206, 320, 34, pal->light_desc_strip, 255);
    stroke_rect(buf, w, h, 86, 206, 320, 34, 1, pal->light_rule);
    draw_text(buf, w, h, 98, 219, dots[0] ? dots : "PASSPHRASE", 1, pal->light_text_active);
    fill_grad_h(buf, w, h, 86, 258, 360, 36, pal->light_select_start, pal->light_select_start, pal->light_select_mid);
    kh_render_disney_glove(buf, w, h, 38.0f + bob, 260.0f, 0.9f, pal);
    draw_text(buf, w, h, 106, 272, "CONTINUE TO NIRI", 1, pal->light_canvas);
    fill_rect(buf, w, h, 48, h - 54, w - 96, 32, pal->light_desc_strip, 255);
    draw_text(buf, w, h, 64, h - 42, gr->status[0] ? gr->status : "ENTER TO LOGIN", 1, pal->light_text_active);
}
