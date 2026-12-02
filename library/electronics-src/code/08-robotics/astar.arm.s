/* A* and Dijkstra's algorithm on the grid in the figure: the path, its length, and how many
   cells each expands. With h = 0, A* is Dijkstra's algorithm.
   AArch64 Linux, in the syntax of Jon's Arm Reference.  gcc main.s -o main -lm && ./main */

        .macro  lad reg, sym            // the address of a label
        adrp    \reg, \sym
        add     \reg, \reg, #:lo12:\sym
        .endm

        .equ    W, 21
        .equ    H, 13

        .section .rodata
grid:       .ascii  "....................."   // the map, W characters a row, H rows
            .ascii  "....................."
            .ascii  "......#####.........."
            .ascii  "..........#.........."
            .ascii  "..........#....#....."
            .ascii  "..........#....#....."
            .ascii  "S.........#....#....G"
            .ascii  "..........#....#....."
            .ascii  "..........#....#....."
            .ascii  "..........#.........."
            .ascii  "......#####.........."
            .ascii  "....................."
            .ascii  "....................."
        .align 2
steps_x:    .word   1, -1, 0, 0         // the four neighbours: right, left, down, up
steps_y:    .word   0, 0, 1, -1
fmt_dijk:   .asciz  "Dijkstra (h = 0): path of %d steps, %d cells expanded\n"
fmt_astar:  .asciz  "A* (Manhattan):   path of %d steps, %d cells expanded\n"
fmt_rows:   .asciz  "%s   %s\n"

        .bss
        .align 3
frontier:   .zero   16 * 4 * W * H      // (f, h, x, y) entries waiting to be expanded
waiting:    .zero   4                   // how many
use_h:      .zero   4                   // 1 for A*, 0 for Dijkstra
start_x:    .zero   4
start_y:    .zero   4
goal_x:     .zero   4
goal_y:     .zero   4
cost:       .zero   4 * W * H           // steps from the start, per cell
came:       .zero   8 * W * H           // the cell each was reached from, (x, y)
closed:     .zero   4 * W * H           // 1 once expanded
left:       .zero   (W + 1) * H         // the two pictures, one text row per grid row
right:      .zero   (W + 1) * H

        .text
// find: a character in w0.  Returns the x of its last place in the map in w0 and its y in w1.
find:
        lad     x8, grid
        mov     x9, #0
        mov     w10, #0
1:      ldrb    w11, [x8, x9]
        cmp     w11, w0
        csel    w10, w9, w10, eq
        add     x9, x9, #1
        cmp     x9, #273                // W H
        b.ne    1b
        mov     w11, #W
        udiv    w1, w10, w11            // the row
        msub    w0, w1, w11, w10        // the column
        ret

// heur: x in w0, y in w1.  h: the Manhattan distance to the goal, or 0 for Dijkstra.
heur:
        lad     x2, use_h
        ldr     w2, [x2]
        cbz     w2, 1f
        lad     x3, goal_x
        ldr     w3, [x3]
        subs    w0, w0, w3
        cneg    w0, w0, mi              // |x - goal x|
        lad     x3, goal_y
        ldr     w3, [x3]
        subs    w1, w1, w3
        cneg    w1, w1, mi              // |y - goal y|
        add     w0, w0, w1
        ret
1:      mov     w0, #0
        ret

// fpush: f in w0, h in w1, x in w2, y in w3.  Adds an entry to the frontier.
fpush:
        lad     x8, waiting
        ldr     w9, [x8]
        lad     x10, frontier
        add     x10, x10, x9, lsl #4
        stp     w0, w1, [x10]
        stp     w2, w3, [x10, #8]
        add     w9, w9, #1
        str     w9, [x8]
        ret

// fpop: takes the entry with the smallest (f, h, x, y), searching the whole frontier: small
// enough here.  Returns its x in w0 and its y in w1.
fpop:
        lad     x8, frontier
        lad     x12, waiting
        ldr     w9, [x12]
        mov     w2, #0                  // the best so far
        mov     w3, #1                  // k
1:      cmp     w3, w9
        b.ge    4f
        add     x10, x8, x3, lsl #4     // entry k
        add     x11, x8, x2, lsl #4     // the best
        mov     x4, #0
2:      ldr     w5, [x10, x4, lsl #2]
        ldr     w6, [x11, x4, lsl #2]
        cmp     w5, w6
        b.ne    3f                      // the first field that differs decides
        add     x4, x4, #1
        cmp     x4, #4
        b.ne    2b
        b       5f
3:      csel    w2, w3, w2, lt
5:      add     w3, w3, #1
        b       1b
4:      add     x10, x8, x2, lsl #4
        sub     w9, w9, #1
        add     x11, x8, x9, lsl #4
        ldp     w0, w1, [x10, #8]       // its x and y
        ldp     x4, x5, [x11]           // the last entry fills the gap
        stp     x4, x5, [x10]
        str     w9, [x12]
        ret

// search: use_h in w0, the picture at x1 (+ expanded, * on the path).
// Returns the path length in w0 and how many cells it expanded in w1.
search:
        stp     x29, x30, [sp, #-96]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]
        stp     x23, x24, [sp, #48]
        stp     x25, x26, [sp, #64]
        stp     x27, x28, [sp, #80]
        lad     x8, use_h
        str     w0, [x8]
        mov     x19, x1                 // the picture
        mov     w0, #83                 // 'S'
        bl      find
        lad     x8, start_x
        str     w0, [x8]
        lad     x8, start_y
        str     w1, [x8]
        mov     w0, #71                 // 'G'
        bl      find
        lad     x8, goal_x
        str     w0, [x8]
        lad     x8, goal_y
        str     w1, [x8]
        lad     x8, cost
        lad     x9, closed
        mov     w1, #0x4240
        movk    w1, #0xf, lsl #16       // 1000000
        mov     x0, #0
1:      str     w1, [x8, x0, lsl #2]
        str     wzr, [x9, x0, lsl #2]
        add     x0, x0, #1
        cmp     x0, #273                // W H
        b.ne    1b
        lad     x0, start_x
        ldr     w20, [x0]
        lad     x0, start_y
        ldr     w21, [x0]
        mov     w0, #W
        madd    w0, w21, w0, w20
        str     wzr, [x8, w0, uxtw #2]  // the start costs nothing
        lad     x8, waiting
        str     wzr, [x8]
        mov     w0, w20
        mov     w1, w21
        bl      heur
        mov     w1, w0
        mov     w2, w20
        mov     w3, w21
        bl      fpush                   // the lowest f first, then the lowest h
        mov     w27, #0                 // cells expanded
.Lsearch:
        lad     x8, waiting
        ldr     w8, [x8]
        cbz     w8, .Ldone
        bl      fpop
        mov     w20, w0                 // x
        mov     w21, w1                 // y
        mov     w8, #W
        madd    w23, w21, w8, w20       // the cell's index
        lad     x8, closed
        ldr     w9, [x8, w23, uxtw #2]
        cbnz    w9, .Lsearch            // already expanded by a cheaper route
        mov     w9, #1
        str     w9, [x8, w23, uxtw #2]
        add     w27, w27, #1
        lad     x8, goal_x
        ldr     w8, [x8]
        cmp     w20, w8
        b.ne    2f
        lad     x8, goal_y
        ldr     w8, [x8]
        cmp     w21, w8
        b.eq    .Ldone
2:      mov     w22, #0                 // k: each neighbour
3:      lad     x8, steps_x
        ldr     w24, [x8, w22, uxtw #2]
        add     w24, w24, w20           // nx
        lad     x8, steps_y
        ldr     w25, [x8, w22, uxtw #2]
        add     w25, w25, w21           // ny
        cmp     w24, #0
        b.lt    4f
        cmp     w24, #W
        b.ge    4f
        cmp     w25, #0
        b.lt    4f
        cmp     w25, #H
        b.ge    4f
        mov     w8, #W
        madd    w28, w25, w8, w24       // the neighbour's index
        lad     x8, grid
        ldrb    w9, [x8, x28]
        cmp     w9, #35                 // '#', a wall
        b.eq    4f
        lad     x8, cost
        ldr     w26, [x8, w23, uxtw #2]
        add     w26, w26, #1            // a step further than this cell
        ldr     w9, [x8, w28, uxtw #2]
        cmp     w26, w9
        b.ge    4f
        str     w26, [x8, w28, uxtw #2]
        lad     x8, came
        add     x8, x8, x28, lsl #3
        stp     w20, w21, [x8]
        mov     w0, w24
        mov     w1, w25
        bl      heur
        mov     w1, w0
        add     w0, w26, w0             // f = cost + h
        mov     w2, w24
        mov     w3, w25
        bl      fpush
4:      add     w22, w22, #1
        cmp     w22, #4
        b.ne    3b
        b       .Lsearch

.Ldone:
        lad     x9, closed
        lad     x10, grid
        mov     w8, #0                  // y
5:      mov     w11, #0                 // x
6:      mov     w12, #W
        madd    w12, w8, w12, w11
        ldrb    w13, [x10, x12]
        ldr     w14, [x9, x12, lsl #2]
        mov     w15, #43                // '+'
        cmp     w14, #0
        csel    w13, w15, w13, ne
        mov     w12, #22                // W + 1
        madd    w12, w8, w12, w11
        strb    w13, [x19, x12]
        add     w11, w11, #1
        cmp     w11, #W
        b.ne    6b
        mov     w12, #22
        madd    w12, w8, w12, w11
        strb    wzr, [x19, x12]         // the end of the row
        add     w8, w8, #1
        cmp     w8, #H
        b.ne    5b
        lad     x9, came                // the path, back from the goal
        lad     x8, goal_x
        ldr     w10, [x8]
        lad     x8, goal_y
        ldr     w11, [x8]
        lad     x8, start_x
        ldr     w6, [x8]
        lad     x8, start_y
        ldr     w7, [x8]
        mov     w12, #W
        madd    w12, w11, w12, w10
        add     x12, x9, x12, lsl #3
        ldp     w13, w14, [x12]         // x, y
7:      cmp     w13, w6
        b.ne    8f
        cmp     w14, w7
        b.eq    9f
8:      mov     w12, #22
        madd    w12, w14, w12, w13
        mov     w15, #42                // '*'
        strb    w15, [x19, x12]
        mov     w12, #W
        madd    w12, w14, w12, w13
        add     x12, x9, x12, lsl #3
        ldp     w13, w14, [x12]
        b       7b
9:      mov     w12, #22
        madd    w12, w7, w12, w6
        mov     w15, #83                // 'S'
        strb    w15, [x19, x12]
        mov     w12, #22
        madd    w12, w11, w12, w10
        mov     w15, #71                // 'G'
        strb    w15, [x19, x12]
        lad     x8, cost
        mov     w12, #W
        madd    w12, w11, w12, w10
        ldr     w0, [x8, x12, lsl #2]   // the path's length
        mov     w1, w27
        ldp     x27, x28, [sp, #80]
        ldp     x25, x26, [sp, #64]
        ldp     x23, x24, [sp, #48]
        ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #96
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        str     x19, [sp, #16]

        mov     w0, #0
        lad     x1, left
        bl      search
        mov     w2, w1
        mov     w1, w0
        lad     x0, fmt_dijk
        bl      printf
        mov     w0, #1
        lad     x1, right
        bl      search
        mov     w2, w1
        mov     w1, w0
        lad     x0, fmt_astar
        bl      printf
        mov     w19, #0
.Lrow:
        mov     w8, #22
        mul     w8, w19, w8
        lad     x1, left
        add     x1, x1, x8
        lad     x2, right
        add     x2, x2, x8
        lad     x0, fmt_rows
        bl      printf
        add     w19, w19, #1
        cmp     w19, #H
        b.ne    .Lrow

        mov     w0, #0
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

        .section .note.GNU-stack,"",%progbits
