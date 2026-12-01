// Controlled impedance: microstrip impedance by IPC-2141, the width for 50 ohms, the effective
// permittivity, how fast a signal travels, and how long a track can be before it must be
// treated as a transmission line.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module microstrip;
    localparam real ER = 4.3, T = 0.035;  // FR-4 and 1 oz copper, mm
    real h, w, w50, e, speed, inner, rise;
    integer k;

    function real impedance(input real wide, input real high);
        impedance = 87 / $sqrt(ER + 1.41) * $ln(5.98 * high / (0.8 * wide + T));
    endfunction

    function real width_for(input real ohms, input real high);
        width_for = (5.98 * high * $exp(-ohms * $sqrt(ER + 1.41) / 87) - T) / 0.8;
    endfunction

    function real effective(input real wide, input real high);
        effective = (ER + 1) / 2 + (ER - 1) / 2 / $sqrt(1 + 12 * high / wide);
    endfunction

    initial begin
        h = 0.2;  // mm of prepreg to the plane below
        for (k = 0; k < 4; k = k + 1) begin
            w = k == 0 ? 0.1 : k == 1 ? 0.2 : k == 2 ? 0.3 : 0.38;
            $display("w %.2f mm over h %.1f mm, w/h %.2f: Z0 = %6.2f ohm", w, h, w / h, impedance(w, h));
        end
        w50 = width_for(50, h);
        $display("50 ohm needs %.4f mm; back through the formula: %.4f ohm", w50, impedance(w50, h));
        $display("on a 1.6 mm two-layer board it needs %.3f mm", width_for(50, 1.6));
        e = effective(w50, h);
        speed = 299.792458 / $sqrt(e);  // mm per ns
        inner = 299.792458 / $sqrt(ER);
        $display("effective permittivity %.4f: %.1f mm/ns on the surface, %.1f mm/ns inside the board", e, speed, inner);
        $display("100 mm of the 50 ohm track delays a signal %.4f ns", 100 / speed);
        for (k = 0; k < 4; k = k + 1) begin
            rise = k == 0 ? 5.0 : k == 1 ? 1.0 : k == 2 ? 0.5 : 0.1;
            $display("rise time %3.1f ns: a transmission line beyond %6.1f mm, a sixth of the rise time", rise,
                     speed * rise / 6);
        end
        $finish(0);
    end
endmodule
