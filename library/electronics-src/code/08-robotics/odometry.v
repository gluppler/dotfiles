// Differential drive: wheel speeds to speed, turn rate and turning radius; then odometry
// from encoder counts against the exact path, and the drift from a track width 2% wrong.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module odometry;
    localparam real PI = 3.14159265358979323846, TRACK = 0.15;  // m between the wheels
    real per_count;  // m per encoder count: a 65 mm wheel, 360 counts a turn
    real ox, oy, otheta, vl, vr, v, w, start, radius, turned, ex, ey, x, y, theta;
    integer k;

    // Ten counts a period on each wheel for 50 periods, then 8 left and 12 right for 100.
    task run(input real track);
        integer s, n, left, right, periods;
        real dl, dr, ds, dtheta;
        begin
            ox = 0.0; oy = 0.0; otheta = 0.0;
            for (s = 0; s < 2; s = s + 1) begin
                left = s == 0 ? 10 : 8;
                right = s == 0 ? 10 : 12;
                periods = s == 0 ? 50 : 100;
                for (n = 0; n < periods; n = n + 1) begin
                    dl = left * per_count; dr = right * per_count;
                    ds = (dr + dl) / 2; dtheta = (dr - dl) / track;
                    ox = ox + ds * $cos(otheta + dtheta / 2);  // along the average heading
                    oy = oy + ds * $sin(otheta + dtheta / 2);
                    otheta = otheta + dtheta;
                end
            end
        end
    endtask

    initial begin
        per_count = PI * 0.065 / 360;
        for (k = 0; k < 4; k = k + 1) begin
            vl = k == 0 ? 0.2 : k == 1 ? 0.1 : k == 2 ? 0.15 : -0.1;
            vr = k == 0 ? 0.2 : k == 1 ? 0.2 : k == 2 ? 0.25 : 0.1;
            v = (vr + vl) / 2; w = (vr - vl) / TRACK;
            $write("v_l %5.2f, v_r %5.2f m/s: v = %.3f m/s, omega = %.3f rad/s", vl, vr, v, w);
            if (vr == vl) $display(", straight on");
            else $display(", R = %.3f m", TRACK / 2 * (vr + vl) / (vr - vl));
        end
        run(TRACK);
        x = ox; y = oy; theta = otheta;
        $display("odometry:  x %.4f m, y %.4f m, heading %.3f degrees", x, y, theta * 180 / PI);
        // The exact path: 500 counts straight, then an arc of radius R through 400 counts' difference.
        start = 500 * per_count;
        radius = TRACK / 2 * (12 + 8) / (12 - 8);
        turned = 100 * (12 - 8) * per_count / TRACK;
        ex = start + radius * $sin(turned); ey = radius * (1 - $cos(turned));
        $display("exact arc: x %.4f m, y %.4f m, heading %.3f degrees", ex, ey, turned * 180 / PI);
        $display("odometry is off by %.4f mm", 1000 * $sqrt((x - ex) * (x - ex) + (y - ey) * (y - ey)));
        run(TRACK * 1.02);
        $display("with the track width taken 2%% too wide: heading %.3f degrees, off by %.1f mm", otheta * 180 / PI,
                 1000 * $sqrt((ox - ex) * (ox - ex) + (oy - ey) * (oy - ey)));
        $finish(0);
    end
endmodule
