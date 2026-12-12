#ifndef KH_CORE_H
#define KH_CORE_H

#include <stddef.h>
#include <stdint.h>

#define KH_MAX_WINDOWS 64
#define KH_MAX_CMD_LEN 256
#define KH_MAX_TITLE_LEN 128

typedef struct {
    uint32_t surface0;
    uint32_t surface1;
    uint32_t surface2;
    uint32_t surface3;
    uint32_t border;
    uint32_t text_primary;
    uint32_t text_highlight;
    uint32_t text_muted;
    uint32_t accent_gold;
    uint32_t accent_muted_gold;
    uint32_t accent_info;
    uint32_t gauge_hp_emerald;
    uint32_t gauge_mp_cobalt;
    uint32_t gauge_drive_cyan;
    uint32_t state_danger;
    uint32_t light_canvas;
    uint32_t light_watermark;
    uint32_t light_rule;
    uint32_t light_text_active;
    uint32_t light_text_muted;
    uint32_t light_select_start;
    uint32_t light_select_mid;
    uint32_t light_cursor_glow;
    uint32_t light_desc_strip;
} KhPalette;

typedef struct {
    uint64_t id;
    uint64_t workspace_id;
    char title[KH_MAX_TITLE_LEN];
    int focused;
} KhWindow;

typedef enum {
    KH_DRIVE_ENGINEERING = 0,
    KH_DRIVE_RESEARCH = 1,
    KH_DRIVE_FOCUS = 2,
    KH_DRIVE_PRESENTATION = 3,
    KH_DRIVE_COUNT = 4
} KhDriveForm;

typedef struct {
    int active_workspace;
    KhDriveForm drive_form;
    int dnd;
    float hp_ratio;
    float mp_ratio;
    float drive_ratio;
    int on_battery;
    int audio_muted;
    uint64_t lock_on_id;
    char focused_title[KH_MAX_TITLE_LEN];
    int window_count;
    KhWindow windows[KH_MAX_WINDOWS];
    int cmd_menu_open;
    int cmd_selected;
    int pause_menu_open;
    int pause_selected;
    int pause_confirm_idx;
    int pause_keymap_open;
    int situation_active;
    uint64_t situation_expires_ms;
    char situation_title[KH_MAX_TITLE_LEN];
    char situation_detail[KH_MAX_TITLE_LEN];
    char situation_cmd[KH_MAX_CMD_LEN];
    float glove_phase;
    int dirty_hud;
    int dirty_cmd;
    int dirty_pause;
    int dirty_situation;
    char pending_spawn[KH_MAX_CMD_LEN];
    int pending_focus_workspace;
} KhState;

typedef struct {
    char username[64];
    char password[128];
    size_t password_len;
    char status[128];
    int selected_row;
    int submitting;
    int done;
    float glove_phase;
} KhGreeterState;

int kh_palette_parse_hex(const char *s, uint32_t *out_argb);
int kh_palette_load_json(const char *json, KhPalette *out);
void kh_state_init(KhState *st);
int kh_state_ingest_niri_line(KhState *st, const char *line);
int kh_state_dispatch_ipc(KhState *st, const char *cmd, uint64_t now_ms);
int kh_state_handle_key(KhState *st, uint32_t key_sym_ascii_or_code, int key_kind);
int kh_state_tick(KhState *st, uint64_t now_ms, float dt_sec);
const char *kh_drive_form_name(KhDriveForm form);

int kh_greetd_pack(const char *json, uint8_t *out_buf, size_t cap, size_t *out_len);
int kh_greetd_unpack(const uint8_t *buf, size_t len, char *out_json, size_t out_cap, size_t *consumed);

#endif
