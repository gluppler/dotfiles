// A stepper sequencer in hardware: one STEP pulse moves the coils on by a half step or a full
// step, either way. The testbench also works out servo pulses, stepper speeds and
// microstepping currents.
`timescale 1ns / 1ps

module stepper_sequencer(input clk, input rst, input step, input forwards, input half, output reg [3:0] coils);
    reg [2:0] phase;  // place in the half-step sequence
    always @(posedge clk)
        if (rst) phase <= 3'd0;
        else if (step) phase <= forwards ? phase + (half ? 3'd1 : 3'd2) : phase - (half ? 3'd1 : 3'd2);
    always @(*)
        case (phase)  // coils A B /A /B; the odd phases have two coils on
            3'd0: coils = 4'b1000;
            3'd1: coils = 4'b1100;
            3'd2: coils = 4'b0100;
            3'd3: coils = 4'b0110;
            3'd4: coils = 4'b0010;
            3'd5: coils = 4'b0011;
            3'd6: coils = 4'b0001;
            default: coils = 4'b1001;
        endcase
endmodule

module stepper_tb;
    localparam real PI = 3.14159265358979323846;
    reg clk = 0, rst = 1, step = 0, forwards = 1, half = 1;
    wire [3:0] coils;
    integer width, steps, k, f_step, m;
    real angle, ia, ib;

    stepper_sequencer driver(.clk(clk), .rst(rst), .step(step), .forwards(forwards), .half(half), .coils(coils));

    always #5 clk = ~clk;

    // One STEP pulse, high for exactly one clock edge.
    task pulse;
        begin
            @(negedge clk) step = 1;
            @(negedge clk) step = 0;
        end
    endtask

    // Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
    function automatic real tidy(input real v);
        tidy = (v < 0 ? -v : v) < 1e-9 ? 0.0 : v;
    endfunction

    initial begin
        $display("servo: a 1 MHz timer counting to 20000 gives the 20 ms period");
        for (width = 1000; width <= 2000; width = width + 250)  // microseconds
            $display("  compare %0d: a %.3f ms pulse, about %5.1f degrees", width, width / 1000.0,
                     (width - 1500) * 90 / 1000.0);
        steps = 200;
        $display("stepper: %0d steps a revolution, %.1f degrees a step", steps, 360.0 / steps);
        for (k = 0; k < 4; k = k + 1) begin
            f_step = k == 0 ? 200 : k == 3 ? 6400 : 1000;
            m = k < 2 ? 1 : 16;
            $display("  %4d steps/s, m = %2d microsteps: %6.2f rpm", f_step, m, 60.0 * f_step / (steps * m));
        end
        @(negedge clk) rst = 0;
        for (k = 0; k < 8; k = k + 1) begin
            if (k % 2) $display("half step %0d: A B /A /B = %b, two coils", k, coils);
            else $display("half step %0d: A B /A /B = %b, one coil", k, coils);
            pulse;
        end
        pulse;  // on to 1100
        forwards = 0; half = 0;
        $write("full steps backwards from 1100:");
        for (k = 0; k < 4; k = k + 1) begin
            pulse;  // back two half steps: full steps skip the one-coil states
            $write(" %b", coils);
        end
        $display("");
        for (k = 0; k <= 8; k = k + 1) begin  // eighth steps from one full step to the next: 0 to 90 electrical degrees
            angle = k * 90 / 8.0;
            ia = $cos(angle * PI / 180); ib = $sin(angle * PI / 180);  // at 1 A
            $display("  microstep %0d: theta_e %5.2f, I_A %.4f A, I_B %.4f A, |I| %.4f A", k, angle, tidy(ia), ib,
                     $sqrt(ia * ia + ib * ib));
        end
        $finish(0);
    end
endmodule
