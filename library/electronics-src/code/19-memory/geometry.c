/* A DRAM chip is banks of rows of columns, each column as wide as the chip's data pins: capacity = bank groups x
   banks x rows x columns x width. A module puts enough chips side by side to fill a 64-bit bus, a rank, and may
   add a second rank or a ninth chip per rank for ECC. The memory controller splits each physical address into
   column, bank group, bank and row bits. This mapping puts the bank-group bits just above one 64-byte burst,
   so consecutive cache lines go to different bank groups and can overlap. The Verilog module addrmap is the
   hardware: pure wiring that slices the address. */
#include <stdio.h>

int main(void)
{
    static const char *names[] = {"DDR4 8 Gb x4", "DDR4 8 Gb x8", "DDR4 8 Gb x16", "DDR5 16 Gb x8",
                                  "LPDDR4 8 Gb channel"};
    static const long long spec[][5] = {{4, 4, 131072, 1024, 4}, {4, 4, 65536, 1024, 8}, {2, 4, 65536, 1024, 16},
                                        {8, 4, 65536, 1024, 8}, {1, 8, 65536, 1024, 16}};
    static const int mods[][3] = {{8, 8, 1}, {8, 8, 2}, {8, 16, 1}, {8, 4, 2}, {16, 8, 2}};
    static const unsigned long long addrs[] = {0x0, 0x40, 0x80, 0xC0, 0x100, 0x8000, 0x20000, 0x123456789ULL};
    int i;
    printf("chip                  groups  banks    rows  columns  width  capacity\n");
    for (i = 0; i < 5; i++) {
        const long long *s = spec[i];
        long long bits = s[0] * s[1] * s[2] * s[3] * s[4];
        printf("%-20s%8lld%7lld%8lld%9lld%7lld%7lld Gb\n", names[i], s[0], s[1], s[2], s[3], s[4], bits >> 30);
    }
    printf("DDR4 modules on a 64-bit bus:\n");
    for (i = 0; i < 5; i++) {
        int gb = mods[i][0], width = mods[i][1], ranks = mods[i][2];
        int per = 64 / width, ecc = (64 + 8 + width - 1) / width;
        printf("  %s of %d Gb x%d: %d chips per rank, %d with ECC, %d GB\n", ranks == 1 ? "one rank" : "two ranks",
               gb, width, per, ecc, ranks * per * gb / 8);
    }
    printf("address        row  bank  group  column  byte\n");
    for (i = 0; i < 8; i++) {
        unsigned long long a = addrs[i];
        unsigned long long byte = a & 7, col = (a >> 3 & 7) | (a >> 8 & 127) << 3;
        unsigned long long group = a >> 6 & 3, bank = a >> 15 & 3, row = a >> 17 & 65535;
        printf("0x%09llx %6llu%6llu%7llu%8llu%6llu\n", a, row, bank, group, col, byte);
    }
    return 0;
}
