/* Reading a capacitor's markings. Three characters give the value in picofarads: two figures and a
   power of ten, so 104 is 10 x 10^4 pF, 100 nF, and 100 is only 10 pF; a 9 as the power means x 0.1,
   and R stands for the decimal point, as in 4R7. A letter after gives the tolerance, and a digit and a
   letter the rated voltage, as 1H for 50 V. Values are worked in tenths of a picofarad, as whole
   numbers, the way a decoder in hardware would hold them. */
#include <stdio.h>
#include <string.h>

/* The value in tenths of a picofarad, or -1 if the code makes no sense. */
static long tenths(const char *code)
{
    int a = code[0] - '0', b = code[1] - '0', c = code[2] - '0';
    if (code[1] == 'R')
        return a * 10 + c;
    if (a < 0 || a > 9 || b < 0 || b > 9 || c < 0 || c > 9 || c == 8)
        return -1;
    if (c == 9)
        return a * 10 + b;
    long value = (a * 10 + b) * 10;
    for (int i = 0; i < c; i++)
        value *= 10;
    return value;
}

static void show(long value, const char *unit, long scale)
{
    long whole = value / scale, part = value % scale;
    printf("%ld", whole);
    if (part) {
        printf(".");
        while (part) {
            scale /= 10;
            printf("%ld", part / scale);
            part %= scale;
        }
    }
    printf(" %s", unit);
}

static void name(long value)
{
    if (value < 10000)
        show(value, "pF", 10);
    else if (value < 10000000)
        show(value, "nF", 10000);
    else
        show(value, "uF", 10000000);
}

static const char *TOL[][2] = {{"B", "+/-0.1 pF"}, {"C", "+/-0.25 pF"}, {"D", "+/-0.5 pF"}, {"F", "+/-1%"},
                               {"G", "+/-2%"},     {"J", "+/-5%"},      {"K", "+/-10%"},    {"M", "+/-20%"},
                               {"Z", "+80/-20%"}};
static const char *VOLTS[][2] = {{"0G", "4"},  {"0J", "6.3"}, {"1A", "10"},  {"1C", "16"},  {"1E", "25"}, {"1V", "35"},
                                 {"1H", "50"}, {"2A", "100"}, {"2E", "250"}, {"2W", "450"}, {"2J", "630"}};

static const char *lookup(const char *table[][2], int n, const char *key)
{
    for (int i = 0; i < n; i++)
        if (strcmp(table[i][0], key) == 0)
            return table[i][1];
    return "?";
}

int main(void)
{
    const char *codes[] = {"4R7", "109", "100", "101", "471", "222", "103", "473", "104", "224", "105", "226", "108"};
    for (int i = 0; i < 13; i++) {
        long value = tenths(codes[i]);
        printf("%s: ", codes[i]);
        if (value >= 0)
            name(value);
        else
            printf("not a value code");
        printf("\n");
    }
    printf("tolerance letters: ");
    for (int i = 0; i < 9; i++)
        printf("%s%s %s", i ? ", " : "", TOL[i][0], TOL[i][1]);
    printf("\nvoltage codes: ");
    for (int i = 0; i < 11; i++)
        printf("%s%s %s V", i ? ", " : "", VOLTS[i][0], VOLTS[i][1]);
    printf("\n");
    const char *marks[] = {"104K1H", "475M1A", "220J2A"};
    for (int i = 0; i < 3; i++) {
        char value[4] = {0}, tol[2] = {0};
        memcpy(value, marks[i], 3);
        tol[0] = marks[i][3];
        printf("%s: ", marks[i]);
        name(tenths(value));
        printf(", %s, %s V\n", lookup(TOL, 9, tol), lookup(VOLTS, 11, marks[i] + 4));
    }
    return 0;
}
