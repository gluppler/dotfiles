// A UART transmitter in hardware, with a baud-rate divisor and sixteen ticks to a bit. The
// testbench works out the timing for each baud rate from a 16 MHz clock, then sends the letter
// A and reads the frame back off the line in the middle of each bit.
`timescale 1ns / 1ps

module uart_tx #(parameter integer DIVISOR = 9)  // f_clk / (16 baud), rounded
    (input clk, input rst, input send, input [7:0] data, output tx, output busy);
    reg [9:0] shift;      // the frame, sent from bit 0: start, D0 to D7, stop; all ones when idle
    reg [3:0] bits;       // bits still to send
    reg [15:0] prescale;  // clocks to each sixteenth of a bit
    reg [3:0] sixteenth;
    wire tick = prescale == DIVISOR - 1;
    assign tx = shift[0];
    assign busy = bits != 4'd0;
    always @(posedge clk)
        if (rst) begin
            shift <= 10'h3ff; bits <= 4'd0; prescale <= 16'd0; sixteenth <= 4'd0;
        end else if (!busy) begin
            prescale <= 16'd0; sixteenth <= 4'd0;
            if (send) begin
                shift <= {1'b1, data, 1'b0};
                bits <= 4'd10;
            end
        end else begin
            prescale <= tick ? 16'd0 : prescale + 16'd1;
            if (tick) begin
                sixteenth <= sixteenth + 4'd1;  // from 15 it wraps round to 0
                if (sixteenth == 4'd15) begin
                    shift <= {1'b1, shift[9:1]};
                    bits <= bits - 4'd1;
                end
            end
        end
endmodule

module uart_tb;
    reg clk = 0, rst = 1, send = 0;
    reg [7:0] data = 8'h00;
    wire tx, busy;
    real f_clk, actual, error;
    integer k, baud, divisor;
    integer frame [0:9];

    uart_tx #(.DIVISOR(9)) sender(.clk(clk), .rst(rst), .send(send), .data(data), .tx(tx), .busy(busy));

    always #31.25 clk = ~clk;  // 16 MHz

    initial begin
        f_clk = 16e6;
        $display("   baud   bit time  bytes/s  divisor  actual baud   error");
        for (k = 0; k < 5; k = k + 1) begin
            baud = k == 0 ? 9600 : k == 1 ? 19200 : k == 2 ? 57600 : k == 3 ? 115200 : 1000000;
            divisor = $rtoi(f_clk / (16 * baud) + 0.5);  // the nearest whole divisor, with 16 samples a bit
            actual = f_clk / (16 * divisor);
            error = (actual - baud) / baud * 100;
            $display("%7d %7.2f us  %7.0f  %7d  %11.1f  %5.2f%%", baud, 1e6 / baud, baud / 10.0, divisor, actual, error);
        end
        for (k = 0; k < 3; k = k + 1) begin
            error = k == 0 ? 0.16 : k == 1 ? 2.0 : 3.55;
            $display("%.2f%% off: by the middle of the stop bit the receiver samples %.3f bits from where it should",
                     error, 9.5 * error / 100);
        end
        $display("at %.2f%% the sample leaves the stop bit altogether; edge detection and noise use up much of that",
                 0.5 / 9.5 * 100);
        @(negedge clk) rst = 0;
        @(negedge clk) begin
            data = 8'h41;
            send = 1;
        end
        @(negedge tx) send = 0;  // the start bit has begun
        #4500;                   // to the middle of it: half of 144 clocks of 62.5 ns
        for (k = 0; k < 10; k = k + 1) begin
            frame[k] = tx;
            #9000;               // on to the middle of the next bit
        end
        $write("0x41, the letter A, in 8N1 as sent: %0d ", frame[0]);
        for (k = 1; k <= 8; k = k + 1) $write("%0d", frame[k]);
        $display(" %0d, %.1f us at 115200 baud", frame[9], 10.0 / 115200 * 1e6);
        $finish(0);
    end
endmodule
