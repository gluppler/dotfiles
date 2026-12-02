// Two hazards at a chip's pins. Static: the human body model discharges 100 pF through 1.5 kohm into a pin,
// a peak of V / (R + r) decaying with tau = (R + r) C; the on-chip clamp, of resistance r, carries it and
// absorbs about I^2 r tau / 2. Ground bounce: an output charging C through V in a rise time tr draws a current
// whose slope is at least 4 C V / tr^2, and N outputs switching together through a ground path of
// inductance L lift the chip's ground by L N di/dt.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module io;
    real c, r, clamp, volts, ip, tau, cl, v, pins, lpin, tr, didt;
    integer i, j, n;

    initial begin
        c = 100e-12; r = 1500.0;
        for (i = 0; i < 2; i = i + 1)
            for (j = 0; j < 3; j = j + 1) begin
                clamp = i == 0 ? 1.0 : 4.0;
                volts = j == 0 ? 2000.0 : j == 1 ? 4000.0 : 8000.0;
                ip = volts / (r + clamp);
                tau = (r + clamp) * c;
                $display("HBM %.0f kV, clamp %.0f ohm: peak %.2f A, tau %.0f ns, pin %.1f V past the rail, %.2f uJ in the clamp",
                         volts / 1000, clamp, ip, tau * 1e9, ip * clamp, ip * ip * clamp * tau / 2 * 1e6);
            end
        cl = 15e-12; v = 3.3;
        $display("ground bounce, outputs into 15 pF at 3.3 V; logic LOW is guaranteed only below 0.8 V");
        for (i = 0; i < 4; i = i + 1) begin
            case (i)
                0: begin $write("  QFP, 4 ground pins of 5 nH     "); pins = 4; lpin = 5e-9; tr = 2e-9; end
                1: begin $write("  QFN, 6 ground pins of 1.5 nH   "); pins = 6; lpin = 1.5e-9; tr = 2e-9; end
                2: begin $write("  BGA, 16 ground balls of 0.8 nH "); pins = 16; lpin = 0.8e-9; tr = 2e-9; end
                default: begin $write("  QFP with edges slowed to 4 ns  "); pins = 4; lpin = 5e-9; tr = 4e-9; end
            endcase
            didt = 4 * cl * v / (tr * tr);
            for (j = 0; j < 3; j = j + 1) begin
                n = j == 0 ? 8 : j == 1 ? 16 : 32;
                $write("%4d out %5.2f V", n, lpin / pins * n * didt);
            end
            $display("");
        end
        $finish(0);
    end
endmodule
