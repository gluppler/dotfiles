// A relay coil is an inductance L in series with a resistance R. At its rated voltage it draws V / R; once the
// armature has pulled in it holds at well under that, and since a coil's power goes as the square of its voltage,
// driving it with PWM after pull-in saves most of the power. When the driver turns off, the coil's current must
// keep flowing somewhere. Through a plain diode it decays slowly, with time constant L / R, so the contacts open
// late and slowly; a Zener in series with the diode lets the switch's voltage rise to V + Vz + Vd and stops the
// current in t = (L / R) ln(1 + I R / (Vz + Vd)). The Verilog module is the driver: full on for the pull-in time,
// then PWM; its testbench counts in clocks rather than milliseconds.
// The module relaydrv is hardware and synthesises: full drive for PULL clocks after on rises, then HIGH clocks
// of every PERIOD. The testbench uses real numbers for the tables and does not.
`timescale 1ns / 1ps
module relaydrv #(parameter PULL = 6, parameter PERIOD = 5, parameter HIGH = 2)
                 (input clk, input on, output reg drive);
    reg [15:0] t;
    reg [7:0] phase;

    always @(posedge clk)
        if (!on) begin
            t <= 0;
            phase <= 0;
            drive <= 0;
        end else if (t < PULL) begin
            t <= t + 1;
            drive <= 1;
        end else begin
            drive <= phase < HIGH;
            phase <= phase == PERIOD - 1 ? 0 : phase + 1;
        end
endmodule

module relay_tb;
    reg clk = 0, on = 0;
    wire drive;
    reg [25:0] ons, drives;
    real v, r, inductance, i, tau, clamp;
    integer k, cycle;

    relaydrv #(.PULL(6), .PERIOD(5), .HIGH(2)) dut (.clk(clk), .on(on), .drive(drive));

    initial begin
        $display("  coil      ohm     mA    mW   held by PWM at 40 %%, mW");
        for (k = 0; k < 3; k = k + 1) begin
            v = k == 0 ? 5.0 : k == 1 ? 12.0 : 24.0;
            r = k == 0 ? 70.0 : k == 1 ? 400.0 : 1600.0;
            $display("  %4.0f V%8.0f%7.1f%6.0f%12.1f", v, r, v / r * 1000, v * v / r * 1000, 0.16 * v * v / r * 1000);
        end
        inductance = 0.5;
        r = 400.0;
        v = 12.0;
        i = v / r;
        tau = inductance / r;
        $display("the 12 V coil, %.1f H: %.0f mA, L / R = %.3f ms", inductance, i * 1000, tau * 1000);
        $display("  clamp                 switch sees V   current gone after ms");
        for (k = 0; k < 4; k = k + 1) begin
            case (k)
                0: begin $write("  diode                 "); clamp = 0.7; end
                1: begin $write("  diode and 12 V Zener  "); clamp = 12.7; end
                2: begin $write("  diode and 24 V Zener  "); clamp = 24.7; end
                default: begin $write("  diode and 33 V Zener  "); clamp = 33.7; end
            endcase
            $display("%13.1f%24.3f", v + clamp, tau * $ln(1 + i * r / clamp) * 1000);
        end
        $display("with no clamp, stopping %.0f mA in 100 ns would take L dI/dt = %.0f V; something breaks down first",
                 i * 1000, inductance * i / 100e-9);
        for (cycle = 0; cycle < 26; cycle = cycle + 1) begin
            on = cycle >= 2 && cycle < 22;
            #1 clk = 1;
            #1 clk = 0;
            ons[cycle] = on;
            drives[cycle] = drive;
        end
        $display("driver: pull-in for 6 clocks, then 2 of every 5");
        $write("  on     ");
        for (cycle = 0; cycle < 26; cycle = cycle + 1)
            $write("%0d", ons[cycle]);
        $write("\n  drive  ");
        for (cycle = 0; cycle < 26; cycle = cycle + 1)
            $write("%0d", drives[cycle]);
        $display("");
        $finish(0);
    end
endmodule
