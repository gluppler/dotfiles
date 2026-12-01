// Choosing a fuse. A fuse carries its rating only in a laboratory at 25 C. Makers advise loading it to about
// 75 % of the rating, and less when it is hot; this program takes a typical loss of 0.25 % of the rating per degree
// above 25 C. The rating is the load divided by both factors, rounded up to the next standard value. Switching on
// a capacitive load draws a surge, and a fuse melts on I^2 t, the integral of the current squared: a capacitor C
// charged from V through a resistance R takes V^2 C / (2 R). To survive that surge many thousands of times the
// fuse's melting I^2 t should be about five times larger. A resettable PTC fuse trips when its own heating lifts it
// to its switching temperature, so its hold current falls as the square root of the margin left, 125 C here.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module fuse;
    real ratings [0:13];
    real amps, factor, least, pick, v, r, c, i2t, hold;
    integer i, k, ambient, cuf, t;

    initial begin
        ratings[0] = 0.5; ratings[1] = 0.63; ratings[2] = 0.8; ratings[3] = 1.0; ratings[4] = 1.25; ratings[5] = 1.6;
        ratings[6] = 2.0; ratings[7] = 2.5; ratings[8] = 3.15; ratings[9] = 4.0; ratings[10] = 5.0; ratings[11] = 6.3;
        ratings[12] = 8.0; ratings[13] = 10.0;
        $display("  load                  A   ambient C   factor   at least A   fuse A");
        for (i = 0; i < 4; i = i + 1) begin
            case (i)
                0: begin $write("  USB device          "); amps = 0.5; ambient = 25; end
                1: begin $write("  12 V fan board      "); amps = 1.2; ambient = 50; end
                2: begin $write("  motor driver        "); amps = 3.0; ambient = 70; end
                default: begin $write("  LED strip in a lamp "); amps = 4.0; ambient = 85; end
            endcase
            factor = 0.75 * (1 - 0.0025 * (ambient - 25));
            least = amps / factor;
            pick = 0.0;
            for (k = 0; k < 14; k = k + 1)
                if (pick == 0.0 && ratings[k] >= least)
                    pick = ratings[k];
            $display("%4.1f%12d%9.3f%13.3f%9.2f", amps, ambient, factor, least, pick);
        end
        $display("switching on a capacitor");
        $display("  capacitor uF    V   R ohm   peak A   tau us   I2t A2s   fuse I2t at least");
        for (i = 0; i < 4; i = i + 1) begin
            case (i)
                0: begin cuf = 100; v = 5.0; r = 0.5; end
                1: begin cuf = 470; v = 12.0; r = 0.2; end
                2: begin cuf = 1000; v = 24.0; r = 0.1; end
                default: begin cuf = 2200; v = 48.0; r = 0.05; end
            endcase
            c = cuf * 1e-6;
            i2t = v * v * c / (2 * r);
            $display("%14d%5.0f%8.2f%9.0f%9.0f%10.4f%20.4f", cuf, v, r, v / r, r * c * 1e6, i2t, 5 * i2t);
        end
        $display("a PTC fuse holding 1.10 A at 25 C, switching at 125 C; it trips at about twice its hold current");
        $display("  ambient C   hold A   trip A");
        for (i = 0; i < 6; i = i + 1) begin
            case (i)
                0: t = -20;
                1: t = 0;
                2: t = 25;
                3: t = 50;
                4: t = 70;
                default: t = 85;
            endcase
            hold = 1.10 * $sqrt((125 - t) / 100.0);
            $display("%11d%9.2f%9.2f", t, hold, 2 * hold);
        end
        $finish(0);
    end
endmodule
