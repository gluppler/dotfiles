// Tilt from an IMU at 100 Hz: an accelerometer alone, a gyro alone, and the two fused by a
// complementary filter, on simulated readings with noise and a gyro bias.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module complementary;
    localparam real PI = 3.14159265358979323846;
    localparam real DT = 0.01, ALPHA = 0.98, BIAS = 1.5;  // s, the filter weight, the gyro's bias in degrees/s
    reg [63:0] seed;
    real gyro, fused, sq_accel, sq_fused, t, actual, rate, ay, az, accel, nz;
    integer n;

    task uniform(output real u);
        begin
            seed = (seed * 64'd1103515245 + 64'd12345) % 64'd2147483648;
            u = seed / 2147483648.0;
        end
    endtask

    // Roughly normal, with a standard deviation of 1: three uniform numbers added.
    task noise(output real value);
        real total, u;
        begin
            uniform(total);
            uniform(u); total = total + u;
            uniform(u); total = total + u;
            value = (total - 1.5) * 2;
        end
    endtask

    function automatic real ease(input real at, input real a, input real b);
        real u;
        begin
            u = (at - a) / (b - a);
            u = u > 0.0 ? u : 0.0;
            u = u < 1.0 ? u : 1.0;
            ease = u * u * (3 - 2 * u);
        end
    endfunction

    // The true tilt in degrees: up to 30, over to -20 and back to level.
    function automatic real tilt(input real at);
        tilt = 30 * ease(at, 1, 2.5) - 50 * ease(at, 5, 6.5) + 20 * ease(at, 8, 9.5);
    endfunction

    initial begin
        seed = 64'd11;
        gyro = 0.0; fused = 0.0; sq_accel = 0.0; sq_fused = 0.0;
        $display("   t  actual  accel   gyro  fused  (degrees)");
        for (n = 0; n <= 1000; n = n + 1) begin
            t = n * DT;
            actual = tilt(t);
            noise(nz);
            rate = (tilt(t + DT) - actual) / DT + BIAS + 0.5 * nz;  // degrees/s
            noise(nz);
            ay = $sin(actual * PI / 180) + 0.05 * nz;                // gravity, in g, with vibration
            noise(nz);
            az = $cos(actual * PI / 180) + 0.05 * nz;
            accel = $atan2(ay, az) * 180 / PI;
            gyro = gyro + rate * DT;
            fused = ALPHA * (fused + rate * DT) + (1 - ALPHA) * accel;
            sq_accel = sq_accel + (accel - actual) * (accel - actual);
            sq_fused = sq_fused + (fused - actual) * (fused - actual);
            if (n % 100 == 0) $display("%4.1f %7.2f %6.2f %6.2f %6.2f", t, actual, accel, gyro, fused);
        end
        $display("accelerometer alone: %.2f degrees RMS off; gyro alone: drifted %.2f degrees; fused: %.2f degrees RMS off",
                 $sqrt(sq_accel / 1001), gyro - tilt(10.0), $sqrt(sq_fused / 1001));
        $display("tau = alpha dt / (1 - alpha) = %.3f s", ALPHA * DT / (1 - ALPHA));
        $finish(0);
    end
endmodule
