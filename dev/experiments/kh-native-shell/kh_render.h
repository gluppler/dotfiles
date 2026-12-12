#ifndef KH_RENDER_H
#define KH_RENDER_H

#include "kh_core.h"
#include <stdint.h>

void kh_render_disney_glove(uint32_t *buf, int w, int h, float x, float y, float scale, const KhPalette *pal);
void kh_render_hud(const KhState *st, const KhPalette *pal, uint32_t *buf, int w, int h);
void kh_render_command_menu(const KhState *st, const KhPalette *pal, uint32_t *buf, int w, int h);
void kh_render_pause_menu(const KhState *st, const KhPalette *pal, uint32_t *buf, int w, int h);
void kh_render_situation(const KhState *st, const KhPalette *pal, uint32_t *buf, int w, int h);
void kh_render_greeter(const KhGreeterState *gr, const KhPalette *pal, uint32_t *buf, int w, int h);

#endif
