// Series and parallel resistors, and voltage and current dividers, with and without a load.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module combine;
    real loads [0:3];
    real bottom, i, r1, r2;
    integer k;

    function automatic real series3(input real a, input real b, input real c);
        series3 = 0.0 + a + b + c;
    endfunction

    // In parallel the conductances add.
    function automatic real parallel3(input real a, input real b, input real c);
        parallel3 = 1 / (0.0 + 1 / a + 1 / b + 1 / c);
    endfunction

    function automatic real parallel2(input real a, input real b);
        parallel2 = 1 / (0.0 + 1 / a + 1 / b);
    endfunction

    // V_out = V_in R2 / (R1 + R2), with nothing drawing current from the output.
    function automatic real divider(input real vin, input real r1, input real r2);
        divider = vin * r2 / (r1 + r2);
    endfunction

    initial begin
        $display("1k, 2.2k and 4.7k: %.0f ohm in series, %.1f ohm in parallel", series3(1000.0, 2200.0, 4700.0),
                 parallel3(1000.0, 2200.0, 4700.0));
        $display("10k in parallel with 1k: %.1f ohm; two 10k: %.1f ohm", parallel2(10e3, 1e3),
                 parallel2(10e3, 10e3));
        $display("5 V on 10k over 4.7k: %.3f V", divider(5.0, 10e3, 4.7e3));
        loads[0] = 0.0; loads[1] = 1e6; loads[2] = 220e3; loads[3] = 100e3;
        for (k = 0; k < 4; k = k + 1) begin
            // A load sits in parallel with the lower resistor.
            if (loads[k] == 0) begin
                $display("4.2 V on 100k over 100k with no load: %.3f V", divider(4.2, 100e3, 100e3));
            end else begin
                bottom = parallel2(100e3, loads[k]);
                $display("4.2 V on 100k over 100k with a %.0fk load: %.3f V", loads[k] / 1e3,
                         divider(4.2, 100e3, bottom));
            end
        end
        i = 3e-3; r1 = 1e3; r2 = 2e3;
        $display("%.0f mA into 1k and 2k in parallel: %.3f mA through 1k, %.3f mA through 2k", i * 1e3,
                 i * r2 / (r1 + r2) * 1e3, i * r1 / (r1 + r2) * 1e3);
        $finish(0);
    end
endmodule
