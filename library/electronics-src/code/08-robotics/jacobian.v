// The Jacobian of a two-link arm: tip velocity from joint speeds, checked by moving the
// joints a little; joint torques from a force at the tip; the determinant near a singularity;
// and the same arm built from Denavit-Hartenberg transforms.
// Simulation only: real numbers do not synthesise. 4x4 matrices live in numbered slots.
`timescale 1ns / 1ps
module jacobian;
    localparam real PI = 3.14159265358979323846, L1 = 1.0, L2 = 0.8;  // link lengths, m
    real j00, j01, j10, j11;
    real m [0:3][0:15];  // entry (i, j) is at i * 4 + j
    real tmp [0:15];
    real px, py, t1, t2, w1, w2, vx, vy, h, ax, ay, bx, by, fx, fy, det, formula;
    integer k, degrees;

    // Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
    function automatic real tidy(input real v);
        tidy = (v < 0 ? -v : v) < 1e-9 ? 0.0 : v;
    endfunction

    // The tip, into px and py.
    task forward(input real a1, input real a2);
        begin
            px = L1 * $cos(a1) + L2 * $cos(a1 + a2);
            py = L1 * $sin(a1) + L2 * $sin(a1 + a2);
        end
    endtask

    task jacobian_at(input real a1, input real a2);
        real s1, c1, s12, c12;
        begin
            s1 = $sin(a1); c1 = $cos(a1); s12 = $sin(a1 + a2); c12 = $cos(a1 + a2);
            j00 = -L1 * s1 - L2 * s12; j01 = -L2 * s12;
            j10 = L1 * c1 + L2 * c12;  j11 = L2 * c12;
        end
    endtask

    // Into slot n: one link's Denavit-Hartenberg transform.
    task dh(input integer n, input real theta, input real d, input real a, input real alpha);
        real ct, st, ca, sa;
        begin
            ct = $cos(theta); st = $sin(theta); ca = $cos(alpha); sa = $sin(alpha);
            m[n][0] = ct;  m[n][1] = -st * ca; m[n][2] = st * sa;   m[n][3] = a * ct;
            m[n][4] = st;  m[n][5] = ct * ca;  m[n][6] = -ct * sa;  m[n][7] = a * st;
            m[n][8] = 0.0; m[n][9] = sa;       m[n][10] = ca;       m[n][11] = d;
            m[n][12] = 0.0; m[n][13] = 0.0;    m[n][14] = 0.0;      m[n][15] = 1.0;
        end
    endtask

    // Slot d = slot a times slot b.
    task multiply(input integer d, input integer a, input integer b);
        integer i, j, k;
        real total;
        begin
            for (i = 0; i < 4; i = i + 1)
                for (j = 0; j < 4; j = j + 1) begin
                    total = 0.0;
                    for (k = 0; k < 4; k = k + 1) total = total + m[a][i * 4 + k] * m[b][k * 4 + j];
                    tmp[i * 4 + j] = total;
                end
            for (i = 0; i < 16; i = i + 1) m[d][i] = tmp[i];
        end
    endtask

    initial begin
        t1 = 30 * PI / 180; t2 = 60 * PI / 180;
        jacobian_at(t1, t2);
        $display("theta1 30, theta2 60 degrees: J = [[%.4f, %.4f], [%.4f, %.4f]]", tidy(j00), tidy(j01), tidy(j10),
                 tidy(j11));
        w1 = 0.5; w2 = -0.2;  // joint speeds, rad/s
        vx = j00 * w1 + j01 * w2; vy = j10 * w1 + j11 * w2;
        h = 0.0001;  // seconds: move the joints this long either way and see where the tip goes
        forward(t1 - w1 * h, t2 - w2 * h); ax = px; ay = py;
        forward(t1 + w1 * h, t2 + w2 * h); bx = px; by = py;
        $display("joints at 0.5 and -0.2 rad/s: J w = (%.4f, %.4f) m/s; moving the joints: (%.4f, %.4f) m/s", vx, vy,
                 (bx - ax) / (2 * h), (by - ay) / (2 * h));
        fx = 0.0; fy = -10.0;  // a load pulling the tip down
        $display("10 N pulling the tip down: J^T F = (%.4f, %.4f) N m at the joints", tidy(j00 * fx + j10 * fy),
                 tidy(j01 * fx + j11 * fy));
        for (k = 0; k < 4; k = k + 1) begin
            degrees = k == 0 ? 60 : k == 1 ? 10 : k == 2 ? 1 : 0;
            jacobian_at(t1, degrees * PI / 180);
            det = j00 * j11 - j01 * j10;
            formula = L1 * L2 * $sin(degrees * PI / 180);
            if ((det < 0 ? -det : det) < 1e-9)
                $display("theta2 %2d: det J = %.6f, l1 l2 sin(theta2) = %.6f: a singularity, the arm straight out",
                         degrees, tidy(det), tidy(formula));
            else begin
                // Joint speeds for the tip to move at 0.1 m/s along x: w = J^-1 v.
                w1 = j11 * 0.1 / det; w2 = -j10 * 0.1 / det;
                $display("theta2 %2d: det J = %.6f, l1 l2 sin(theta2) = %.6f; 0.1 m/s along x takes %8.4f and %8.4f rad/s",
                         degrees, det, formula, tidy(w1), tidy(w2));
            end
        end
        dh(0, t1, 0.0, L1, 0.0);
        dh(1, t2, 0.0, L2, 0.0);
        multiply(2, 0, 1);
        forward(t1, t2);
        $display("A1 A2 times the origin: (%.4f, %.4f, %.4f); forward kinematics: (%.4f, %.4f)", m[2][3], m[2][7],
                 tidy(m[2][11]), px, py);
        $finish(0);
    end
endmodule
