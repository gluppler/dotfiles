/* SPI: the four modes, and one byte exchanged in mode 0. Each clock the controller sends a bit
   on MOSI as the device sends one on MISO, so the two shift registers swap their contents. */
#include <stdio.h>

static const char *bits8(int x)
{
    static char out[2][9];
    static int which;
    char *s = out[which ^= 1];
    for (int i = 0; i < 8; i++)
        s[i] = (char)('0' + (x >> (7 - i) & 1));
    s[8] = 0;
    return s;
}

int main(void)
{
    for (int mode = 0; mode < 4; mode++) {
        int cpol = mode >> 1, cpha = mode & 1;
        const char *edge = cpha == 0 ? (cpol == 0 ? "rising" : "falling") : (cpol == 0 ? "falling" : "rising");
        printf("mode %d: CPOL %d, CPHA %d: the clock idles %s, data is sampled on the %s edge, %s\n", mode, cpol, cpha,
               cpol == 0 ? "low" : "high", cpha == 0 ? "first" : "second", edge);
    }
    int controller = 0xA5, device = 0x3C;
    printf("before: controller %s, device %s\n", bits8(controller), bits8(device));
    for (int k = 0; k < 8; k++) {
        int mosi = controller >> 7, miso = device >> 7; /* most significant bit first */
        controller = (controller << 1 | miso) & 255;
        device = (device << 1 | mosi) & 255;
        printf("clock %d: MOSI %d, MISO %d: controller %s, device %s\n", k + 1, mosi, miso, bits8(controller),
               bits8(device));
    }
    printf("at 10 MHz a byte takes %.1f us, %.2f MB/s at most\n", 8 / 10e6 * 1e6, 10e6 / 8 / 1e6);
    return 0;
}
