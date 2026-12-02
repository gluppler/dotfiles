// A debouncer in hardware, run on the button in the figure. The pin passes through a
// two-flip-flop synchroniser on a 1 MHz clock and is sampled once a millisecond; a new level
// is accepted only after five equal samples in a row.
`timescale 1ns / 1ps

module debouncer #(parameter integer DIVIDE = 1000, parameter integer SAMPLES = 5)
    (input clk, input rst, input pin, output reg level, output tick, output sample);
    reg [1:0] sync;
    reg [9:0] divider;
    reg [2:0] count;  // samples in a row that differ from the output
    assign tick = divider == DIVIDE - 1;  // once a millisecond
    assign sample = sync[1];
    always @(posedge clk)
        if (rst) begin
            // 1 is released, with a pull-up. The divider starts three clocks short of a tick, so each
            // sample lands just after the millisecond, once the synchroniser has caught up.
            sync <= 2'b11; divider <= DIVIDE - 3; count <= 3'd0; level <= 1'b1;
        end else begin
            sync <= {sync[0], pin};
            divider <= tick ? 10'd0 : divider + 10'd1;
            if (tick) begin
                if (sample == level) count <= 3'd0;
                else if (count + 3'd1 >= SAMPLES) begin
                    level <= sample;
                    count <= 3'd0;
                end else count <= count + 3'd1;
            end
        end
endmodule

module debounce_tb;
    reg clk = 0, rst = 1, pin = 1;
    wire level, tick, sample;
    integer when [0:12], value [0:12];
    integer raw [0:40], clean [0:40], changes [0:1];
    integer d, ms, k, found, prior, raw_changes, clean_changes;  // "before" is a SystemVerilog keyword

    debouncer button(.clk(clk), .rst(rst), .pin(pin), .level(level), .tick(tick), .sample(sample));

    always #500 clk = ~clk;  // 1 MHz

    // The contact, in tenths of a millisecond: (when it changed, the new level).
    initial begin
        when[0] = 0;    value[0] = 1;  when[1] = 50;   value[1] = 0;  when[2] = 54;   value[2] = 1;
        when[3] = 59;   value[3] = 0;  when[4] = 61;   value[4] = 1;  when[5] = 68;   value[5] = 0;
        when[6] = 70;   value[6] = 1;  when[7] = 73;   value[7] = 0;  when[8] = 250;  value[8] = 1;
        when[9] = 253;  value[9] = 0;  when[10] = 258; value[10] = 1; when[11] = 260; value[11] = 0;
        when[12] = 264; value[12] = 1;
        for (d = 1; d < 13; d = d + 1)
            #((when[d] - when[d - 1]) * 100000) pin = value[d];
    end

    initial begin
        @(negedge clk) rst = 0;
        found = 0;
        for (ms = 0; ms <= 40; ms = ms + 1) begin
            @(posedge clk);
            while (!tick) @(posedge clk);
            raw[ms] = sample;  // what this edge samples, read before the edge's updates land
            prior = level;
            #1;
            clean[ms] = level;
            if (level != prior) begin
                changes[found] = ms;
                found = found + 1;
            end
        end
        $display("ms         0         10        20        30        40");
        $write("raw        ");
        for (k = 0; k <= 40; k = k + 1) $write("%0d", raw[k]);
        $write("\ndebounced  ");
        for (k = 0; k <= 40; k = k + 1) $write("%0d", clean[k]);
        $display("");
        $display("pressed: the output falls at %0d ms, %0d ms after the first bounce at 5 ms", changes[0], changes[0] - 5);
        $display("released: the output rises at %0d ms, %0d ms after the contact opens at 25 ms", changes[1],
                 changes[1] - 25);
        raw_changes = 0; clean_changes = 0;
        for (k = 1; k <= 40; k = k + 1) begin
            raw_changes = raw_changes + (raw[k] != raw[k - 1]);
            clean_changes = clean_changes + (clean[k] != clean[k - 1]);
        end
        $display("level changes: %0d in the raw samples, %0d after debouncing", raw_changes, clean_changes);
        $finish(0);
    end
endmodule
