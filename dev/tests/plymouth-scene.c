#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include "ply-boot-splash-plugin.h"
#include "ply-renderer.h"
#include "ply-pixel-display.h"
#include "ply-pixel-buffer.h"
#include "script-parse.h"
#include "script-object.h"
#include "script-execute.h"
#include "script-lib-image.h"
#include "script-lib-math.h"
#include "script-lib-sprite.h"
#include "script-lib-plymouth.h"
#include "script-lib-string.h"

static void capture(ply_pixel_buffer_t *buffer, script_lib_sprite_data_t *sprites, const char *name) {
    script_lib_sprite_set_needs_redraw(sprites);
    script_lib_sprite_refresh(sprites);
    ply_rectangle_t area;
    ply_pixel_buffer_get_size(buffer, &area);
    FILE *out = fopen(name, "wb");
    if (!out) exit(EXIT_FAILURE);
    size_t count = area.width * area.height;
    size_t written = fwrite(ply_pixel_buffer_get_argb32_data(buffer), 4, count, out);
    if (fclose(out) || written != count) exit(EXIT_FAILURE);
}

int main(int argc, char **argv) {
    if (argc != 3) return 2;
    script_op_t *root = script_parse_file(argv[1]);
    if (!root) {
        fprintf(stderr, "Cannot parse %s\n", argv[1]);
        return EXIT_FAILURE;
    }
    ply_renderer_t *renderer = ply_renderer_new(PLY_RENDERER_TYPE_X11, NULL, NULL, NULL);
    if (!renderer || !ply_renderer_open(renderer, false) || ply_renderer_get_type(renderer) != PLY_RENDERER_TYPE_X11) {
        fputs("Cannot open Plymouth X11 renderer\n", stderr);
        return EXIT_FAILURE;
    }
    ply_list_t *heads = ply_renderer_get_heads(renderer);
    if (!heads || ply_list_get_length(heads) != 1) {
        fputs("Expected one virtual display\n", stderr);
        return EXIT_FAILURE;
    }
    ply_renderer_head_t *head = ply_list_node_get_data(ply_list_get_first_node(heads));
    ply_pixel_buffer_t *buffer = ply_renderer_get_buffer_for_head(renderer, head);
    ply_pixel_display_t *display = ply_pixel_display_new(renderer, head);
    ply_list_t *displays = ply_list_new();
    ply_list_append_data(displays, display);
    script_state_t *state = script_state_new(NULL);
    script_lib_image_setup(state, argv[2]);
    script_lib_sprite_data_t *sprites = script_lib_sprite_setup(
        state, displays, ply_buffer_new(), "Monospace 10", 0xffffff, 0);
    script_lib_plymouth_data_t *ply = script_lib_plymouth_setup(state, PLY_BOOT_SPLASH_MODE_BOOT_UP, 30, NULL);
    script_lib_math_setup(state);
    script_lib_string_setup(state);
    script_op_t *seed = script_parse_string("Math.Random = fun() { return 0; };", "gallery-order");
    if (!seed) return EXIT_FAILURE;
    script_obj_unref(script_execute(state, seed).object);
    script_return_t result = script_execute(state, root);
    script_obj_unref(result.object);
    capture(buffer, sprites, "initial");
    script_lib_plymouth_on_boot_progress(state, ply, 2, .38);
    capture(buffer, sprites, "launch");
    script_lib_plymouth_on_boot_progress(state, ply, 13, .82);
    capture(buffer, sprites, "second");
    script_lib_plymouth_on_boot_progress(state, ply, 24, .88);
    capture(buffer, sprites, "third");
    script_lib_plymouth_on_boot_progress(state, ply, 36, .94);
    capture(buffer, sprites, "fourth");
    script_lib_plymouth_on_display_password(state, ply, "Unlock disk", 5);
    capture(buffer, sprites, "prompt");
    script_lib_plymouth_on_display_normal(state, ply);
    script_lib_plymouth_on_boot_progress(state, ply, 37, 1);
    capture(buffer, sprites, "ready");
    ply_renderer_close(renderer);
    return 0;
}
