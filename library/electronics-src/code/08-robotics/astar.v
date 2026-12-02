// A* and Dijkstra's algorithm on the grid in the figure: the path, its length, and how many
// cells each expands. With h = 0, A* is Dijkstra's algorithm. A behavioural model: the
// frontier is searched in full for its smallest (f, h, x, y) at each step.
`timescale 1ns / 1ps
module astar;
    localparam integer W = 21, H = 13, CELLS = W * H, ROOM = 4 * CELLS;
    reg [8*W:1] grid [0:H-1];
    integer cost [0:CELLS-1], came_x [0:CELLS-1], came_y [0:CELLS-1], closed [0:CELLS-1];
    integer qf [0:ROOM-1], qh [0:ROOM-1], qx [0:ROOM-1], qy [0:ROOM-1];  // the frontier: (f, h, x, y)
    reg [7:0] picture [0:1][0:CELLS-1];
    integer lengths [0:1], counts [0:1];
    integer waiting, sx, sy, gx, gy, x, y, nx, ny, d, best, k, i, expanded, done, use_h;

    // The character at (cx, cy); "cell" is a Verilog keyword.
    function [7:0] at_grid(input integer cx, input integer cy);
        at_grid = grid[cy][8 * (W - cx) -: 8];
    endfunction

    function integer iabs(input integer v);
        iabs = v < 0 ? -v : v;
    endfunction

    // Manhattan distance to the goal, or 0 for Dijkstra.
    function integer guess(input integer px, input integer py);
        guess = use_h ? iabs(px - gx) + iabs(py - gy) : 0;
    endfunction

    task push(input integer f, input integer gh, input integer px, input integer py);
        begin
            qf[waiting] = f; qh[waiting] = gh; qx[waiting] = px; qy[waiting] = py;
            waiting = waiting + 1;
        end
    endtask

    // Take out the smallest (f, h, x, y): the lowest f first, then the lowest h. Into x and y.
    task pop;
        integer e;
        begin
            best = 0;
            for (e = 1; e < waiting; e = e + 1)
                if (qf[e] < qf[best] || (qf[e] == qf[best] && (qh[e] < qh[best] || (qh[e] == qh[best] &&
                    (qx[e] < qx[best] || (qx[e] == qx[best] && qy[e] < qy[best]))))))
                    best = e;
            x = qx[best]; y = qy[best];
            waiting = waiting - 1;
            qf[best] = qf[waiting]; qh[best] = qh[waiting]; qx[best] = qx[waiting]; qy[best] = qy[waiting];
        end
    endtask

    task search(input integer which, input integer with_h);
        begin
            use_h = with_h;
            for (y = 0; y < H; y = y + 1)
                for (x = 0; x < W; x = x + 1) begin
                    if (at_grid(x, y) == "S") begin sx = x; sy = y; end
                    if (at_grid(x, y) == "G") begin gx = x; gy = y; end
                end
            for (i = 0; i < CELLS; i = i + 1) begin
                cost[i] = 1000000; closed[i] = 0;
            end
            cost[sy * W + sx] = 0;
            waiting = 0;
            push(guess(sx, sy), guess(sx, sy), sx, sy);
            expanded = 0; done = 0;
            while (waiting > 0 && !done) begin
                pop;
                if (!closed[y * W + x]) begin  // otherwise already expanded by a cheaper route
                    closed[y * W + x] = 1;
                    expanded = expanded + 1;
                    if (x == gx && y == gy) done = 1;
                    else
                        for (d = 0; d < 4; d = d + 1) begin
                            nx = d == 0 ? x + 1 : d == 1 ? x - 1 : x;
                            ny = d == 2 ? y + 1 : d == 3 ? y - 1 : y;
                            if (nx >= 0 && nx < W && ny >= 0 && ny < H)
                                if (at_grid(nx, ny) != "#" && cost[y * W + x] + 1 < cost[ny * W + nx]) begin
                                    cost[ny * W + nx] = cost[y * W + x] + 1;
                                    came_x[ny * W + nx] = x; came_y[ny * W + nx] = y;
                                    push(cost[ny * W + nx] + guess(nx, ny), guess(nx, ny), nx, ny);
                                end
                        end
                end
            end
            // The picture: + expanded, * on the path.
            for (y = 0; y < H; y = y + 1)
                for (x = 0; x < W; x = x + 1)
                    picture[which][y * W + x] = closed[y * W + x] ? "+" : at_grid(x, y);
            x = came_x[gy * W + gx]; y = came_y[gy * W + gx];
            while (x != sx || y != sy) begin
                picture[which][y * W + x] = "*";
                k = came_x[y * W + x]; y = came_y[y * W + x]; x = k;
            end
            picture[which][sy * W + sx] = "S"; picture[which][gy * W + gx] = "G";
            lengths[which] = cost[gy * W + gx]; counts[which] = expanded;
        end
    endtask

    initial begin
        grid[0] = ".....................";
        grid[1] = ".....................";
        grid[2] = "......#####..........";
        grid[3] = "..........#..........";
        grid[4] = "..........#....#.....";
        grid[5] = "..........#....#.....";
        grid[6] = "S.........#....#....G";
        grid[7] = "..........#....#.....";
        grid[8] = "..........#....#.....";
        grid[9] = "..........#..........";
        grid[10] = "......#####..........";
        grid[11] = ".....................";
        grid[12] = ".....................";
        search(0, 0);
        $display("Dijkstra (h = 0): path of %0d steps, %0d cells expanded", lengths[0], counts[0]);
        search(1, 1);
        $display("A* (Manhattan):   path of %0d steps, %0d cells expanded", lengths[1], counts[1]);
        for (y = 0; y < H; y = y + 1) begin
            for (x = 0; x < W; x = x + 1) $write("%c", picture[0][y * W + x]);
            $write("   ");
            for (x = 0; x < W; x = x + 1) $write("%c", picture[1][y * W + x]);
            $display("");
        end
        $finish(0);
    end
endmodule
