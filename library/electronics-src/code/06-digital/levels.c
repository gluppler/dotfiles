/* Noise margins of four logic families, and which family can safely drive which. */
#include <stdio.h>

/* Levels in millivolts. */
struct family { const char *name, *short_name; int supply, vil, vih, vol, voh; };

static const struct family FAMILIES[] = {
    {"TTL (74LS), 5 V", "74LS", 5000, 800, 2000, 500, 2700},
    {"CMOS (74HC), 5 V", "74HC", 5000, 1500, 3500, 100, 4400},
    {"LVCMOS, 3.3 V", "3.3V", 3300, 800, 2000, 400, 2400},
    {"LVCMOS, 1.8 V", "1.8V", 1800, 630, 1170, 450, 1350},
};

int main(void)
{
    for (int k = 0; k < 4; k++) {
        const struct family *f = &FAMILIES[k];
        printf("%-16s: NM_H = V_OH - V_IH = %4d mV, NM_L = V_IL - V_OL = %4d mV\n", f->name, f->voh - f->vih,
               f->vil - f->vol);
    }
    printf("over: a higher supply than the input's; no: the levels do not meet\n");
    for (int k = 0; k < 4; k++) {
        const struct family *out = &FAMILIES[k];
        printf("%s drives: ", out->short_name);
        for (int j = 0; j < 4; j++) {
            const struct family *in = &FAMILIES[j];
            const char *word = out->supply > in->supply                       ? "over"
                               : out->voh >= in->vih && out->vol <= in->vil ? "ok"
                                                                              : "no";
            printf("%s%s %s", j ? ", " : "", in->short_name, word);
        }
        printf("\n");
    }
    return 0;
}
