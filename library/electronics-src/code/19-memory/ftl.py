"""Flash cannot overwrite a page in place: a page is written once, then the whole block of pages around it must be
erased before it is written again. So a drive's flash translation layer writes each new copy of a logical page to
the next free page and marks the old copy stale. When free blocks run low it collects garbage: it picks the block
with the fewest valid pages, copies those pages forward and erases the block. Those copies are extra writes, and
write amplification = flash pages written / pages the host wrote. This simulation of 64 blocks of 32 pages, under
uniformly random overwrites, shows how spare space (over-provisioning, OP) brings it down. The estimate
(1 + OP) / (2 OP) counts all spare pages; this drive also keeps two blocks free for itself, so it does worse."""

BLOCKS, PAGES = 64, 32


def run(logical, writes):
    where = [-1] * logical
    owner = [-1] * (BLOCKS * PAGES)
    valid = [0] * BLOCKS
    free = [b for b in range(1, BLOCKS)]
    state = {"active": 0, "next": 0, "flash": 0}

    def program(page):
        if state["next"] == PAGES:
            state["active"] = free.pop(0)
            state["next"] = 0
        new = state["active"] * PAGES + state["next"]
        state["next"] += 1
        old = where[page]
        if old >= 0:
            owner[old] = -1
            valid[old // PAGES] -= 1
        where[page] = new
        owner[new] = page
        valid[state["active"]] += 1
        state["flash"] += 1

    def collect():
        victim = -1
        for b in range(BLOCKS):
            if b != state["active"] and b not in free and (victim < 0 or valid[b] < valid[victim]):
                victim = b
        for k in range(PAGES):
            page = owner[victim * PAGES + k]
            if page >= 0:
                program(page)
        free.append(victim)

    for page in range(logical):
        program(page)
    seed, host, start = 12345, 0, 0
    for n in range(2 * writes):
        if n == writes:
            host, start = 0, state["flash"]
        while len(free) < 2:
            collect()
        seed = (seed * 1103515245 + 12345) % 2147483648
        program(seed % logical)
        host += 1
    return (state["flash"] - start) / host


print(f"{BLOCKS} blocks of {PAGES} pages = {BLOCKS * PAGES} pages of flash; random overwrites after a warm-up")
print("logical pages  spare %  write amplification  estimate (1 + OP) / (2 OP)")
for logical in (1900, 1800, 1600, 1365, 1024):
    op = (BLOCKS * PAGES - logical) / logical
    print(f"{logical:13d}{op * 100:9.1f}{run(logical, 20000):21.2f}{(1 + op) / (2 * op):28.2f}")
