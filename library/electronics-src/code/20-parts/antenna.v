// Antennas and range. A wave's length is c / f. A quarter-wave monopole over a ground plane is about lambda / 4,
// and a printed one on FR-4 is shorter, because part of its field is in the board: here by the square root of
// (1 + 4.4) / 2. Between two antennas in free space the received power follows the Friis formula, in decibels
// Pr = Pt + Gt + Gr - 20 log10(4 pi d / lambda), and the range is where that falls to the receiver's sensitivity
// less a fade margin. Obstacles near the straight line between them matter as well: the first Fresnel zone, of
// radius sqrt(lambda d1 d2 / d), should be mostly clear, which is why long links need tall masts.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module antenna;
    real PI, c, f, lam, low, high, pt, sens, allowed, d;
    integer k, dist_;

    initial begin
        PI = 3.14159265358979323846;
        c = 299792458.0;
        $display("  band        lambda mm   quarter wave mm   printed on FR-4 mm");
        for (k = 0; k < 5; k = k + 1) begin
            case (k)
                0: begin $write("  433 MHz   "); f = 433.92e6; end
                1: begin $write("  868 MHz   "); f = 868e6; end
                2: begin $write("  915 MHz   "); f = 915e6; end
                3: begin $write("  2.4 GHz   "); f = 2.44e9; end
                default: begin $write("  5.8 GHz   "); f = 5.8e9; end
            endcase
            lam = c / f * 1000;
            $display("%11.1f%18.1f%21.1f", lam, lam / 4, lam / 4 / $sqrt(2.7));
        end
        $display("  distance m   free-space loss dB at 433.92 MHz   at 2.44 GHz");
        dist_ = 1;
        for (k = 0; k < 4; k = k + 1) begin
            low = 20 * $log10(4 * PI * dist_ / (c / 433.92e6));
            high = 20 * $log10(4 * PI * dist_ / (c / 2.44e9));
            $display("%12d%35.2f%14.2f", dist_, low, high);
            dist_ = dist_ * 10;
        end
        $display("range in free space, 2 dBi antennas at both ends, 10 dB fade margin");
        $display("  radio               Pt dBm   sensitivity dBm   allowed dB   range m");
        for (k = 0; k < 4; k = k + 1) begin
            case (k)
                0: begin $write("  BLE 1 Mb/s          "); f = 2.44e9; pt = 0.0; sens = -95.0; end
                1: begin $write("  Wi-Fi 54 Mb/s       "); f = 2.44e9; pt = 17.0; sens = -74.0; end
                2: begin $write("  LoRa SF7 868 MHz    "); f = 868e6; pt = 14.0; sens = -123.0; end
                default: begin $write("  LoRa SF12 868 MHz   "); f = 868e6; pt = 14.0; sens = -137.0; end
            endcase
            allowed = pt + 2.0 + 2.0 - (sens + 10.0);
            d = c / f / (4 * PI) * $pow(10, allowed / 20);
            $display("%6.0f%18.0f%13.0f%10.0f", pt, sens, allowed, d);
        end
        $display("  link                 distance m   Fresnel radius at midpoint m");
        for (k = 0; k < 4; k = k + 1) begin
            case (k)
                0: begin $write("  2.44 GHz            "); f = 2.44e9; d = 100.0; end
                1: begin $write("  2.44 GHz            "); f = 2.44e9; d = 1000.0; end
                2: begin $write("  868 MHz             "); f = 868e6; d = 1000.0; end
                default: begin $write("  868 MHz             "); f = 868e6; d = 10000.0; end
            endcase
            $display("%11.0f%30.2f", d, $sqrt(c / f * (d / 2) * (d / 2) / d));
        end
        $finish(0);
    end
endmodule
