// Flash cannot overwrite a page in place: a page is written once, then the whole block of pages around it must be
// erased before it is written again. So a drive's flash translation layer writes each new copy of a logical page to
// the next free page and marks the old copy stale. When free blocks run low it collects garbage: it picks the block
// with the fewest valid pages, copies those pages forward and erases the block. Those copies are extra writes, and
// write amplification = flash pages written / pages the host wrote. This simulation of 64 blocks of 32 pages, under
// uniformly random overwrites, shows how spare space (over-provisioning, OP) brings it down. The estimate
// (1 + OP) / (2 OP) counts all spare pages; this drive also keeps two blocks free for itself, so it does worse.
// Simulation only: a model of the drive's bookkeeping, run in the testbench.
`timescale 1ns / 1ps
module ftl;
    localparam integer BLOCKS = 64, PAGES = 32;
    integer where_ [0:BLOCKS * PAGES - 1];
    integer owner [0:BLOCKS * PAGES - 1];
    integer valid [0:BLOCKS - 1];
    integer isfree [0:BLOCKS - 1];
    integer queue [0:BLOCKS - 1];
    integer head, count, active, next_, logical, writes, i, n, k, b, victim, page, old, pnew;
    longint flash, host, start, seed;
    real op, amp;

    task put(input integer pg);
        begin
            if (next_ == PAGES) begin
                active = queue[head];
                head = (head + 1) % BLOCKS;
                count = count - 1;
                isfree[active] = 0;
                next_ = 0;
            end
            pnew = active * PAGES + next_;
            next_ = next_ + 1;
            old = where_[pg];
            if (old >= 0) begin
                owner[old] = -1;
                valid[old / PAGES] = valid[old / PAGES] - 1;
            end
            where_[pg] = pnew;
            owner[pnew] = pg;
            valid[active] = valid[active] + 1;
            flash = flash + 1;
        end
    endtask

    task collect;
        begin
            victim = -1;
            for (b = 0; b < BLOCKS; b = b + 1)
                if (b != active && !isfree[b] && (victim < 0 || valid[b] < valid[victim])) victim = b;
            for (k = 0; k < PAGES; k = k + 1) begin
                page = owner[victim * PAGES + k];
                if (page >= 0) put(page);
            end
            queue[(head + count) % BLOCKS] = victim;
            count = count + 1;
            isfree[victim] = 1;
        end
    endtask

    initial begin
        $display("%0d blocks of %0d pages = %0d pages of flash; random overwrites after a warm-up", BLOCKS, PAGES,
                 BLOCKS * PAGES);
        $display("logical pages  spare %%  write amplification  estimate (1 + OP) / (2 OP)");
        for (n = 0; n < 5; n = n + 1) begin
            case (n)
                0: logical = 1900;
                1: logical = 1800;
                2: logical = 1600;
                3: logical = 1365;
                default: logical = 1024;
            endcase
            writes = 20000;
            for (i = 0; i < BLOCKS * PAGES; i = i + 1) begin owner[i] = -1; where_[i] = -1; end
            for (i = 0; i < BLOCKS; i = i + 1) begin valid[i] = 0; isfree[i] = i > 0; queue[i] = i + 1; end
            head = 0; count = BLOCKS - 1; active = 0; next_ = 0; flash = 0;
            for (i = 0; i < logical; i = i + 1) put(i);
            seed = 12345; host = 0; start = 0;
            for (i = 0; i < 2 * writes; i = i + 1) begin
                if (i == writes) begin host = 0; start = flash; end
                while (count < 2) collect;
                seed = (seed * 1103515245 + 12345) % 2147483648;
                put(seed % logical);
                host = host + 1;
            end
            op = 1.0 * (BLOCKS * PAGES - logical) / logical;
            amp = 1.0 * (flash - start) / host;
            $display("%13d%9.1f%21.2f%28.2f", logical, op * 100, amp, (1 + op) / (2 * op));
        end
        $finish(0);
    end
endmodule
