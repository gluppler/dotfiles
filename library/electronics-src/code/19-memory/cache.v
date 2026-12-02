// Four caches of 1 KiB with 16-byte lines and least-recently-used replacement, against four ways of walking
// memory. A line's address splits into a tag, a set index and an offset; with W ways a cache has 64 / W sets, and
// a line may sit in any way of its own set. Arrays exactly 1 KiB apart land in the same sets: a direct-mapped
// cache throws each line out to load the other array's, and three arrays defeat two ways. Walking a 32 x 32
// matrix of 4-byte numbers down its columns strides 128 bytes, which crowds a few sets; only full associativity
// keeps the lines long enough to reuse. Average access time = hit time + miss rate x miss penalty, level by level.
// Simulation only: a model of what a cache keeps, not the cache's hardware.
`timescale 1ns / 1ps
module cache;
    integer trace [0:1023];
    integer tags [0:63];
    integer used [0:63];
    integer n, k, i, r, c, len, ways, sets, hits, t, w, line, s, tag, base, way;
    real l1, m1, l2, m2, dram;

    initial begin
        $display("hit rate, %%                        direct  2-way  4-way  fully");
        for (n = 0; n < 4; n = n + 1) begin
            len = 0;
            case (n)
                0: begin
                    $write("a[i] + b[i], arrays 1 KiB apart   ");
                    for (i = 0; i < 256; i = i + 1) begin
                        trace[len] = 4 * i; trace[len + 1] = 1024 + 4 * i; len = len + 2;
                    end
                end
                1: begin
                    $write("a[i] + b[i] + c[i], 1 KiB apart   ");
                    for (i = 0; i < 256; i = i + 1) begin
                        trace[len] = 4 * i; trace[len + 1] = 1024 + 4 * i; trace[len + 2] = 2048 + 4 * i;
                        len = len + 3;
                    end
                end
                2: begin
                    $write("32 x 32 matrix, along its rows    ");
                    for (r = 0; r < 32; r = r + 1)
                        for (c = 0; c < 32; c = c + 1) begin trace[len] = 4 * (32 * r + c); len = len + 1; end
                end
                default: begin
                    $write("32 x 32 matrix, down its columns  ");
                    for (c = 0; c < 32; c = c + 1)
                        for (r = 0; r < 32; r = r + 1) begin trace[len] = 4 * (32 * r + c); len = len + 1; end
                end
            endcase
            for (k = 0; k < 4; k = k + 1) begin
                ways = k == 3 ? 64 : 1 << k;
                sets = 64 / ways;
                for (w = 0; w < 64; w = w + 1) begin tags[w] = -1; used[w] = 0; end
                hits = 0;
                for (t = 0; t < len; t = t + 1) begin
                    line = trace[t] / 16;
                    s = line % sets; tag = line / sets; base = s * ways; way = -1;
                    for (w = base; w < base + ways; w = w + 1) if (tags[w] == tag) way = w;
                    if (way >= 0) hits = hits + 1;
                    else begin
                        way = base;
                        for (w = base; w < base + ways; w = w + 1) if (used[w] < used[way]) way = w;
                        tags[way] = tag;
                    end
                    used[way] = t + 1;
                end
                $write("%7.1f", 100.0 * hits / len);
            end
            $display("");
        end
        l1 = 1.0; m1 = 0.05; l2 = 4.0; m2 = 0.20; dram = 80.0;
        $display("L1 %.0f ns, %.0f %% misses; L2 %.0f ns, %.0f %% of those miss; DRAM %.0f ns", l1, m1 * 100, l2, m2 * 100,
                 dram);
        $display("  average access, L1 and DRAM:        %.2f ns", l1 + m1 * dram);
        $display("  average access, L1, L2 and DRAM:    %.2f ns", l1 + m1 * (l2 + m2 * dram));
        $finish(0);
    end
endmodule
