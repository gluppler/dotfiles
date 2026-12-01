/* Four caches of 1 KiB with 16-byte lines and least-recently-used replacement, against four ways of walking
   memory. A line's address splits into a tag, a set index and an offset; with W ways a cache has 64 / W sets, and
   a line may sit in any way of its own set. Arrays exactly 1 KiB apart land in the same sets: a direct-mapped
   cache throws each line out to load the other array's, and three arrays defeat two ways. Walking a 32 x 32
   matrix of 4-byte numbers down its columns strides 128 bytes, which crowds a few sets; only full associativity
   keeps the lines long enough to reuse. Average access time = hit time + miss rate x miss penalty, level by level. */
#include <stdio.h>

static int trace[1024];

static int make(int n)
{
    int i, r, c, len = 0;
    if (n == 0)
        for (i = 0; i < 256; i++) {
            trace[len++] = 4 * i;
            trace[len++] = 1024 + 4 * i;
        }
    else if (n == 1)
        for (i = 0; i < 256; i++) {
            trace[len++] = 4 * i;
            trace[len++] = 1024 + 4 * i;
            trace[len++] = 2048 + 4 * i;
        }
    else if (n == 2)
        for (r = 0; r < 32; r++)
            for (c = 0; c < 32; c++)
                trace[len++] = 4 * (32 * r + c);
    else
        for (c = 0; c < 32; c++)
            for (r = 0; r < 32; r++)
                trace[len++] = 4 * (32 * r + c);
    return len;
}

static int run(int ways, int len)
{
    int tags[64], used[64], sets = 64 / ways, hits = 0, t, w;
    for (w = 0; w < 64; w++) {
        tags[w] = -1;
        used[w] = 0;
    }
    for (t = 0; t < len; t++) {
        int line = trace[t] / 16, s = line % sets, tag = line / sets, base = s * ways, way = -1;
        for (w = base; w < base + ways; w++)
            if (tags[w] == tag)
                way = w;
        if (way >= 0)
            hits++;
        else {
            way = base;
            for (w = base; w < base + ways; w++)
                if (used[w] < used[way])
                    way = w;
            tags[way] = tag;
        }
        used[way] = t + 1;
    }
    return hits;
}

int main(void)
{
    static const char *names[] = {"a[i] + b[i], arrays 1 KiB apart", "a[i] + b[i] + c[i], 1 KiB apart",
                                  "32 x 32 matrix, along its rows", "32 x 32 matrix, down its columns"};
    static const int ways[] = {1, 2, 4, 64};
    double l1 = 1.0, m1 = 0.05, l2 = 4.0, m2 = 0.20, dram = 80.0;
    int n, k;
    printf("hit rate, %%                        direct  2-way  4-way  fully\n");
    for (n = 0; n < 4; n++) {
        int len = make(n);
        printf("%-34s", names[n]);
        for (k = 0; k < 4; k++)
            printf("%7.1f", 100.0 * run(ways[k], len) / len);
        printf("\n");
    }
    printf("L1 %.0f ns, %.0f %% misses; L2 %.0f ns, %.0f %% of those miss; DRAM %.0f ns\n", l1, m1 * 100, l2, m2 * 100,
           dram);
    printf("  average access, L1 and DRAM:        %.2f ns\n", l1 + m1 * dram);
    printf("  average access, L1, L2 and DRAM:    %.2f ns\n", l1 + m1 * (l2 + m2 * dram));
    return 0;
}
