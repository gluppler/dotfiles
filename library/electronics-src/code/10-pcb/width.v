// Track width for a current by IPC-2221, I = k dT^0.44 A^0.725: the equation turned round for
// the cross-section, divided by the copper thickness; then the current each common width carries.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module width;
    real i, mm;
    integer k;

    // mm of track for `current` amps at a rise of `rise` degrees.
    function real across(input real current, input real rise, input real kk, input real ounces);
        real area;
        begin
            area = $pow(current / (kk * $pow(rise, 0.44)), 1 / 0.725);  // square mils
            across = area / (1.378 * ounces) * 0.0254;                  // 1 oz copper is 1.378 mil thick
        end
    endfunction

    function real carries(input real wide, input real rise, input real kk, input real ounces);
        real area;
        begin
            area = wide / 0.0254 * 1.378 * ounces;
            carries = kk * $pow(rise, 0.44) * $pow(area, 0.725);
        end
    endfunction

    initial begin
        $display("current  outer 10 C  outer 20 C  inner 10 C  outer 10 C, 2 oz");
        for (k = 0; k < 6; k = k + 1) begin
            i = k == 0 ? 0.25 : k == 1 ? 0.5 : k == 2 ? 1.0 : k == 3 ? 2.0 : k == 4 ? 3.0 : 5.0;
            $display("%5.2f A  %7.2f mm  %7.2f mm  %7.2f mm  %9.2f mm", i, across(i, 10, 0.048, 1),
                     across(i, 20, 0.048, 1), across(i, 10, 0.024, 1), across(i, 10, 0.048, 2));
        end
        for (k = 0; k < 5; k = k + 1) begin
            mm = k == 0 ? 0.15 : k == 1 ? 0.25 : k == 2 ? 0.5 : k == 3 ? 1.0 : 2.0;
            $display("a %.2f mm outer track carries %.2f A for 10 C, %.2f A for 20 C", mm, carries(mm, 10, 0.048, 1),
                     carries(mm, 20, 0.048, 1));
        end
        $display("doubling the width multiplies the current by 2^0.725 = %.3f, not 2: a wide track cools less well for its size",
                 $pow(2.0, 0.725));
        $finish(0);
    end
endmodule
