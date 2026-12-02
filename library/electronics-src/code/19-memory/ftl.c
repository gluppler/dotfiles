/* Flash cannot overwrite a page in place: a page is written once, then the whole block of pages around it must be
   erased before it is written again. So a drive's flash translation layer writes each new copy of a logical page to
   the next free page and marks the old copy stale. When free blocks run low it collects garbage: it picks the block
   with the fewest valid pages, copies those pages forward and erases the block. Those copies are extra writes, and
   write amplification = flash pages written / pages the host wrote. This simulation of 64 blocks of 32 pages, under
   uniformly random overwrites, shows how spare space (over-provisioning, OP) brings it down. The estimate
   (1 + OP) / (2 OP) counts all spare pages; this drive also keeps two blocks free for itself, so it does worse. */
#include <stdio.h>

#define BLOCKS 64
#define PAGES 32

static int where[BLOCKS * PAGES], owner[BLOCKS * PAGES], valid[BLOCKS], isfree[BLOCKS], queue[BLOCKS];
static int head, count, active, next;
static long flash;

static void program(int page)
{
    int new, old;
    if (next == PAGES) {
        active = queue[head];
        head = (head + 1) % BLOCKS;
        count--;
        isfree[active] = 0;
        next = 0;
    }
    new = active * PAGES + next++;
    old = where[page];
    if (old >= 0) {
        owner[old] = -1;
        valid[old / PAGES]--;
    }
    where[page] = new;
    owner[new] = page;
    valid[active]++;
    flash++;
}

static void collect(void)
{
    int victim = -1, b, k;
    for (b = 0; b < BLOCKS; b++)
        if (b != active && !isfree[b] && (victim < 0 || valid[b] < valid[victim]))
            victim = b;
    for (k = 0; k < PAGES; k++)
        if (owner[victim * PAGES + k] >= 0)
            program(owner[victim * PAGES + k]);
    queue[(head + count) % BLOCKS] = victim;
    count++;
    isfree[victim] = 1;
}

static double run(int logical, int writes)
{
    unsigned long long seed = 12345;
    long host = 0, start = 0;
    int i, n;
    for (i = 0; i < BLOCKS * PAGES; i++)
        owner[i] = where[i] = -1;
    for (i = 0; i < BLOCKS; i++) {
        valid[i] = 0;
        isfree[i] = i > 0;
        queue[i] = i + 1;
    }
    head = 0;
    count = BLOCKS - 1;
    active = 0;
    next = 0;
    flash = 0;
    for (i = 0; i < logical; i++)
        program(i);
    for (n = 0; n < 2 * writes; n++) {
        if (n == writes) {
            host = 0;
            start = flash;
        }
        while (count < 2)
            collect();
        seed = (seed * 1103515245 + 12345) % 2147483648ULL;
        program((int)(seed % (unsigned long long)logical));
        host++;
    }
    return (double)(flash - start) / host;
}

int main(void)
{
    static const int sizes[] = {1900, 1800, 1600, 1365, 1024};
    int i;
    printf("%d blocks of %d pages = %d pages of flash; random overwrites after a warm-up\n", BLOCKS, PAGES,
           BLOCKS * PAGES);
    printf("logical pages  spare %%  write amplification  estimate (1 + OP) / (2 OP)\n");
    for (i = 0; i < 5; i++) {
        double op = (double)(BLOCKS * PAGES - sizes[i]) / sizes[i];
        printf("%13d%9.1f%21.2f%28.2f\n", sizes[i], op * 100, run(sizes[i], 20000), (1 + op) / (2 * op));
    }
    return 0;
}
