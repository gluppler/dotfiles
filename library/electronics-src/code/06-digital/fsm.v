// A traffic light as a state machine, run from a 32-bit millisecond clock that wraps round.
`timescale 1ns / 1ps

module traffic(input clk, input rst, input [31:0] ms, output reg [1:0] state);
    localparam GREEN = 2'd0, YELLOW = 2'd1, RED = 2'd2;
    reg [31:0] since, hold;

    always @(*)
        case (state)  // milliseconds in each state
            YELLOW: hold = 32'd4000;
            default: hold = 32'd30000;
        endcase

    always @(posedge clk)
        if (rst) begin
            state <= GREEN;
            since <= ms;
        end else if (ms - since >= hold) begin  // unsigned: the elapsed time stays right across the wrap
            state <= state == GREEN ? YELLOW : state == YELLOW ? RED : GREEN;
            since <= ms;
        end
endmodule

module traffic_tb;
    reg clk = 0, rst = 1;
    reg [31:0] start, ms, t;
    wire [1:0] state;
    reg [1:0] shown;

    traffic light(.clk(clk), .rst(rst), .ms(ms), .state(state));

    initial begin
        start = 32'hFFFF_FFFF - 32'd9999;  // the clock wraps to 0 ten seconds in
        ms = start;
        $display("clock starts at %0d, ten seconds before it wraps", start);
        #1 clk = 1; #1 clk = 0; rst = 0;  // reset: GREEN, since = start
        shown = state;
        for (t = 1; t <= 140000; t = t + 1) begin
            ms = start + t;  // wraps, as a hardware counter does
            #1 clk = 1; #1 clk = 0;
            if (state != shown) begin
                shown = state;
                case (state)
                    2'd0: $display("after %6d ms (clock %10d): GREEN", t, ms);
                    2'd1: $display("after %6d ms (clock %10d): YELLOW", t, ms);
                    default: $display("after %6d ms (clock %10d): RED", t, ms);
                endcase
            end
        end
        $finish(0);
    end
endmodule
