/* Node analysis: stamp every part into G v = i, then solve by Gaussian elimination.
   AArch64 Linux, in the syntax of Jon's Arm Reference.  gcc main.s -o main -lm && ./main */

        .macro  lad reg, sym            // the address of a label
        adrp    \reg, \sym
        add     \reg, \reg, #:lo12:\sym
        .endm
        .macro  ldd reg, sym            // a double stored at a label
        adrp    x16, \sym
        ldr     \reg, [x16, #:lo12:\sym]
        .endm

// A part is 16 bytes: node a (word), node b (word), then its value (double): ohms for a resistor,
// amps for a current source, which takes current out of node a and pushes it into node b.
// The matrix holds MAX = 4 rows of MAX + 1 = 5 doubles: 40 bytes a row.

        .section .rodata
        .align 3
// The page's circuit: 1 mA into node 1; R1 1k from node 1 to ground, R2 1k between the nodes,
// R3 2k from node 2 to ground.
resistors:  .word 1, 0
            .double 1e3
            .word 1, 2
            .double 1e3
            .word 2, 0
            .double 2e3
source:     .word 0, 1
            .double 1e-3
// A bridge: 10 mA into node 1, five resistors among three nodes.
bridge:     .word 1, 2
            .double 1e3
            .word 1, 3
            .double 2e3
            .word 2, 3
            .double 3e3
            .word 2, 0
            .double 2e3
            .word 3, 0
            .double 1e3
feed:       .word 0, 1
            .double 10e-3
thousand:   .double 1e3
fmt_v2:     .asciz "v1 = %.4f V, v2 = %.4f V\n"
fmt_v3:     .asciz "bridge: v1 = %.4f V, v2 = %.4f V, v3 = %.4f V\n"
fmt_r:      .asciz "  R%d carries %.4f mA from node %d to node %d\n"

        .text
// solve: n in x0, the n by n+1 matrix at x1, the answer to x2.
// Gaussian elimination with partial pivoting, then back substitution.
solve:
        mov     x6, #40                 // bytes in a row
        mov     x3, #0                  // c, the column being cleared
.Lcol:
        cmp     x3, x0
        b.ge    .Lback
        mov     x4, x3                  // top: the row with the largest |m[r][c]|
        add     x5, x3, #1              // r
.Lpivot:
        cmp     x5, x0
        b.ge    .Lswap
        madd    x7, x5, x6, x1
        ldr     d0, [x7, x3, lsl #3]
        fabs    d0, d0                  // |m[r][c]|
        madd    x7, x4, x6, x1
        ldr     d1, [x7, x3, lsl #3]
        fabs    d1, d1                  // |m[top][c]|
        fcmp    d0, d1
        csel    x4, x5, x4, gt
        add     x5, x5, #1
        b       .Lpivot
.Lswap:
        madd    x8, x3, x6, x1          // row c
        madd    x9, x4, x6, x1          // row top
        mov     x5, #0                  // j
1:      ldr     d0, [x8, x5, lsl #3]
        ldr     d1, [x9, x5, lsl #3]
        str     d1, [x8, x5, lsl #3]
        str     d0, [x9, x5, lsl #3]
        add     x5, x5, #1
        cmp     x5, x0
        b.le    1b                      // j <= n
        add     x5, x3, #1              // r
.Lrow:
        cmp     x5, x0
        b.ge    .Lnext
        madd    x9, x5, x6, x1          // row r
        ldr     d2, [x9, x3, lsl #3]
        ldr     d0, [x8, x3, lsl #3]
        fdiv    d2, d2, d0              // k = m[r][c] / m[c][c]
        mov     x7, x3                  // j
2:      ldr     d0, [x8, x7, lsl #3]
        fmul    d0, d2, d0
        ldr     d1, [x9, x7, lsl #3]
        fsub    d1, d1, d0              // m[r][j] -= k m[c][j]
        str     d1, [x9, x7, lsl #3]
        add     x7, x7, #1
        cmp     x7, x0
        b.le    2b
        add     x5, x5, #1
        b       .Lrow
.Lnext:
        add     x3, x3, #1
        b       .Lcol
.Lback:
        sub     x3, x0, #1              // r, from the last row up
3:      cmp     x3, #0
        b.lt    .Ldone
        madd    x8, x3, x6, x1
        ldr     d0, [x8, x0, lsl #3]    // s = m[r][n]
        add     x5, x3, #1              // j
4:      cmp     x5, x0
        b.ge    5f
        ldr     d1, [x8, x5, lsl #3]
        ldr     d2, [x2, x5, lsl #3]
        fmul    d1, d1, d2
        fsub    d0, d0, d1              // s -= m[r][j] x[j]
        add     x5, x5, #1
        b       4b
5:      ldr     d1, [x8, x3, lsl #3]
        fdiv    d0, d0, d1
        str     d0, [x2, x3, lsl #3]    // x[r] = s / m[r][r]
        sub     x3, x3, #1
        b       3b
.Ldone:
        ret

// nodal: nodes in x0, resistors at x1 (count in w2), sources at x3 (count in w4),
// node voltages to v[0..nodes] at x5, v[0] being ground.
nodal:
        stp     x29, x30, [sp, #-176]!
        mov     x29, sp
        add     x9, sp, #16             // the matrix
        mov     x10, #20
1:      str     xzr, [x9], #8           // zero the matrix
        subs    x10, x10, #1
        b.ne    1b
        add     x9, sp, #16
        mov     x6, #40
        fmov    d3, #1.0
// Stamp: the conductance adds to both diagonal entries and subtracts from the two joining them.
        sub     x11, x9, #48            // m[a-1][b-1] sits at x11 + 40 a + 8 b
2:      cbz     w2, .Lsources
        ldp     w12, w13, [x1]          // a, b
        ldr     d0, [x1, #8]
        fdiv    d0, d3, d0              // cond = 1 / R
        cbz     w12, 3f
        madd    x14, x12, x6, x11
        add     x14, x14, x12, lsl #3
        ldr     d1, [x14]
        fadd    d1, d1, d0
        str     d1, [x14]               // m[a-1][a-1] += cond
3:      cbz     w13, 4f
        madd    x14, x13, x6, x11
        add     x14, x14, x13, lsl #3
        ldr     d1, [x14]
        fadd    d1, d1, d0
        str     d1, [x14]               // m[b-1][b-1] += cond
        cbz     w12, 4f
        madd    x14, x12, x6, x11
        add     x14, x14, x13, lsl #3
        ldr     d1, [x14]
        fsub    d1, d1, d0
        str     d1, [x14]               // m[a-1][b-1] -= cond
        madd    x14, x13, x6, x11
        add     x14, x14, x12, lsl #3
        ldr     d1, [x14]
        fsub    d1, d1, d0
        str     d1, [x14]               // m[b-1][a-1] -= cond
4:      add     x1, x1, #16
        sub     w2, w2, #1
        b       2b
// The sources fill the last column.
.Lsources:
        sub     x15, x9, #40
        add     x15, x15, x0, lsl #3    // m[a-1][n] sits at x15 + 40 a
5:      cbz     w4, .Lsolve
        ldp     w12, w13, [x3]
        ldr     d0, [x3, #8]            // amps
        cbz     w12, 6f
        madd    x14, x12, x6, x15
        ldr     d1, [x14]
        fsub    d1, d1, d0
        str     d1, [x14]               // out of node a
6:      cbz     w13, 7f
        madd    x14, x13, x6, x15
        ldr     d1, [x14]
        fadd    d1, d1, d0
        str     d1, [x14]               // into node b
7:      add     x3, x3, #16
        sub     w4, w4, #1
        b       5b
.Lsolve:
        str     xzr, [x5]               // v[0], ground: the bits of 0.0
        mov     x1, x9
        add     x2, x5, #8
        bl      solve                   // x0 still holds nodes
        ldp     x29, x30, [sp], #176
        ret

// currents: resistors at x0 (count in w1), node voltages at x2.
currents:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]
        mov     x19, x0                 // the part
        mov     w20, w1                 // how many
        mov     x21, x2                 // v
        mov     w22, #0                 // k
1:      cmp     w22, w20
        b.ge    2f
        ldp     w2, w3, [x19]           // a, b
        ldr     d0, [x21, x2, lsl #3]
        ldr     d1, [x21, x3, lsl #3]
        fsub    d0, d0, d1
        ldr     d1, [x19, #8]
        fdiv    d0, d0, d1
        ldd     d1, thousand
        fmul    d0, d0, d1              // (v[a] - v[b]) / R in mA
        add     w1, w22, #1
        lad     x0, fmt_r
        bl      printf
        add     x19, x19, #16
        add     w22, w22, #1
        b       1b
2:      ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        // v[0..MAX], five doubles, at [sp, #16]

        mov     w0, #2
        lad     x1, resistors
        mov     w2, #3
        lad     x3, source
        mov     w4, #1
        add     x5, sp, #16
        bl      nodal
        ldp     d0, d1, [sp, #24]
        lad     x0, fmt_v2
        bl      printf
        lad     x0, resistors
        mov     w1, #3
        add     x2, sp, #16
        bl      currents

        mov     w0, #3
        lad     x1, bridge
        mov     w2, #5
        lad     x3, feed
        mov     w4, #1
        add     x5, sp, #16
        bl      nodal
        ldp     d0, d1, [sp, #24]
        ldr     d2, [sp, #40]
        lad     x0, fmt_v3
        bl      printf
        lad     x0, bridge
        mov     w1, #5
        add     x2, sp, #16
        bl      currents

        mov     w0, #0
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
