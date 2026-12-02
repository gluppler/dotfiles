"""Four caches of 1 KiB with 16-byte lines and least-recently-used replacement, against four ways of walking
memory. A line's address splits into a tag, a set index and an offset; with W ways a cache has 64 / W sets, and
a line may sit in any way of its own set. Arrays exactly 1 KiB apart land in the same sets: a direct-mapped
cache throws each line out to load the other array's, and three arrays defeat two ways. Walking a 32 x 32
matrix of 4-byte numbers down its columns strides 128 bytes, which crowds a few sets; only full associativity
keeps the lines long enough to reuse. Average access time = hit time + miss rate x miss penalty, level by level."""


def run(ways, trace):
    sets = 64 // ways
    tags = [-1] * 64
    used = [0] * 64
    hits = 0
    for t, addr in enumerate(trace):
        line = addr // 16
        s, tag = line % sets, line // sets
        base = s * ways
        way = -1
        for w in range(base, base + ways):
            if tags[w] == tag:
                way = w
        if way >= 0:
            hits += 1
        else:
            way = base
            for w in range(base, base + ways):
                if used[w] < used[way]:
                    way = w
            tags[way] = tag
        used[way] = t + 1
    return hits


traces = (("a[i] + b[i], arrays 1 KiB apart", [x for i in range(256) for x in (4 * i, 1024 + 4 * i)]),
          ("a[i] + b[i] + c[i], 1 KiB apart", [x for i in range(256) for x in (4 * i, 1024 + 4 * i, 2048 + 4 * i)]),
          ("32 x 32 matrix, along its rows", [4 * (32 * r + c) for r in range(32) for c in range(32)]),
          ("32 x 32 matrix, down its columns", [4 * (32 * r + c) for c in range(32) for r in range(32)]))
print("hit rate, %                        direct  2-way  4-way  fully")
for name, trace in traces:
    print(f"{name:<34}" + "".join(f"{100 * run(ways, trace) / len(trace):7.1f}" for ways in (1, 2, 4, 64)))
l1, m1, l2, m2, dram = 1.0, 0.05, 4.0, 0.20, 80.0
print(f"L1 {l1:.0f} ns, {m1 * 100:.0f} % misses; L2 {l2:.0f} ns, {m2 * 100:.0f} % of those miss; DRAM {dram:.0f} ns")
print(f"  average access, L1 and DRAM:        {l1 + m1 * dram:.2f} ns")
print(f"  average access, L1, L2 and DRAM:    {l1 + m1 * (l2 + m2 * dram):.2f} ns")
