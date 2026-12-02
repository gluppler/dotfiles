// A quadrature decoder in hardware: a two-flip-flop synchroniser on each line, then a step
// from the last state and the new one. The testbench prints the lookup table generated from
// the state sequence, turns the shaft forwards then backwards with one missed edge, and
// works out speed from the count.
`timescale 1ns / 1ps

module quadrature(input clk, input rst, input a, input b, output reg signed [15:0] count, output reg [7:0] errors);
    reg [1:0] sync_a, sync_b, last;
    wire [1:0] now = {sync_a[1], sync_b[1]};  // A and B, now in step with the clock
    always @(posedge clk)
        if (rst) begin
            sync_a <= 2'b00; sync_b <= 2'b00; last <= 2'b00;
            count <= 16'sd0; errors <= 8'd0;
        end else begin
            sync_a <= {sync_a[0], a};
            sync_b <= {sync_b[0], b};
            last <= now;
            case ({last, now})
                4'b0010, 4'b1011, 4'b1101, 4'b0100: count <= count + 16'sd1;  // forwards: 00 10 11 01
                4'b1000, 4'b1110, 4'b0111, 4'b0001: count <= count - 16'sd1;  // backwards
                4'b0011, 4'b1100, 4'b0110, 4'b1001: errors <= errors + 8'd1;  // both changed: an edge missed
                default: ;                                                     // no change
            endcase
        end
endmodule

module quadrature_tb;
    localparam real PI = 3.14159265358979323846;
    reg clk = 0, rst = 1, a = 0, b = 0;
    wire signed [15:0] count;
    wire [7:0] errors;
    integer step [0:15];
    integer sa [0:3], sb [0:3];  // the sequence of A and B turning forwards: A leads B by a quarter cycle
    integer k, na, nb, place, last, now, move, prior_count, prior_errors;
    real counts, dt;

    quadrature decoder(.clk(clk), .rst(rst), .a(a), .b(b), .count(count), .errors(errors));

    always #5 clk = ~clk;

    initial begin
        sa[0] = 0; sb[0] = 0; sa[1] = 1; sb[1] = 0; sa[2] = 1; sb[2] = 1; sa[3] = 0; sb[3] = 1;
        // Previous AB in bits 3 and 2, new AB in bits 1 and 0: +1 forwards, -1 backwards, 0 otherwise.
        for (k = 0; k < 16; k = k + 1) step[k] = 0;
        for (k = 0; k < 4; k = k + 1) begin
            na = sa[(k + 1) % 4]; nb = sb[(k + 1) % 4];
            step[sa[k] << 3 | sb[k] << 2 | na << 1 | nb] = 1;
            step[na << 3 | nb << 2 | sa[k] << 1 | sb[k]] = -1;
        end
        $write("step[16] = {");
        for (k = 0; k < 16; k = k + 1) begin
            if (k > 0) $write(", ");
            $write("%0d", step[k]);
        end
        $display("}");
        repeat (3) @(posedge clk);
        @(negedge clk) rst = 0;
        // Ten edges forwards, six back, a jump of two places (an edge missed), and two more forwards.
        place = 0; last = 0;
        for (k = 0; k < 19; k = k + 1) begin
            move = k < 10 ? 1 : k < 16 ? -1 : k == 16 ? 2 : 1;
            place = (place + move + 4) % 4;
            prior_count = count; prior_errors = errors;
            @(negedge clk) begin
                a = sa[place]; b = sb[place];
            end
            repeat (5) @(posedge clk);  // through the synchroniser and the decoder
            #1;
            now = sa[place] << 1 | sb[place];
            if (errors != prior_errors)
                $display("%b -> %b: step %2d, count %2d, an edge missed", last[1:0], now[1:0], count - prior_count, count);
            else
                $display("%b -> %b: step %2d, count %2d", last[1:0], now[1:0], count - prior_count, count);
            last = now;
        end
        $display("errors: %0d", errors);
        counts = 1440; dt = 0.01;  // counts a revolution (360 lines, four edges each), and the sampling period
        $display("96 counts in 10 ms: omega = 2 pi dn / (N dt) = %.3f rad/s, %.0f rpm", 2 * PI * 96 / (counts * dt),
                 96 / (counts * dt) * 60);
        $display("slowly, 3 counts in 10 ms reads %.3f rad/s; timing 3.2 ms between edges reads %.3f rad/s",
                 2 * PI * 3 / (counts * dt), 2 * PI / (counts * 0.0032));
        $finish(0);
    end
endmodule
