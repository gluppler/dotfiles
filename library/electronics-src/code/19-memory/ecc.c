/* A SEC-DED Hamming code: single error correcting, double error detecting. Eight data bits sit at positions 3, 5,
   6, 7, 9, 10, 11 and 12 of a codeword; the check bit at position 1, 2, 4 or 8 makes even the parity of every
   position with that bit set in its number. On reading, the XOR of the numbers of all positions holding a 1 is
   the syndrome: zero if nothing changed, otherwise the number of the flipped bit. An overall parity bit at
   position 0 tells one error (parity wrong) from two (parity right, syndrome not zero), which can be detected
   but not corrected. A k-bit word needs r check bits with 2^r >= k + r + 1, plus the parity bit. The Verilog
   modules secded_enc and secded_dec are the hardware: XOR trees. */
#include <stdio.h>

static const int DATA[8] = {3, 5, 6, 7, 9, 10, 11, 12};

static unsigned encode(unsigned d)
{
    unsigned c = 0, bit;
    int k, i, p;
    for (k = 0; k < 8; k++)
        if (d >> k & 1)
            c |= 1u << DATA[k];
    for (p = 1; p <= 8; p <<= 1) {
        bit = 0;
        for (i = 1; i < 13; i++)
            if (i & p && c >> i & 1)
                bit ^= 1;
        c |= bit << p;
    }
    bit = 0;
    for (i = 1; i < 13; i++)
        bit ^= c >> i & 1;
    return c | bit;
}

/* Returns the data; sets the syndrome, the parity and a status: 0 ok, 1 corrected, 2 uncorrectable, 3 double. */
static unsigned decode(unsigned c, int *s, int *parity, int *status)
{
    unsigned d = 0;
    int i, k;
    *s = 0;
    *parity = 0;
    for (i = 0; i < 13; i++)
        if (c >> i & 1) {
            *parity ^= 1;
            *s ^= i;
        }
    if (*parity && *s <= 12) {
        c ^= 1u << *s;
        *status = 1;
    } else if (*parity)
        *status = 2;
    else if (*s)
        *status = 3;
    else
        *status = 0;
    for (k = 0; k < 8; k++)
        d |= (c >> DATA[k] & 1) << k;
    return d;
}

static void bits13(unsigned c)
{
    int i;
    for (i = 12; i >= 0; i--)
        putchar('0' + (int)(c >> i & 1));
}

int main(void)
{
    static const char *names[] = {"none", "bit 0, the parity bit", "bit 3, data bit 0", "bit 8, a check bit",
                                  "bit 12, data bit 7", "bits 3 and 5", "bits 1 and 2"};
    static const unsigned flips[] = {0, 1, 1u << 3, 1u << 8, 1u << 12, 1u << 3 | 1u << 5, 1u << 1 | 1u << 2};
    unsigned code = encode(0xA5), d;
    int n, s, parity, status, fixed = 0, caught = 0, i, j, k, r;
    printf("data a5 -> codeword ");
    bits13(code);
    printf(" (bit 12 on the left)\n");
    printf("change                 codeword       syndrome  parity  result\n");
    for (n = 0; n < 7; n++) {
        d = decode(code ^ flips[n], &s, &parity, &status);
        printf("%-23s", names[n]);
        bits13(code ^ flips[n]);
        printf("%10d%8d  ", s, parity);
        if (status == 1)
            printf("corrected bit %d", s);
        else
            printf("%s", status == 2 ? "uncorrectable" : status == 3 ? "double error" : "ok");
        printf(", data %02x\n", d);
    }
    for (k = 0; k < 256; k++) {
        unsigned c = encode((unsigned)k);
        for (i = 0; i < 13; i++) {
            if (decode(c ^ 1u << i, &s, &parity, &status) == (unsigned)k)
                fixed++;
            for (j = i + 1; j < 13; j++) {
                decode(c ^ 1u << i ^ 1u << j, &s, &parity, &status);
                if (status == 3)
                    caught++;
            }
        }
    }
    printf("all 256 bytes: %d of %d single errors corrected, %d of %d double errors detected\n", fixed, 256 * 13,
           caught, 256 * 78);
    printf("data bits  check bits  codeword  overhead %%\n");
    for (k = 8; k <= 256; k *= 2) {
        r = 1;
        while ((1 << r) < k + r + 1)
            r++;
        printf("%9d%12d%10d%12.1f\n", k, r + 1, k + r + 1, (r + 1) * 100.0 / k);
    }
    return 0;
}
