// Skin depth and the two losses of a 50 ohm microstrip on FR-4.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module loss;
    localparam real PI = 3.14159265358979323846;
    localparam real C0 = 299792458.0;
    localparam real MU0 = 4e-7 * PI;   // permeability of free space, H/m
    localparam real SIGMA = 5.8e7;     // conductivity of copper, S/m
    real freqs [0:3];
    real ac, ad;
    integer i;

    function automatic real skin_depth(input real f);
        skin_depth = 1 / $sqrt(PI * f * MU0 * SIGMA);
    endfunction

    // Conductor and dielectric attenuation in dB per metre.
    task automatic microstrip_loss(input real f, input real w, input real z0, input real er, input real e_eff,
                                   input real tan_d, output real ac, output real ad);
        real db, rs, k0;
        begin
            db = 20 / $ln(10);                    // decibels per neper
            rs = $sqrt(PI * f * MU0 / SIGMA);     // surface resistance, ohm per square
            k0 = 2 * PI * f / C0;
            ac = db * (rs / (z0 * w));
            ad = db * (k0 * er * (e_eff - 1) * tan_d / (2 * $sqrt(e_eff) * (er - 1)));
        end
    endtask

    initial begin
        freqs[0] = 0.1e9; freqs[1] = 1e9; freqs[2] = 5e9; freqs[3] = 10e9;
        $display("50 ohm microstrip, w 0.389 mm on FR-4 (er 4.3, tan d 0.02):");
        for (i = 0; i < 4; i = i + 1) begin
            microstrip_loss(freqs[i], 0.389e-3, 50.2, 4.3, 3.266, 0.02, ac, ad);
            $display("  %.1f GHz: skin depth %.2f um, conductor %.2f dB/m, dielectric %.2f dB/m, 250 mm loses %.2f dB",
                     freqs[i] / 1e9, skin_depth(freqs[i]) * 1e6, ac, ad, (ac + ad) * 0.25);
        end
        $finish(0);
    end
endmodule
