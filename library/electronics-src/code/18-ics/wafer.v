// Dies per wafer, yield and cost. A round wafer of diameter d holds about N = pi (d/2)^2 / A - pi d / sqrt(2 A)
// dies of area A; the second term counts the partial dies lost round the edge. Random defects, D0 per unit area,
// spoil dies. With defects that cluster, the yield is Y = (1 + D0 A / alpha)^-alpha with alpha about 2; the
// Poisson model, which assumes no clustering, gives the lower Y = exp(-D0 A). Each good die costs the wafer's
// price over N Y, so the cost of a die grows faster than its area. Moore's law: the transistors on a chip
// doubled about every two years, N(t) = N0 2^((t - t0) / 2).
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module wafer;
    localparam real PI = 3.14159265358979323846;
    real d, wafer_cost, d0, area, y, poisson, good, mono, chiplets;
    real areas [0:4];
    real cost [0:4];
    integer i, dies, year;

    initial begin
        d = 300.0; wafer_cost = 17000.0; d0 = 0.001;
        areas[0] = 25.0; areas[1] = 100.0; areas[2] = 200.0; areas[3] = 400.0; areas[4] = 800.0;
        $display("300 mm wafer costing 17000 dollars, 0.1 defects per square cm:");
        $display("    area   dies   yield  Poisson   good dies   dollars per good die");
        for (i = 0; i < 5; i = i + 1) begin
            area = areas[i];
            dies = $rtoi(PI * $pow(d / 2, 2) / area - PI * d / $sqrt(2 * area));
            y = $pow(1 + d0 * area / 2, -2);
            poisson = $exp(-d0 * area);
            good = dies * y;
            cost[i] = wafer_cost / good;
            $display("  %4.0f mm2 %5d %6.1f %% %6.1f %% %10.1f %10.2f", area, dies, y * 100, poisson * 100, good,
                     wafer_cost / good);
        end
        mono = (cost[4] + 120) / 0.99;
        chiplets = (4 * cost[2] + 260) / 0.97;
        $display("one 800 mm2 die in a $120 package, 99 %% assembly yield: %.2f dollars", mono);
        $display("four tested 200 mm2 chiplets in a $260 package, 97 %% assembly yield: %.2f dollars", chiplets);
        $display("Moore's law, doubling every two years from 2300 transistors in 1971:");
        for (year = 1971; year <= 2021; year = year + 10)
            $display("  %0d: %.0f", year, 2300 * $pow(2, (year - 1971) / 2.0));
        $finish(0);
    end
endmodule
