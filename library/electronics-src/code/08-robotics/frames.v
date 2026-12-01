// Points between frames in two dimensions: rotation, homogeneous transforms, chains of them,
// the inverse as a transpose, and why the order of transforms matters.
// Simulation only: real numbers do not synthesise. Matrices live in numbered slots.
`timescale 1ns / 1ps
module frames;
    localparam real PI = 3.14159265358979323846;
    real m [0:7][0:8];  // eight 3x3 matrices; entry (i, j) is at i * 3 + j
    real tmp [0:8];
    real x, y, ox, oy, x1, y1, x2, y2;
    integer degrees;

    // Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
    function automatic real tidy(input real v);
        tidy = (v < 0 ? -v : v) < 1e-9 ? 0.0 : v;
    endfunction

    // Into slot d: the homogeneous transform of a frame turned by `deg` and moved by (tx, ty).
    task transform(input integer d, input real deg, input real tx, input real ty);
        real a, c, s;
        begin
            a = deg * PI / 180; c = $cos(a); s = $sin(a);
            m[d][0] = c;   m[d][1] = -s;  m[d][2] = tx;
            m[d][3] = s;   m[d][4] = c;   m[d][5] = ty;
            m[d][6] = 0.0; m[d][7] = 0.0; m[d][8] = 1.0;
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

    // [x0, y0, 1] = T [x1, y1, 1], into ox and oy.
    task apply(input integer t, input real px, input real py);
        begin
            ox = m[t][0] * px + m[t][1] * py + m[t][2];
            oy = m[t][3] * px + m[t][4] * py + m[t][5];
        end
    endtask

    // Into slot d: R^-1 = R^T, and the move undone in the turned frame: -R^T t.
    task inverse(input integer d, input integer t);
        real tx, ty;
        integer i;
        begin
            tx = m[t][2]; ty = m[t][5];
            tmp[0] = m[t][0]; tmp[1] = m[t][3]; tmp[2] = -(m[t][0] * tx + m[t][3] * ty);
            tmp[3] = m[t][1]; tmp[4] = m[t][4]; tmp[5] = -(m[t][1] * tx + m[t][4] * ty);
            tmp[6] = 0.0;     tmp[7] = 0.0;     tmp[8] = 1.0;
            for (i = 0; i < 9; i = i + 1) m[d][i] = tmp[i];
        end
    endtask

    task show(input integer t);
        integer r;
        for (r = 0; r < 3; r = r + 1)
            $display("  [%8.4f %8.4f %8.4f]", tidy(m[t][r * 3]), tidy(m[t][r * 3 + 1]), tidy(m[t][r * 3 + 2]));
    endtask

    initial begin
        for (degrees = 0; degrees <= 90; degrees = degrees + 30) begin
            transform(0, degrees, 6, 2);
            apply(0, 3, 1);
            $display("body frame at (6, 2) turned %2d degrees: body point (3, 1) is world (%.4f, %.4f)", degrees,
                     tidy(ox), tidy(oy));
        end
        transform(1, 90, 4, 0);   // frame 1 in the world: turned 90 degrees, at (4, 0)
        transform(2, -45, 2, 0);  // frame 2 in frame 1: turned -45 degrees, 2 along frame 1's x axis
        multiply(3, 1, 2);
        $display("0T2 = 0T1 1T2:");
        show(3);
        apply(3, 1, 0);
        x = ox; y = oy;
        $display("frame 2's point (1, 0) in the world: (%.4f, %.4f)", tidy(x), tidy(y));
        inverse(4, 3);
        apply(4, x, y);
        $display("and back through the inverse: (%.4f, %.4f)", tidy(ox), tidy(oy));
        multiply(5, 3, 4);
        $display("T T^-1:");
        show(5);
        transform(6, 90, 0, 0);  // turn
        transform(7, 0, 2, 0);   // move
        multiply(5, 7, 6); apply(5, 1, 0); x1 = ox; y1 = oy;
        multiply(5, 6, 7); apply(5, 1, 0); x2 = ox; y2 = oy;
        $display("(1, 0) turned 90 degrees, then moved 2 along x: (%.4f, %.4f)", tidy(x1), tidy(y1));
        $display("(1, 0) moved 2 along x, then turned 90 degrees: (%.4f, %.4f)", tidy(x2), tidy(y2));
        $finish(0);
    end
endmodule
