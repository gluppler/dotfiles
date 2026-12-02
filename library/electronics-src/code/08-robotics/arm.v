// A two-link arm: forward kinematics, inverse kinematics with both elbow solutions,
// and each solution run forwards again to check it reaches the target.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module arm;
    localparam real PI = 3.14159265358979323846, L1 = 1.0, L2 = 0.8;  // link lengths, m
    real fx, fy, t1, t2, elbow;
    real tx [0:3], ty [0:3];
    integer k, e, ok, stop;

    // The tip, into fx and fy.
    task forward(input real a1, input real a2);
        begin
            fx = L1 * $cos(a1) + L2 * $cos(a1 + a2);
            fy = L1 * $sin(a1) + L2 * $sin(a1 + a2);
        end
    endtask

    // Joint angles in radians into t1 and t2 that put the tip at (x, y); ok = 0 if out of reach.
    // bend +1 puts the elbow below the line from base to tip, -1 above it. ("solve" is a SystemVerilog keyword.)
    task reach(input real x, input real y, input real bend);
        real c;
        begin
            c = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2);
            ok = (c < 0 ? -c : c) <= 1;
            if (ok) begin
                t2 = $atan2(bend * $sqrt(1 - c * c), c);
                t1 = $atan2(y, x) - $atan2(L2 * $sin(t2), L1 + L2 * $cos(t2));
            end
        end
    endtask

    initial begin
        forward(35 * PI / 180, 70 * PI / 180);
        $display("forward: theta1 35, theta2 70 degrees put the tip at (%.4f, %.4f)", fx, fy);
        tx[0] = fx;  ty[0] = fy;
        tx[1] = 1.2; ty[1] = 0.6;
        tx[2] = 0.3; ty[2] = -0.4;
        tx[3] = 2.0; ty[3] = 0.5;
        for (k = 0; k < 4; k = k + 1) begin
            stop = 0;
            for (e = 0; e < 2 && !stop; e = e + 1) begin
                elbow = e == 0 ? 1.0 : -1.0;
                reach(tx[k], ty[k], elbow);
                if (!ok) begin
                    $display("(%.4f, %.4f): out of reach, %.4f m away against l1 + l2 = %.1f m", tx[k], ty[k],
                             $sqrt(tx[k] * tx[k] + ty[k] * ty[k]), L1 + L2);
                    stop = 1;
                end else begin
                    forward(t1, t2);
                    if (elbow > 0)
                        $display("(%.4f, %.4f) elbow down: theta1 %9.4f, theta2 %9.4f degrees; forwards again: (%.4f, %.4f)",
                                 tx[k], ty[k], t1 * 180 / PI, t2 * 180 / PI, fx, fy);
                    else
                        $display("(%.4f, %.4f) elbow up  : theta1 %9.4f, theta2 %9.4f degrees; forwards again: (%.4f, %.4f)",
                                 tx[k], ty[k], t1 * 180 / PI, t2 * 180 / PI, fx, fy);
                end
            end
        end
        $finish(0);
    end
endmodule
