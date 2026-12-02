// SPI in hardware: both ends of a mode-0 link are the same 8-bit shift register, joined in a
// ring by MOSI and MISO. Each clock both sample on the rising edge and shift on the falling
// edge, so after eight clocks the controller and the device have swapped their bytes.
`timescale 1ns / 1ps

module spi_shifter(input sclk, input load, input [7:0] value, input in, output out);
    reg [7:0] data;
    reg held;               // the bit caught on the rising edge
    assign out = data[7];   // most significant bit first
    always @(posedge sclk) held <= in;
    always @(negedge sclk or posedge load)
        if (load) data <= value;
        else data <= {data[6:0], held};
endmodule

module spi_exchange;
    reg sclk = 0, load = 0;  // mode 0: the clock idles low
    reg [7:0] first_c = 8'hA5, first_d = 8'h3C;
    wire mosi, miso;
    integer mode, cpol, cpha, k;

    spi_shifter controller(.sclk(sclk), .load(load), .value(first_c), .in(miso), .out(mosi));
    spi_shifter device(.sclk(sclk), .load(load), .value(first_d), .in(mosi), .out(miso));

    initial begin
        for (mode = 0; mode < 4; mode = mode + 1) begin
            cpol = mode >> 1; cpha = mode & 1;
            $write("mode %0d: CPOL %0d, CPHA %0d: the clock idles ", mode, cpol, cpha);
            if (cpol) $write("high"); else $write("low");
            $write(", data is sampled on the ");
            if (cpha) $write("second"); else $write("first");
            if (cpol == cpha) $display(" edge, rising"); else $display(" edge, falling");
        end
        #10 load = 1;
        #10 load = 0;
        $display("before: controller %b, device %b", controller.data, device.data);
        for (k = 0; k < 8; k = k + 1) begin
            #50 sclk = 1;  // both ends sample
            #50 sclk = 0;  // both ends shift
            #1 $display("clock %0d: MOSI %b, MISO %b: controller %b, device %b", k + 1, device.held, controller.held,
                        controller.data, device.data);
        end
        $display("at 10 MHz a byte takes %.1f us, %.2f MB/s at most", 8 / 10e6 * 1e6, 10e6 / 8 / 1e6);
        $finish(0);
    end
endmodule
