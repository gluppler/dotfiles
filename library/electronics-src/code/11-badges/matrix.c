/* A key matrix: keys and pins for each shape, the fewest pins for a number of keys, and the
   scan of the figure's matrix with keys 0,0, 0,1 and 1,0 pressed, with a diode at each key and
   without. A low level spreads from the driven row through pressed keys; without diodes it can
   also spread back out of a row, and a key that is not pressed reads as pressed. */
#include <stdio.h>

static const int PRESSED[3][2] = {{0, 0}, {0, 1}, {1, 0}};

/* Bit c set if column c reads low while `row` is driven low. */
static int columns_low(int row, int diodes)
{
    int rows = 1 << row, cols = 0, changed = 1; /* the nets pulled low */
    while (changed) {
        changed = 0;
        for (int k = 0; k < 3; k++) {
            int r = PRESSED[k][0], c = PRESSED[k][1];
            if ((rows >> r & 1) && !(cols >> c & 1)) { /* from the column through the key into the row */
                cols |= 1 << c;
                changed = 1;
            }
            if (!diodes && (cols >> c & 1) && !(rows >> r & 1)) { /* back out into another row */
                rows |= 1 << r;
                changed = 1;
            }
        }
    }
    return cols;
}

static int pressed(int r, int c)
{
    for (int k = 0; k < 3; k++)
        if (PRESSED[k][0] == r && PRESSED[k][1] == c)
            return 1;
    return 0;
}

int main(void)
{
    const int shapes[4][2] = {{3, 3}, {4, 4}, {5, 12}, {8, 8}};
    for (int k = 0; k < 4; k++)
        printf("%d x %2d: %3d keys on %2d pins\n", shapes[k][0], shapes[k][1], shapes[k][0] * shapes[k][1],
               shapes[k][0] + shapes[k][1]);
    const int wanted[] = {16, 60, 104};
    for (int k = 0; k < 3; k++) {
        int keys = wanted[k], best = 0, rows = 0, cols = 0;
        for (int r = 1; r <= keys; r++) {
            int c = (keys + r - 1) / r;
            if (best == 0 || r + c < best) {
                best = r + c;
                rows = r;
                cols = c;
            }
        }
        printf("%3d keys need at least %d pins, as %d rows of %d\n", keys, best, rows, cols);
    }
    for (int diodes = 1; diodes >= 0; diodes--) {
        printf(diodes ? "with a diode at each key:\n" : "without diodes:\n");
        for (int row = 0; row < 3; row++) {
            int cols = columns_low(row, diodes), any = 0;
            printf("  row %d low: columns read ", row);
            for (int c = 0; c < 3; c++)
                putchar(cols >> c & 1 ? '0' : '1');
            printf(", keys");
            for (int c = 0; c < 3; c++)
                if (cols >> c & 1) {
                    printf(" %d,%d%s", row, c, pressed(row, c) ? "" : " (a ghost)");
                    any = 1;
                }
            printf(any ? "\n" : " none\n");
        }
    }
    return 0;
}
