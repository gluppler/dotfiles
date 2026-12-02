/* Every two-input gate's truth table, Boolean identities checked on every input,
   and NOT, AND, OR and XOR built from NAND gates alone. */
#include <stdio.h>

static int nand(int a, int b) { return 1 - (a & b); }

/* Identity number n, tested at one input; 1 if it holds. */
static int rule(int n, int a, int b, int c)
{
    switch (n) {
    case 0: return (a | 0) == a;
    case 1: return (a & 1) == a;
    case 2: return (a | (1 - a)) == 1;
    case 3: return (a & (1 - a)) == 0;
    case 4: return (a | a) == a;
    case 5: return (a | (a & b)) == a;
    case 6: return (a | ((1 - a) & b)) == (a | b);
    case 7: return (a & (b | c)) == ((a & b) | (a & c));
    case 8: return 1 - (a & b) == ((1 - a) | (1 - b));
    default: return 1 - (a | b) == ((1 - a) & (1 - b));
    }
}

int main(void)
{
    printf("A B  AND OR XOR NAND NOR XNOR\n");
    for (int a = 0; a <= 1; a++)
        for (int b = 0; b <= 1; b++)
            printf("%d %d   %d   %d   %d    %d    %d    %d\n", a, b, a & b, a | b, a ^ b, nand(a, b), 1 - (a | b),
                   1 - (a ^ b));
    const char *names[] = {"A + 0 = A", "A . 1 = A", "A + not A = 1", "A . not A = 0", "A + A = A", "A + A B = A",
                           "A + not A B = A + B", "A (B + C) = A B + A C", "not (A B) = not A + not B",
                           "not (A + B) = not A . not B"};
    for (int n = 0; n < 10; n++) {
        int holds = 0;
        for (int k = 0; k < 8; k++)
            holds += rule(n, k >> 2 & 1, k >> 1 & 1, k & 1);
        printf("holds for %d of 8 inputs: %s\n", holds, names[n]);
    }
    /* NAND alone: NOT is a NAND with its inputs joined; the rest follow. */
    int matches[4] = {0, 0, 0, 0};
    for (int k = 0; k < 4; k++) {
        int a = k >> 1 & 1, b = k & 1, t = nand(a, b);
        matches[0] += nand(a, a) == 1 - a;
        matches[1] += nand(t, t) == (a & b);
        matches[2] += nand(nand(a, a), nand(b, b)) == (a | b);
        matches[3] += nand(nand(a, t), nand(b, t)) == (a ^ b);
    }
    const char *built[] = {"NOT from 1 NAND", "AND from 2 NANDs", "OR from 3 NANDs", "XOR from 4 NANDs"};
    for (int k = 0; k < 4; k++)
        printf("%s: right on %d of 4 inputs\n", built[k], matches[k]);
    return 0;
}
