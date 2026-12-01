/* Debouncing the button in the figure: the contact sampled every millisecond, and a new level
   accepted only after five equal readings in a row. */
#include <stdio.h>

/* The contact in tenths of a millisecond: (when it changed, the new level). 1 is released. */
static const int BOUNCE[13][2] = {{0, 1},   {50, 0},  {54, 1},  {59, 0},  {61, 1},  {68, 0}, {70, 1},
                                  {73, 0}, {250, 1}, {253, 0}, {258, 1}, {260, 0}, {264, 1}};

static int contact(int ms)
{
    int level = 1;
    for (int k = 0; k < 13; k++)
        if (BOUNCE[k][0] <= ms * 10)
            level = BOUNCE[k][1];
    return level;
}

int main(void)
{
    int state = 1, count = 0, changes[2], found = 0;
    char raw[42], clean[42];
    for (int ms = 0; ms <= 40; ms++) {
        int sample = contact(ms);
        if (sample == state) {
            count = 0;
        } else if (++count >= 5) { /* five readings in a row that differ from the output: accept the new level */
            state = sample;
            count = 0;
            changes[found++] = ms;
        }
        raw[ms] = (char)('0' + sample);
        clean[ms] = (char)('0' + state);
    }
    raw[41] = clean[41] = 0;
    printf("ms         0         10        20        30        40\n");
    printf("raw        %s\n", raw);
    printf("debounced  %s\n", clean);
    printf("pressed: the output falls at %d ms, %d ms after the first bounce at 5 ms\n", changes[0], changes[0] - 5);
    printf("released: the output rises at %d ms, %d ms after the contact opens at 25 ms\n", changes[1], changes[1] - 25);
    int raw_changes = 0, clean_changes = 0;
    for (int k = 1; k <= 40; k++) {
        raw_changes += raw[k] != raw[k - 1];
        clean_changes += clean[k] != clean[k - 1];
    }
    printf("level changes: %d in the raw samples, %d after debouncing\n", raw_changes, clean_changes);
    return 0;
}
