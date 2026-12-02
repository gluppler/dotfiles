// Noise margins of four logic families, and which family can safely drive which.
// Integer millivolts throughout.
`timescale 1ns / 1ps
module levels;
    reg [8*16:1] name [0:3];  // padded to 16 characters
    reg [8*4:1] short [0:3];
    integer supply [0:3], vil [0:3], vih [0:3], vol [0:3], voh [0:3];
    integer k, j;

    task family(input integer k, input [8*16:1] long_name, input [8*4:1] short_name,
                input integer rail, input integer il, input integer ih, input integer ol, input integer oh);
        begin
            name[k] = long_name; short[k] = short_name;
            supply[k] = rail; vil[k] = il; vih[k] = ih; vol[k] = ol; voh[k] = oh;
        end
    endtask

    initial begin
        family(0, "TTL (74LS), 5 V ", "74LS", 5000, 800, 2000, 500, 2700);
        family(1, "CMOS (74HC), 5 V", "74HC", 5000, 1500, 3500, 100, 4400);
        family(2, "LVCMOS, 3.3 V   ", "3.3V", 3300, 800, 2000, 400, 2400);
        family(3, "LVCMOS, 1.8 V   ", "1.8V", 1800, 630, 1170, 450, 1350);
        for (k = 0; k < 4; k = k + 1)
            $display("%s: NM_H = V_OH - V_IH = %4d mV, NM_L = V_IL - V_OL = %4d mV", name[k], voh[k] - vih[k],
                     vil[k] - vol[k]);
        $display("over: a higher supply than the input's; no: the levels do not meet");
        for (k = 0; k < 4; k = k + 1) begin
            $write("%s drives: ", short[k]);
            for (j = 0; j < 4; j = j + 1) begin
                if (j > 0) $write(", ");
                if (supply[k] > supply[j]) $write("%s over", short[j]);
                else if (voh[k] >= vih[j] && vol[k] <= vil[j]) $write("%s ok", short[j]);
                else $write("%s no", short[j]);
            end
            $display("");
        end
        $finish(0);
    end
endmodule
