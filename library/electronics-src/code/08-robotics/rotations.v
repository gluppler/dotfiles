// Rotations in three dimensions: roll, pitch and yaw as matrices, the angles read back,
// gimbal lock, and quaternions: rotating a vector, chaining rotations, and slerp.
// Simulation only: real numbers do not synthesise. Matrices and quaternions live in numbered slots.
`timescale 1ns / 1ps
module rotations;
    localparam real PI = 3.14159265358979323846;
    real m [0:7][0:8];  // 3x3 matrices; entry (i, j) is at i * 3 + j
    real tmp [0:8];
    real q [0:7][0:3];  // quaternions: w, x, y, z
    real qt [0:3];
    real roll, pitch, yaw, gap, length, t;
    integer r, k, p;

    // Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
    function automatic real tidy(input real v);
        tidy = (v < 0 ? -v : v) < 1e-9 ? 0.0 : v;
    endfunction

    // Into slot d: the basic rotation about axis 0 (x), 1 (y) or 2 (z).
    task axis_matrix(input integer d, input integer axis, input real deg);
        real a, c, s;
        begin
            a = deg * PI / 180; c = $cos(a); s = $sin(a);
            if (axis == 0) begin
                m[d][0] = 1.0; m[d][1] = 0.0; m[d][2] = 0.0;
                m[d][3] = 0.0; m[d][4] = c;   m[d][5] = -s;
                m[d][6] = 0.0; m[d][7] = s;   m[d][8] = c;
            end else if (axis == 1) begin
                m[d][0] = c;   m[d][1] = 0.0; m[d][2] = s;
                m[d][3] = 0.0; m[d][4] = 1.0; m[d][5] = 0.0;
                m[d][6] = -s;  m[d][7] = 0.0; m[d][8] = c;
            end else begin
                m[d][0] = c;   m[d][1] = -s;  m[d][2] = 0.0;
                m[d][3] = s;   m[d][4] = c;   m[d][5] = 0.0;
                m[d][6] = 0.0; m[d][7] = 0.0; m[d][8] = 1.0;
            end
        end
    endtask

    // Slot d = slot a times slot b.
    task multiply(input integer d, input integer a, input integer b);
        integer i, j, k;
        real total;
        begin
            for (i = 0; i < 3; i = i + 1)
                for (j = 0; j < 3; j = j + 1) begin
                    total = 0.0;
                    for (k = 0; k < 3; k = k + 1) total = total + m[a][i * 3 + k] * m[b][k * 3 + j];
                    tmp[i * 3 + j] = total;
                end
            for (i = 0; i < 9; i = i + 1) m[d][i] = tmp[i];
        end
    endtask

    // Into slot d: R = Rz(yaw) Ry(pitch) Rx(roll), in degrees. Uses slots 5 to 7.
    task attitude(input integer d, input real roll_deg, input real pitch_deg, input real yaw_deg);
        begin
            axis_matrix(5, 1, pitch_deg);
            axis_matrix(6, 0, roll_deg);
            multiply(7, 5, 6);
            axis_matrix(5, 2, yaw_deg);
            multiply(d, 5, 7);
        end
    endtask

    // Into gap: the largest difference between two matrices' entries.
    task difference(input integer a, input integer b);
        integer i;
        real e;
        begin
            gap = 0.0;
            for (i = 0; i < 9; i = i + 1) begin
                e = m[a][i] - m[b][i];
                if (e < 0) e = -e;
                if (e > gap) gap = e;
            end
        end
    endtask

    // Into slot d: q = (cos(theta/2), u sin(theta/2)) for a unit axis u.
    task quaternion(input integer d, input real ux, input real uy, input real uz, input real deg);
        real half, s;
        begin
            half = deg * PI / 180 / 2; s = $sin(half);
            q[d][0] = $cos(half); q[d][1] = ux * s; q[d][2] = uy * s; q[d][3] = uz * s;
        end
    endtask

    // Slot d = slot a times slot b: (w1 w2 - v1 . v2, w1 v2 + w2 v1 + v1 x v2).
    task qmul(input integer d, input integer a, input integer b);
        integer i;
        begin
            qt[0] = q[a][0] * q[b][0] - q[a][1] * q[b][1] - q[a][2] * q[b][2] - q[a][3] * q[b][3];
            qt[1] = q[a][0] * q[b][1] + q[a][1] * q[b][0] + q[a][2] * q[b][3] - q[a][3] * q[b][2];
            qt[2] = q[a][0] * q[b][2] - q[a][1] * q[b][3] + q[a][2] * q[b][0] + q[a][3] * q[b][1];
            qt[3] = q[a][0] * q[b][3] + q[a][1] * q[b][2] - q[a][2] * q[b][1] + q[a][3] * q[b][0];
            for (i = 0; i < 4; i = i + 1) q[d][i] = qt[i];
        end
    endtask

    // Into slot d: v' = q v q*, with v written as the quaternion (0, v). Uses slots 6 and 7.
    task rotate(input integer d, input integer s, input real vx, input real vy, input real vz);
        begin
            q[6][0] = 0.0; q[6][1] = vx; q[6][2] = vy; q[6][3] = vz;
            q[7][0] = q[s][0]; q[7][1] = -q[s][1]; q[7][2] = -q[s][2]; q[7][3] = -q[s][3];
            qmul(d, s, 6);
            qmul(d, d, 7);
        end
    endtask

    // Into slot d: along the sphere of unit quaternions, from slot a at t = 0 to slot b at t = 1.
    task slerp(input integer d, input integer a, input integer b, input real t);
        real angle, wa, wb;
        integer i;
        begin
            angle = $acos(q[a][0] * q[b][0] + q[a][1] * q[b][1] + q[a][2] * q[b][2] + q[a][3] * q[b][3]);
            wa = $sin((1 - t) * angle) / $sin(angle);
            wb = $sin(t * angle) / $sin(angle);
            for (i = 0; i < 4; i = i + 1) q[d][i] = wa * q[a][i] + wb * q[b][i];
        end
    endtask

    initial begin
        attitude(0, 10, 20, 30);
        $display("R = Rz(30) Ry(20) Rx(10):");
        for (r = 0; r < 3; r = r + 1)
            $display("  [%8.4f %8.4f %8.4f]", tidy(m[0][r * 3]), tidy(m[0][r * 3 + 1]), tidy(m[0][r * 3 + 2]));
        roll = $atan2(m[0][7], m[0][8]) * 180 / PI;
        pitch = $atan2(-m[0][6], $sqrt(m[0][0] * m[0][0] + m[0][3] * m[0][3])) * 180 / PI;
        yaw = $atan2(m[0][3], m[0][0]) * 180 / PI;
        $display("angles read back from R: roll %.4f, pitch %.4f, yaw %.4f", roll, pitch, yaw);
        for (k = 0; k < 3; k = k + 1) begin
            p = k == 0 ? 80 : k == 1 ? 89 : 90;
            attitude(1, 30, p, 10);
            attitude(2, 50, p, 30);
            difference(1, 2);
            $display("pitch %0d: roll 30, yaw 10 and roll 50, yaw 30 differ by up to %.4f", p, gap);
        end
        $display("at pitch 90 only roll - yaw matters: a degree of freedom is lost, which is gimbal lock");
        quaternion(0, 0.0, 0.0, 1.0, 90);  // qz
        rotate(1, 0, 1.0, 0.0, 0.0);
        $display("q for 90 degrees about z: (%.4f, %.4f, %.4f, %.4f); q v q* turns (1, 0, 0) to (%.4f, %.4f, %.4f)",
                 q[0][0], q[0][1], q[0][2], q[0][3], tidy(q[1][1]), tidy(q[1][2]), tidy(q[1][3]));
        quaternion(2, 1.0, 0.0, 0.0, 90);  // qx
        qmul(3, 2, 0);  // first about z, then about x: the later rotation goes on the left
        rotate(4, 3, 1.0, 0.0, 0.0);
        axis_matrix(1, 0, 90);
        axis_matrix(2, 2, 90);
        multiply(3, 1, 2);
        $display("90 about z, then 90 about x: qx qz gives (%.4f, %.4f, %.4f), Rx Rz gives (%.4f, %.4f, %.4f)",
                 tidy(q[4][1]), tidy(q[4][2]), tidy(q[4][3]), tidy(m[3][0]), tidy(m[3][3]), tidy(m[3][6]));
        length = $sqrt(q[3][0] * q[3][0] + q[3][1] * q[3][1] + q[3][2] * q[3][2] + q[3][3] * q[3][3]);
        $display("qx qz = (%.4f, %.4f, %.4f, %.4f), length %.6f", q[3][0], q[3][1], q[3][2], q[3][3], length);
        q[5][0] = 1.0; q[5][1] = 0.0; q[5][2] = 0.0; q[5][3] = 0.0;
        for (k = 0; k <= 4; k = k + 1) begin
            t = k * 0.25;
            slerp(4, 5, 0, t);
            $display("slerp to qz, t = %.2f: (%.4f, %.4f, %.4f, %.4f), %7.4f degrees about z", t, q[4][0],
                     tidy(q[4][1]), tidy(q[4][2]), q[4][3], 2 * $acos(q[4][0]) * 180 / PI);
        end
        $finish(0);
    end
endmodule
