#define _POSIX_C_SOURCE 200809L
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/ioctl.h>
#include <unistd.h>

struct cell {
    unsigned width, height;
};

enum output_mode { DIRECT, TMUX_SIXEL, TMUX_TEXT };

static enum output_mode detect_output(struct cell *cell) {
    const char *tmux = getenv("TMUX");
    const char *pane = getenv("TMUX_PANE");
    if (!tmux || !*tmux || !pane || !*pane)
        return DIRECT;
    FILE *query = popen(TMUX_BIN " display-message -p -t \"$TMUX_PANE\" "
        "'#{pane_tty}:#{sixel_support}:#{window_cell_width}:#{window_cell_height}' "
        "\\; list-clients -t \"$TMUX_PANE\" -F "
        "'#{client_cell_width}:#{client_cell_height}:,#{client_termfeatures},' 2>/dev/null", "r");
    if (!query)
        return TMUX_TEXT;

    unsigned sixel, width, height;
    char line[512], pane_tty[128];
    bool graphics = false;
    int fields = fgets(line, sizeof line, query)
        ? sscanf(line, "%127[^:]:%1u:%5u:%5u", pane_tty, &sixel, &cell->width, &cell->height) : 0;
    while (fgets(line, sizeof line, query)) {
        if (sscanf(line, "%5u:%5u:", &width, &height) == 2 && width && height && strstr(line, ",sixel,"))
            graphics = true;
    }
    if (pclose(query) != 0 || fields < 1)
        return DIRECT;
    const char *output_tty = ttyname(STDOUT_FILENO);
    if (output_tty && strcmp(output_tty, pane_tty) != 0)
        return DIRECT;
    if (fields == 4 && sixel == 1 && graphics && cell->width && cell->height)
        return TMUX_SIXEL;
    return TMUX_TEXT;
}

static bool terminal_cell(struct cell *cell) {
    struct winsize size;
    if (ioctl(STDOUT_FILENO, TIOCGWINSZ, &size) || !size.ws_col || !size.ws_row)
        return false;
    cell->width = size.ws_xpixel / size.ws_col;
    cell->height = size.ws_ypixel / size.ws_row;
    return cell->width && cell->height;
}

static void render(struct cell cell, bool inside_tmux) {
    unsigned columns = 1 + (EMBLEM_SIZE - 1) / cell.width;
    unsigned block = TEXT_ROWS * cell.height;
    unsigned gap = block > EMBLEM_SIZE ? block - EMBLEM_SIZE : 0;
    unsigned offset = gap % (2 * cell.height);
    bool inset = offset > INSET_TOP && offset < cell.height + INSET_TOP;
    unsigned rows = 1 + ((inset ? INSET_HEIGHT : EMBLEM_SIZE) - 1) / cell.height;
    unsigned padding = gap / (2 * cell.height) + (!inset && offset >= cell.height);
    char width[12], height[12], top[12];
    snprintf(width, sizeof width, "%u", columns);
    snprintf(height, sizeof height, "%u", rows + inside_tmux);
    snprintf(top, sizeof top, "%u", padding);
    char *const args[] = { "fastfetch", "--logo-width", width, "--logo-height", height,
        "--logo-padding-top", top, inset ? "--logo" : NULL, INSET, NULL };
    execv(FASTFETCH, args);
}

int main(int argc, char **argv) {
    struct cell cell;
    if (!isatty(STDOUT_FILENO)) {
        char **plain = calloc((size_t)argc + 5, sizeof *plain);
        if (!plain)
            return 1;
        plain[0] = argv[0];
        plain[1] = "--logo-type";
        plain[2] = "builtin";
        plain[3] = "--logo";
        plain[4] = "";
        memcpy(plain + 5, argv + 1, argc * sizeof *argv);
        execv(FASTFETCH, plain);
    } else if (argc > 1) {
        execv(FASTFETCH, argv);
    } else {
        enum output_mode mode = detect_output(&cell);
        if (mode == TMUX_TEXT)
            execl(FASTFETCH, "fastfetch", "--logo-type", "chafa", "--logo", EMBLEM,
                "--logo-width", "14", "--logo-height", "7", "--logo-padding-top", "1", (char *)NULL);
        else if (mode == TMUX_SIXEL || terminal_cell(&cell))
            render(cell, mode == TMUX_SIXEL);
        else
            execv(FASTFETCH, argv);
    }
    perror(FASTFETCH);
    return 1;
}
