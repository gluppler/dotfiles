// How long is a rising edge, and how long can a trace be before it acts as a transmission line?
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module edge_length;
    localparam real C0 = 299792458.0;  // speed of light in vacuum, m/s
    real rises [0:2];
    real er_eff [0:1];
    real delay, length, lumped;
    integer i, k;

    // Delay per metre, spatial length of the rising edge, and the longest lumped trace.
    // ("edge" itself is a Verilog keyword.)
    task automatic rising_edge(input real rise, input real er, output real d, output real len, output real lump);
        begin
            d = $sqrt(er) / C0;
            len = rise / d;
            lump = len / 6.0;
        end
    endtask

    initial begin
        rises[0] = 1e-9; rises[1] = 0.5e-9; rises[2] = 0.1e-9;
        er_eff[0] = 3.0; er_eff[1] = 4.3;
        for (i = 0; i < 3; i = i + 1) begin
            $display("rise time %.0f ps: knee %.2f GHz, bandwidth %.2f GHz",
                     rises[i] * 1e12, 0.5 / rises[i] / 1e9, 0.35 / rises[i] / 1e9);
            for (k = 0; k < 2; k = k + 1) begin
                rising_edge(rises[i], er_eff[k], delay, length, lumped);
                $display("  %s layer: %.2f ps/mm, edge %.1f mm, lumped below %.1f mm",
                         k == 0 ? "outer" : "inner", delay * 1e9, length * 1e3, lumped * 1e3);
            end
        end
        $finish(0);
    end
endmodule
