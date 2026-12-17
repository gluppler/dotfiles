#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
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

static double now(void) {
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC, &t)) exit(EXIT_FAILURE);
    return t.tv_sec + t.tv_nsec * 1e-9;
}

int main(int argc, char **argv) {
    if (argc != 3 && argc != 4) return 2;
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
    int split = argc == 4 && !strcmp(argv[3], "split");
    if (!heads || ply_list_get_length(heads) != (split ? 2 : 1)) {
        fputs("Unexpected display count\n", stderr);
        return EXIT_FAILURE;
    }
    ply_renderer_head_t *head = ply_list_node_get_data(ply_list_get_first_node(heads));
    ply_pixel_buffer_t *buffer = ply_renderer_get_buffer_for_head(renderer, head);
    ply_pixel_display_t *display = ply_pixel_display_new(renderer, head);
    ply_list_t *displays = ply_list_new();
    ply_list_append_data(displays, display);
    ply_pixel_buffer_t *second = NULL;
    if (split) {
        head = ply_list_node_get_data(ply_list_get_last_node(heads));
        second = ply_renderer_get_buffer_for_head(renderer, head);
        ply_list_append_data(displays, ply_pixel_display_new(renderer, head));
    }
    script_state_t *state = script_state_new(NULL);
    script_lib_image_setup(state, argv[2]);
    script_lib_sprite_data_t *sprites = script_lib_sprite_setup(
        state, displays, ply_buffer_new(), "Monospace 10", 0xffffff, 0);
    int shutdown = argc == 4 && !strcmp(argv[3], "shutdown");
    script_lib_plymouth_data_t *ply = script_lib_plymouth_setup(state,
        shutdown ? PLY_BOOT_SPLASH_MODE_SHUTDOWN : PLY_BOOT_SPLASH_MODE_BOOT_UP, 30, NULL);
    script_lib_math_setup(state);
    script_lib_string_setup(state);
    int alternate = argc == 4 && !strcmp(argv[3], "alternate");
    script_op_t *seed = script_parse_string(alternate
        ? "Math.Random = fun() { return 0.75; };"
        : "Math.Random = fun() { return 0; };", "gallery-order");
    if (!seed) return EXIT_FAILURE;
    script_obj_unref(script_execute(state, seed).object);
    double initialized = now();
    script_return_t result = script_execute(state, root);
    script_obj_unref(result.object);
    if (split) {
        script_lib_plymouth_on_display_password(state, ply, "Unlock disk", 5);
        script_lib_plymouth_on_display_hotplug(state, ply);
        capture(buffer, sprites, "primary");
        capture(second, sprites, "secondary");
        ply_renderer_close(renderer);
        return 0;
    }
    if (shutdown) {
        capture(buffer, sprites, "shutdown");
        ply_renderer_close(renderer);
        return 0;
    }
    if (argc == 4 && (!strcmp(argv[3], "movie") || !strcmp(argv[3], "timed"))) {
        ply_rectangle_t area;
        ply_pixel_buffer_get_size(buffer, &area);
        size_t count = area.width * area.height;
        double start = now();
        int movie = !strcmp(argv[3], "movie");
        if (!movie) printf("setup_ms=%.2f\n", (start - initialized) * 1000);
        for (int i = 0; ; i++) {
            double before = now();
            double t = movie ? i / 30.0 : before - start;
            if (t >= 15) break;
            script_lib_plymouth_on_boot_progress(state, ply, t, t < 4 ? t / 4 : 1);
            script_lib_plymouth_on_refresh(state, ply);
            script_lib_sprite_set_needs_redraw(sprites);
            script_lib_sprite_refresh(sprites);
            if (movie) {
                if (fwrite(ply_pixel_buffer_get_argb32_data(buffer), 4, count, stdout) != count)
                    return EXIT_FAILURE;
            } else {
                double dt = now() - before;
                fprintf(stderr, "%.4f %.4f\n", t, dt * 1000);
                double left = 1.0 / ply->refresh_rate - dt;
                if (left > 0) nanosleep(&(struct timespec) { .tv_nsec = left * 1e9 }, NULL);
            }
        }
        if (!movie) capture(buffer, sprites, "last");
        ply_renderer_close(renderer);
        return 0;
    }
    if (argc == 4) {
        if (!strcmp(argv[3], "late")) {
            script_lib_plymouth_on_boot_progress(state, ply, 8.1, .61);
            script_lib_plymouth_on_refresh(state, ply);
            capture(buffer, sprites, "delayed-pan");
            script_lib_plymouth_on_boot_progress(state, ply, 13, .96);
            script_lib_plymouth_on_refresh(state, ply);
            capture(buffer, sprites, "delayed-title");
            ply_renderer_close(renderer);
            return 0;
        }
        const struct { int tick; const char *name; } shots[] = {
            {18, "badge"}, {63, "wordmark"}, {120, "credits"},
            {171, "lower"}, {198, "lower-end"}, {243, "upper"}, {270, "upper-end"},
            {300, "heart"}, {318, "lettering"}, {348, "colour"}, {390, "title"}, {453, "held"}
        };
        size_t next = 0;
        for (int tick = 0; next < sizeof shots / sizeof *shots; tick++) {
            if (tick == 8) script_lib_plymouth_on_boot_progress(state, ply, .25, 1);
            script_lib_plymouth_on_refresh(state, ply);
            if (tick == shots[next].tick) {
                if (!strcmp(argv[3], "opening")) capture(buffer, sprites, shots[next].name);
                next++;
            }
            if (alternate && tick == 390) capture(buffer, sprites, "alternate");
            if (!strcmp(argv[3], "still") && (tick == 0 || tick == 390))
                capture(buffer, sprites, tick ? "still-end" : "still");
            if (tick == 330 && !strcmp(argv[3], "title-interrupt")) {
                script_lib_plymouth_on_display_password(state, ply, "Unlock disk", 5);
                capture(buffer, sprites, "title-masked");
                script_lib_plymouth_on_display_normal(state, ply);
                capture(buffer, sprites, "title-resumed");
                break;
            }
            if (tick == 171 && !strcmp(argv[3], "interrupt")) {
                script_lib_plymouth_on_display_password(state, ply, "Unlock disk", 5);
                capture(buffer, sprites, "masked");
                script_lib_plymouth_on_display_prompt(state, ply, "Unlock disk", "dummy", true);
                script_lib_plymouth_on_display_hotplug(state, ply);
                for (int i = 0; i < 120; i++) script_lib_plymouth_on_refresh(state, ply);
                capture(buffer, sprites, "password");
                script_lib_plymouth_on_display_question(state, ply, "Select disk", "root");
                capture(buffer, sprites, "question");
                script_lib_plymouth_on_display_normal(state, ply);
                script_lib_plymouth_on_refresh(state, ply);
                script_lib_plymouth_on_display_hotplug(state, ply);
                capture(buffer, sprites, "resumed");
                break;
            }
        }
        ply_renderer_close(renderer);
        return 0;
    }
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
