// A step launched into a line, bouncing between source and load. Here the simulator does the
// bouncing: the line is a forward and a backward wave, each delayed by the time of flight,
// exactly as a lattice diagram draws them. Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps

// One lossless line between a driver of resistance RS and a load RL, sampled at the far end.
module line #(parameter real VS = 3.3, parameter real RS = 10.0, parameter real Z0 = 50.0,
              parameter real RL = 1e9, parameter real TD = 1.0);
    real gs, gl, launch;
    real fwd_src, fwd_load, back_load, back_src;   // the two waves, at each end of the line
    real v_load [0:4];
    integer k;

    always @(fwd_src)   fwd_load <= #(TD) fwd_src;          // the forward wave takes TD to cross
    always @(back_load) back_src <= #(TD) back_load;        // and so does the reflection
    always @(fwd_load)  back_load = gl * fwd_load;          // reflection at the load
    always @(back_src)  fwd_src = launch + gs * back_src;   // reflected again at the source

    initial begin
        gs = (RS - Z0) / (RS + Z0);
        gl = (RL - Z0) / (RL + Z0);
        launch = VS * Z0 / (RS + Z0);     // the source sees Z0 until the first reflection returns
        #0 fwd_src = launch;              // the step, once every process above is waiting
        #(TD / 2);
        for (k = 0; k < 5; k = k + 1) begin
            #(TD);                        // just after each arrival at 1, 3, 5, ... TD
            v_load[k] = fwd_load + back_load;
            #(TD);
        end
    end
endmodule

module bounce;
    line #(.RS(10.0), .RL(1e9))  open_end ();
    line #(.RS(50.0), .RL(1e9))  series ();
    line #(.RS(10.0), .RL(50.0)) end_terminated ();
    integer k;

    initial begin
        #12;
        $display("3.3 V step into a 50 ohm line, 1 ns long; far-end voltage at 1, 3, 5, 7 and 9 ns:");
        $write("  unterminated (10 ohm driver, open end):");
        for (k = 0; k < 5; k = k + 1) $write(" %.3f", open_end.v_load[k]);
        $display(" V");
        $write("  series-terminated (10 ohm driver + 40 ohm):");
        for (k = 0; k < 5; k = k + 1) $write(" %.3f", series.v_load[k]);
        $display(" V");
        $write("  end-terminated (10 ohm driver, 50 ohm at the end):");
        for (k = 0; k < 5; k = k + 1) $write(" %.3f", end_terminated.v_load[k]);
        $display(" V");
        $finish(0);
    end
endmodule
