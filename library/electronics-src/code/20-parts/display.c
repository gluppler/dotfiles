/* Feeding a display. A frame is width x height pixels of b bits, and redrawing it f times a second takes
   w h b f bits per second. Small displays keep their own frame memory, take SPI and are sent only what changes;
   larger ones are streamed continuously, over parallel RGB, LVDS, MIPI DSI or HDMI, with blanking time between
   lines and frames that this program takes as 25 %. MIPI DSI carries up to four lanes, each here at 1 Gb/s. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    static const char *names[] = {"0.96 in OLED, mono", "1.3 in TFT, RGB565", "2.8 in TFT, RGB565",
                                  "4.3 in TFT, RGB888", "7 in TFT, RGB888"};
    static const int ws[] = {128, 240, 320, 480, 800}, hs[] = {64, 240, 240, 272, 480}, bs[] = {1, 16, 16, 24, 24};
    static const int sw[] = {800, 1280, 1920, 2560, 3840}, sh[] = {480, 720, 1080, 1440, 2160};
    char size[16];
    double bits, clock, gbps;
    int k, lanes;
    printf("  display               pixels    bits   frame KiB   SPI MHz for 30 fps   fps on 40 MHz SPI\n");
    for (k = 0; k < 5; k++) {
        bits = (double)ws[k] * hs[k] * bs[k];
        snprintf(size, sizeof size, "%dx%d", ws[k], hs[k]);
        printf("  %-20s%9s%6d%12.1f%21.1f%20.1f\n", names[k], size, bs[k], bits / 8 / 1024, bits * 30 / 1e6,
               40e6 / bits);
    }
    printf("streamed at 60 fps, RGB888, 25 %% blanking\n");
    printf("  resolution   pixel clock MHz    Gb/s   DSI lanes\n");
    for (k = 0; k < 5; k++) {
        clock = (double)sw[k] * sh[k] * 60 * 1.25;
        gbps = clock * 24 / 1e9;
        lanes = (int)ceil(gbps);
        snprintf(size, sizeof size, "%dx%d", sw[k], sh[k]);
        printf("  %-12s%16.2f%8.3f%12d%s\n", size, clock / 1e6, gbps, lanes,
               lanes <= 4 ? "" : "   beyond four: compress or use eDP");
    }
    return 0;
}
