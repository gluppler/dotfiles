// Inside a DDR byte lane each data bit is captured by the lane's strobe, so the bits must arrive together. A bit
// lasts one unit interval, UI = 1 / transfer rate; suppose the board may spend a tenth of it on differences
// between the lengths of a lane's traces. Signals travel at c / sqrt(er_eff): about 6.7 ps per mm buried in FR-4
// stripline (er 4.0) and 5.8 ps per mm on outer-layer microstrip (er_eff 3.0). The allowed difference in length is
// the budget divided by the delay per mm; one whole bit is UI / delay long on the board.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module skew;
    real c, strip, micro, ui, budget;
    integer i, rate;

    initial begin
        c = 0.299792458;
        strip = $sqrt(4.0) / c;
        micro = $sqrt(3.0) / c;
        $display("delay: stripline %.3f ps/mm, microstrip %.3f ps/mm; budget 10 %% of a UI", strip, micro);
        $display("part        UI ps  budget ps  stripline mm  microstrip mm  mils  one bit, mm");
        for (i = 0; i < 6; i = i + 1) begin
            case (i)
                0: begin $write("DDR3-1600  "); rate = 1600; end
                1: begin $write("DDR4-2400  "); rate = 2400; end
                2: begin $write("DDR4-3200  "); rate = 3200; end
                3: begin $write("DDR5-4800  "); rate = 4800; end
                4: begin $write("DDR5-6400  "); rate = 6400; end
                default: begin $write("LPDDR5-8533"); rate = 8533; end
            endcase
            ui = 1e6 / rate;
            budget = ui / 10;
            $display("%7.2f%11.3f%14.2f%15.2f%6.0f%13.1f", ui, budget, budget / strip, budget / micro,
                     budget / strip / 0.0254, ui / strip);
        end
        $finish(0);
    end
endmodule
