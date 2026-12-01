// The fastest clock between two flip-flops, and the hold-time check.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module timing;
    real t_cq, t_su, t_pd, period;
    integer k;

    // One hold check: t_cq + t_pd,min against t_h.
    task hold_check(input real cq, input real pd_min, input real hold);
        if (cq + pd_min >= hold)
            $display("t_cq + t_pd,min = %.1f ns against t_h %.1f ns, hold met", cq + pd_min, hold);
        else
            $display("t_cq + t_pd,min = %.1f ns against t_h %.1f ns, hold violated", cq + pd_min, hold);
    endtask

    initial begin
        t_cq = 5.0; t_su = 2.0;  // ns: clock to output, and setup time
        for (k = 0; k < 4; k = k + 1) begin
            t_pd = k == 0 ? 3.0 : k == 1 ? 8.0 : k == 2 ? 20.0 : 43.0;
            period = t_cq + t_pd + t_su;
            $display("logic delay %4.1f ns: period at least %4.1f ns, f_max %6.1f MHz", t_pd, period, 1e3 / period);
        end
        $write("slow flip-flops: ");
        hold_check(5.0, 0.0, 1.0);
        $write("fast flip-flops, a wire between: ");
        hold_check(0.3, 0.0, 0.5);
        $write("the same with a buffer added: ");
        hold_check(0.3, 0.4, 0.5);
        $finish(0);
    end
endmodule
