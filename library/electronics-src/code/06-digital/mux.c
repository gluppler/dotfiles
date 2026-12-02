/* A 2:1 multiplexer from gates, a 4:1 multiplexer from three of them, and a 2-to-4 decoder. */
#include <stdio.h>

/* Y = not S . D0 + S . D1 */
static int mux2(int s, int d0, int d1) { return ((1 - s) & d0) | (s & d1); }

/* Two 2:1 multiplexers pick within each pair; a third picks the pair. */
static int mux4(int s1, int s0, int d)
{
    int low = mux2(s0, d & 1, d >> 1 & 1), high = mux2(s0, d >> 2 & 1, d >> 3 & 1);
    return mux2(s1, low, high);
}

/* Exactly one output high: Y3 Y2 Y1 Y0 as a 4-bit number. */
static int decoder(int a1, int a0)
{
    return (a1 & a0) << 3 | (a1 & (1 - a0)) << 2 | ((1 - a1) & a0) << 1 | ((1 - a1) & (1 - a0));
}

static void bits(int x, int n, char *out)
{
    for (int i = 0; i < n; i++)
        out[i] = x >> (n - 1 - i) & 1 ? '1' : '0';
    out[n] = 0;
}

int main(void)
{
    char a[5], b[5];
    printf("S D0 D1  Y\n");
    for (int k = 0; k < 8; k++) {
        int s = k >> 2 & 1, d0 = k >> 1 & 1, d1 = k & 1;
        printf("%d  %d  %d  %d\n", s, d0, d1, mux2(s, d0, d1));
    }
    int d = 11; /* 1011 */
    bits(d, 4, a);
    for (int sel = 0; sel < 4; sel++) {
        bits(sel, 2, b);
        printf("4:1 with D3..D0 = %s, select %s: Y = %d\n", a, b, mux4(sel >> 1, sel & 1, d));
    }
    for (int k = 0; k < 4; k++) {
        bits(k, 2, a);
        bits(decoder(k >> 1, k & 1), 4, b);
        printf("decoder input %s: Y3..Y0 = %s\n", a, b);
    }
    return 0;
}
