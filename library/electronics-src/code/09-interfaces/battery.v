// Battery life with sleep: the average current for each fraction of time awake, the life of a
// CR2032 coin cell, and the point below which the sleep current decides everything.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module battery;
    real capacity, active, sleep, awake, average, hours;
    integer k;

    initial begin
        capacity = 225.0; active = 20.0; sleep = 0.005;  // mAh, and mA awake and asleep
        $display(" awake        average      life");
        for (k = 0; k < 5; k = k + 1) begin
            awake = k == 0 ? 0.1 : k == 1 ? 0.01 : k == 2 ? 0.001 : k == 3 ? 0.0001 : 0.0;
            average = awake * active + (1 - awake) * sleep;
            hours = capacity / average;
            $display("%6.2f%%  %9.4f uA  %7.0f h, %6.0f days, %5.1f%% of it asleep", awake * 100, average * 1000, hours,
                     hours / 24, (1 - awake) * sleep / average * 100);
        end
        $display("asleep and awake draw the same charge at D = I_sleep / I_active = %.3f%%: below that, cut the sleep current",
                 sleep / active * 100);
        $finish(0);
    end
endmodule
