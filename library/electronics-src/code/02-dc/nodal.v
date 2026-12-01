// Node analysis: stamp every part into G v = i, then solve by Gaussian elimination.
// Simulation only: real numbers do not synthesise. The circuit lives in the module's arrays.
`timescale 1ns / 1ps
module nodal;
    localparam integer MAX = 4;
    real m [0:MAX-1][0:MAX];  // G, with the source currents i as the last column used
    real v [0:MAX];           // node voltages; v[0] is ground
    integer ra [0:7];         // the resistors, for printing their currents afterwards
    integer rb [0:7];
    real rohm [0:7];
    integer nodes, parts, c, r, j, top, k;
    real cond, f, s, t;

    function automatic real mag(input real x);
        mag = x < 0 ? -x : x;
    endfunction

    // Start an empty circuit of n nodes besides ground.
    task start(input integer n);
        begin
            nodes = n; parts = 0;
            for (r = 0; r < MAX; r = r + 1)
                for (c = 0; c <= MAX; c = c + 1) m[r][c] = 0.0;
        end
    endtask

    // Stamp: the conductance adds to both diagonal entries and subtracts from the two joining them.
    task resistor(input integer a, input integer b, input real ohms);
        begin
            ra[parts] = a; rb[parts] = b; rohm[parts] = ohms; parts = parts + 1;
            cond = 1 / ohms;
            if (a != 0) m[a-1][a-1] = m[a-1][a-1] + cond;
            if (b != 0) m[b-1][b-1] = m[b-1][b-1] + cond;
            if (a != 0 && b != 0) begin
                m[a-1][b-1] = m[a-1][b-1] - cond;
                m[b-1][a-1] = m[b-1][a-1] - cond;
            end
        end
    endtask

    // A current source taking amps out of node a and pushing it into node b.
    task source(input integer a, input integer b, input real amps);
        begin
            if (a != 0) m[a-1][nodes] = m[a-1][nodes] - amps;
            if (b != 0) m[b-1][nodes] = m[b-1][nodes] + amps;
        end
    endtask

    // Gaussian elimination with partial pivoting, then back substitution into v[1..nodes].
    task eliminate;  // "solve" is a SystemVerilog keyword
        begin
            for (c = 0; c < nodes; c = c + 1) begin
                top = c;
                for (r = c + 1; r < nodes; r = r + 1)
                    if (mag(m[r][c]) > mag(m[top][c])) top = r;
                for (j = 0; j <= nodes; j = j + 1) begin
                    t = m[c][j]; m[c][j] = m[top][j]; m[top][j] = t;
                end
                for (r = c + 1; r < nodes; r = r + 1) begin
                    f = m[r][c] / m[c][c];
                    for (j = c; j <= nodes; j = j + 1) m[r][j] = m[r][j] - f * m[c][j];
                end
            end
            v[0] = 0.0;
            for (r = nodes - 1; r >= 0; r = r - 1) begin
                s = m[r][nodes];
                for (j = r + 1; j < nodes; j = j + 1) s = s - m[r][j] * v[j + 1];
                v[r + 1] = s / m[r][r];
            end
        end
    endtask

    task currents;
        for (k = 0; k < parts; k = k + 1)
            $display("  R%0d carries %.4f mA from node %0d to node %0d", k + 1,
                     (v[ra[k]] - v[rb[k]]) / rohm[k] * 1e3, ra[k], rb[k]);
    endtask

    initial begin
        // The page's circuit: 1 mA into node 1; R1 1k from node 1 to ground, R2 1k between the nodes,
        // R3 2k from node 2 to ground.
        start(2);
        resistor(1, 0, 1e3); resistor(1, 2, 1e3); resistor(2, 0, 2e3);
        source(0, 1, 1e-3);
        eliminate;
        $display("v1 = %.4f V, v2 = %.4f V", v[1], v[2]);
        currents;

        // A bridge: 10 mA into node 1, five resistors among three nodes.
        start(3);
        resistor(1, 2, 1e3); resistor(1, 3, 2e3); resistor(2, 3, 3e3); resistor(2, 0, 2e3); resistor(3, 0, 1e3);
        source(0, 1, 10e-3);
        eliminate;
        $display("bridge: v1 = %.4f V, v2 = %.4f V, v3 = %.4f V", v[1], v[2], v[3]);
        currents;
        $finish(0);
    end
endmodule
