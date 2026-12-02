/* Reading resistor markings: colour bands, four or five of them with the last for tolerance; the
   three- and four-digit codes on chip resistors, with R standing for the decimal point; and the
   EIA-96 code, two digits for an E96 value and a letter for the multiplier. */
#include <ctype.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char *COLOURS[10] = {"black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"};
static const char *TOL_NAMES[8] = {"brown", "red", "green", "blue", "violet", "grey", "gold", "silver"};
static const double TOL_VALUES[8] = {1.0, 2.0, 0.5, 0.25, 0.1, 0.05, 5.0, 10.0};
static const char LETTERS[] = "ZYRXSABHCDEF";
static const int LETTER_EXP[12] = {-3, -2, -2, -1, -1, 0, 1, 1, 2, 3, 4, 5};

/* n times 10 to the e, multiplying or dividing by an exact power of ten. */
static double scaled(double n, int e)
{
    double p = 1.0;
    for (int i = 0; i < abs(e); i++)
        p = p * 10;
    return e >= 0 ? n * p : n / p;
}

/* A resistance in ohm, kohm, Mohm or mohm to three significant figures. */
static void show(double v)
{
    double x;
    const char *unit;
    if (v == 0) {
        printf("0 ohm");
        return;
    }
    if (v >= 1e6) {
        x = v / 1e6;
        unit = "Mohm";
    } else if (v >= 1e3) {
        x = v / 1e3;
        unit = "kohm";
    } else if (v >= 1) {
        x = v;
        unit = "ohm";
    } else {
        x = v * 1e3;
        unit = "mohm";
    }
    printf(x >= 100 ? "%.0f %s" : x >= 10 ? "%.1f %s" : "%.2f %s", x, unit);
}

/* A tolerance with no trailing zeros: 5, 0.5 or 0.25. */
static void percent(double t)
{
    printf(t == floor(t) ? "%.0f" : t * 10 == floor(t * 10) ? "%.1f" : "%.2f", t);
}

static int colour(const char *name)
{
    for (int i = 0; i < 10; i++)
        if (strcmp(COLOURS[i], name) == 0)
            return i;
    return -1;
}

int main(void)
{
    const char *sets[5][5] = {{"brown", "black", "orange", "gold"},
                              {"red", "red", "gold", "gold"},
                              {"blue", "grey", "red", "silver"},
                              {"orange", "orange", "black", "brown", "brown"},
                              {"green", "blue", "black", "black", "brown"}};
    const int counts[5] = {4, 4, 4, 5, 5};
    for (int s = 0; s < 5; s++) {
        int count = counts[s], n = 0;
        for (int i = 0; i < count - 2; i++)
            n = n * 10 + colour(sets[s][i]);
        const char *m = sets[s][count - 2];
        int e = colour(m) >= 0 ? colour(m) : strcmp(m, "gold") == 0 ? -1 : -2;
        double v = scaled(n, e), t = 0;
        for (int i = 0; i < 8; i++)
            if (strcmp(TOL_NAMES[i], sets[s][count - 1]) == 0)
                t = TOL_VALUES[i];
        for (int i = 0; i < count; i++)
            printf("%s%s", sets[s][i], i == count - 1 ? ": " : " ");
        show(v);
        printf(" +/-");
        percent(t);
        printf("%%, so ");
        show(v * (1 - t / 100));
        printf(" to ");
        show(v * (1 + t / 100));
        printf("\n");
    }
    const char *codes[10] = {"103", "472", "1002", "2490", "4R7", "R010", "000", "01C", "68X", "44D"};
    for (int c = 0; c < 10; c++) {
        const char *code = codes[c];
        int len = (int)strlen(code), point = -1;
        for (int i = 0; i < len - 1; i++)
            if (code[i] == 'R')
                point = i;
        if (point >= 0) {
            int n = 0;
            for (int i = 0; i < len; i++)
                if (code[i] != 'R')
                    n = n * 10 + (code[i] - '0');
            printf("%s: R marks the point: ", code);
            show(scaled(n, -(len - 1 - point)));
            printf("\n");
        } else if (isalpha((unsigned char)code[len - 1])) {
            int index = (code[0] - '0') * 10 + (code[1] - '0'), e = 0;
            for (int i = 0; i < 12; i++)
                if (LETTERS[i] == code[len - 1])
                    e = LETTER_EXP[i];
            int value = (int)floor(100 * pow(10, (index - 1) / 96.0) + 0.5);
            printf("%s: EIA-96, %c%c is %d and %c is x", code, code[0], code[1], value, code[len - 1]);
            if (e >= 0)
                printf("%.0f", scaled(1, e));
            else
                printf("%.*f", -e, scaled(1, e));
            printf(": ");
            show(scaled(value, e));
            printf("\n");
        } else {
            int n = 0, e = code[len - 1] - '0';
            for (int i = 0; i < len - 1; i++)
                n = n * 10 + (code[i] - '0');
            double v = scaled(n, e);
            if (v == 0) {
                printf("%s: zero ohms, a jumper\n", code);
            } else {
                printf("%s: %s digits, %d then %d zeros: ", code, len == 3 ? "three" : "four", n, e);
                show(v);
                printf("\n");
            }
        }
    }
    return 0;
}
