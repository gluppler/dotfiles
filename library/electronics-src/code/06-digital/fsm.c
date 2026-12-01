/* A traffic light as a state machine, run from a 32-bit millisecond clock that wraps round. */
#include <stdint.h>
#include <stdio.h>

enum state { GREEN, YELLOW, RED };

struct step { enum state next; uint32_t ms; const char *name; };

static const struct step TABLE[] = {
    [GREEN] = {YELLOW, 30000, "GREEN"},
    [YELLOW] = {RED, 4000, "YELLOW"},
    [RED] = {GREEN, 30000, "RED"},
};

int main(void)
{
    uint32_t start = UINT32_MAX - 9999; /* the clock wraps to 0 ten seconds in */
    enum state now = GREEN;
    uint32_t since = start;
    printf("clock starts at %u, ten seconds before it wraps\n", (unsigned)start);
    for (uint32_t t = 1; t <= 140000; t++) {
        uint32_t ms = start + t; /* wraps, as a hardware counter does */
        if (ms - since >= TABLE[now].ms) { /* unsigned: the elapsed time stays right across the wrap */
            now = TABLE[now].next;
            since = ms;
            printf("after %6u ms (clock %10u): %s\n", (unsigned)t, (unsigned)ms, TABLE[now].name);
        }
    }
    return 0;
}
