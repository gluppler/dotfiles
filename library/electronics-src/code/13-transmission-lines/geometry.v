// Characteristic impedance from the shape of the conductors.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module geometry;
    localparam real C0 = 299792458.0;      // speed of light in vacuum, m/s
    localparam real ETA0 = 376.730313668;  // impedance of free space, ohm
    localparam real PI = 3.14159265358979323846;
    real er, h, w, e_eff, z0, v;

    // Effective permittivity and Z0 of a thin microstrip (Hammerstad and Wheeler).
    task automatic microstrip(input real w, input real h, input real er, output real e_eff, output real z0);
        real u;
        begin
            u = w / h;
            e_eff = (er + 1) / 2 + (er - 1) / 2 / $sqrt(1 + 12 / u);
            if (u <= 1)
                z0 = 60 / $sqrt(e_eff) * $ln(8 / u + u / 4);
            else
                z0 = 120 * PI / ($sqrt(e_eff) * (u + 1.393 + 0.667 * $ln(u + 1.444)));
        end
    endtask

    // Strip width for a wanted Z0: the inverse of the formulas above.
    function automatic real microstrip_width(input real z0, input real h, input real er);
        real a, b, u;
        begin
            a = z0 / 60 * $sqrt((er + 1) / 2) + (er - 1) / (er + 1) * (0.23 + 0.11 / er);
            b = 377 * PI / (2 * z0 * $sqrt(er));
            u = 8 * $exp(a) / ($exp(2 * a) - 2);
            if (u > 2)
                u = 2 / PI * (b - 1 - $ln(2 * b - 1) + (er - 1) / (2 * er) * ($ln(b - 1) + 0.39 - 0.61 / er));
            microstrip_width = u * h;
        end
    endfunction

    // The IPC-2141 approximation, which includes the copper thickness t.
    function automatic real ipc_microstrip(input real w, input real h, input real t, input real er);
        ipc_microstrip = 87 / $sqrt(er + 1.41) * $ln(5.98 * h / (0.8 * w + t));
    endfunction

    // Width of a thin strip centred between planes b apart, for a wanted Z0.
    function automatic real stripline_width(input real z0, input real b, input real er);
        real x;
        begin
            x = 30 * PI / ($sqrt(er) * z0) - 0.441;
            if ($sqrt(er) * z0 < 120)
                stripline_width = x * b;
            else
                stripline_width = (0.85 - $sqrt(0.6 - x)) * b;
        end
    endfunction

    function automatic real coax(input real d_outer, input real d_inner, input real er);
        coax = ETA0 / (2 * PI * $sqrt(er)) * $ln(d_outer / d_inner);
    endfunction

    initial begin
        er = 4.3;
        h = 0.2e-3;
        w = microstrip_width(50, h, er);
        microstrip(w, h, er, e_eff, z0);
        v = C0 / $sqrt(e_eff);
        $display("microstrip on FR-4 (er %.1f, h %.2f mm): 50 ohm needs w = %.3f mm", er, h * 1e3, w * 1e3);
        $display("  check: er_eff %.3f, Z0 %.1f ohm; IPC-2141 with 35 um copper gives %.1f ohm",
                 e_eff, z0, ipc_microstrip(w, h, 35e-6, er));
        $display("  per metre: L %.1f nH, C %.1f pF, delay %.2f ns", z0 / v * 1e9, 1 / (z0 * v) * 1e12, 1 / v * 1e9);
        $display("stripline (er %.1f, planes 0.50 mm apart): 50 ohm needs w = %.3f mm",
                 er, stripline_width(50, 0.5e-3, er) * 1e3);
        $display("coax (er 2.25, d 0.90 mm, D 2.95 mm): Z0 %.1f ohm", coax(2.95, 0.90, 2.25));
        $finish(0);
    end
endmodule
