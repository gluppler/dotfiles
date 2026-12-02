/* Four-bit two's complement: a ripple-carry adder built from full adders, negation by
   inverting and adding 1, overflow, and how far each carry ripples. */
#include <stdio.h>

/* S = A xor B xor C_in; C_out = A B + C_in (A xor B). */
static int full_adder(int a, int b, int cin, int *cout)
{
    *cout = (a & b) | (cin & (a ^ b));
    return a ^ b ^ cin;
}

/* Add two 4-bit numbers one bit at a time; *carries gets every bit's carry out. */
static int ripple(int x, int y, int *carries)
{
    int carry = 0, total = 0;
    *carries = 0;
    for (int i = 0; i < 4; i++) {
        total |= full_adder(x >> i & 1, y >> i & 1, carry, &carry) << i;
        *carries |= carry << i;
    }
    return total;
}

/* The top bit counts as -8. */
static int as_signed(int x) { return x & 8 ? x - 16 : x; }

/* The most bits in a row that pass a carry on: the adder's delay, in carry delays. */
static int longest_run(int carries)
{
    int best = 0, run = 0;
    for (int i = 0; i < 4; i++) {
        run = carries >> i & 1 ? run + 1 : 0;
        best = run > best ? run : best;
    }
    return best;
}

static void bits4(int x, char *out)
{
    for (int i = 0; i < 4; i++)
        out[i] = x >> (3 - i) & 1 ? '1' : '0';
    out[4] = 0;
}

int main(void)
{
    const int values[] = {0, 1, 5, 7, 8, 15};
    char a[5], b[5], c[5];
    for (int k = 0; k < 6; k++) {
        int x = values[k], carries, neg = ripple(~x & 15, 1, &carries); /* invert every bit, then add 1 */
        bits4(x, a);
        bits4(neg, b);
        printf("%s: unsigned %2d, signed %2d; negated %s = %2d\n", a, x, as_signed(x), b, as_signed(neg));
    }
    const int pairs[][2] = {{3, 4}, {5, 3}, {15, 1}, {9, 12}, {6, 10}, {7, 9}};
    for (int k = 0; k < 6; k++) {
        int x = pairs[k][0], y = pairs[k][1], carries, s = ripple(x, y, &carries);
        int overflow = (carries >> 2 & 1) ^ (carries >> 3 & 1); /* carry into the top bit differs from carry out */
        bits4(x, a);
        bits4(y, b);
        bits4(s, c);
        printf("%s + %s = %s: unsigned %2d + %2d = %2d carry %d, signed %2d + %2d = %2d overflow %d, carry chain %d\n",
               a, b, c, x, y, s, carries >> 3 & 1, as_signed(x), as_signed(y), as_signed(s), overflow,
               longest_run(carries));
    }
    for (int n = 4; n <= 64; n *= 2)
        printf("%2d-bit ripple adder at 200 ps per carry: %5d ps at worst\n", n, n * 200);
    return 0;
}
