/* A one-variable Kalman filter on noisy readings of a slowly drifting value, as in the
   figure: the estimate, its variance and gain, the gain it settles to, and a larger Q.
   AArch64 Linux, in the syntax of Jon's Arm Reference.  gcc main.s -o main -lm && ./main */

        .macro  lad reg, sym            // the address of a label
        adrp    \reg, \sym
        add     \reg, \reg, #:lo12:\sym
        .endm
        .macro  ldd reg, sym            // a double stored at a label
        adrp    x16, \sym
        ldr     \reg, [x16, #:lo12:\sym]
        .endm

        .equ    READINGS, 120

        .section .rodata
        .align 3
two31:      .double 2147483648.0
drift:      .double 0.02                // how far the true value moves a reading
p_start:    .double 1000.0
sixty:      .double 60.0
q_values:   .double 0.01, 0.1
rows:       .word 0, 1, 2, 4, 9, 19, 39, 79, 119
fmt_head1:  .asciz "                     Q = 0.01                   Q = 0.1\n"
fmt_head2:  .asciz "  n  truth reading   estimate  sqrt P       K   estimate  sqrt P       K\n"
fmt_row:    .asciz "%3d %6.2f %7.2f   %8.3f %7.3f %7.4f   %8.3f %7.3f %7.4f\n"
fmt_raw:    .asciz "readings: %.3f RMS off over the last 60\n"
fmt_q:      .asciz "Q = %.2f: K settles to %.4f, and (Q + sqrt(Q^2 + 4 Q R)) / 2 = P^- gives %.4f; %.3f RMS off over the last 60\n"

        .data
        .align 3
seed:       .xword 5

        .bss
        .align 3
truth:      .zero 8 * READINGS
readings:   .zero 8 * READINGS
slow:       .zero 24 * READINGS         // (estimate, P, K) after each reading, Q = 0.01
fast:       .zero 24 * READINGS         // and Q = 0.1

        .text
// uniform: the next number from the generator, in [0, 1), in d0.
uniform:
        lad     x1, seed
        ldr     x0, [x1]
        mov     x2, #0x4e6d
        movk    x2, #0x41c6, lsl #16    // 1103515245
        mov     x3, #12345
        madd    x0, x0, x2, x3
        and     x0, x0, #0x7fffffff     // mod 2^31
        str     x0, [x1]
        ucvtf   d0, x0
        ldd     d1, two31
        fdiv    d0, d0, d1
        ret

// noise: roughly normal, with a standard deviation of 1: three uniform numbers added.  In d0.
noise:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        str     d8, [sp, #16]
        bl      uniform
        fmov    d8, d0
        bl      uniform
        fadd    d8, d8, d0
        bl      uniform
        fadd    d0, d8, d0
        fmov    d1, #1.5
        fsub    d0, d0, d1
        fmov    d1, #2.0
        fmul    d0, d0, d1
        ldr     d8, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

// kalman: out at x0, Q in d0, R in d1.  The estimate, its variance and the gain after each reading.
kalman:
        fmov    d2, xzr                 // x
        ldd     d3, p_start             // P
        fmov    d7, #1.0
        lad     x1, readings
        mov     x2, #0
1:      fadd    d3, d3, d0              // predict: the value may have drifted
        fadd    d4, d3, d1
        fdiv    d5, d3, d4              // gain: how far to trust the new reading
        ldr     d6, [x1, x2, lsl #3]
        fsub    d6, d6, d2
        fmul    d6, d5, d6
        fadd    d2, d2, d6              // update: move towards it
        fsub    d6, d7, d5
        fmul    d3, d3, d6              // and become more certain
        stp     d2, d3, [x0]
        str     d5, [x0, #16]
        add     x0, x0, #24
        add     x2, x2, #1
        cmp     x2, #READINGS
        b.ne    1b
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]

        mov     x19, #0
.Lgen:
        scvtf   d0, x19
        ldd     d1, drift
        fmul    d0, d0, d1
        fmov    d1, #20.0
        fadd    d0, d0, d1
        lad     x0, truth
        str     d0, [x0, x19, lsl #3]   // 20 + 0.02 n
        bl      noise
        lad     x0, truth
        ldr     d1, [x0, x19, lsl #3]
        fadd    d0, d1, d0
        lad     x0, readings
        str     d0, [x0, x19, lsl #3]
        add     x19, x19, #1
        cmp     x19, #READINGS
        b.ne    .Lgen
        lad     x0, slow
        lad     x1, q_values
        ldr     d0, [x1]
        fmov    d1, #1.0
        bl      kalman
        lad     x0, fast
        lad     x1, q_values
        ldr     d0, [x1, #8]
        fmov    d1, #1.0
        bl      kalman

// With R = 1, P after each update equals K, so the table shows the spread sqrt(P) instead.
        lad     x0, fmt_head1
        bl      printf
        lad     x0, fmt_head2
        bl      printf
        mov     x20, #0
.Lrow:
        lad     x0, rows
        ldr     w19, [x0, x20, lsl #2]  // n
        mov     x3, #24
        mul     x3, x19, x3
        lad     x0, slow
        add     x0, x0, x3
        ldp     d2, d3, [x0]
        fsqrt   d3, d3
        ldr     d4, [x0, #16]
        lad     x0, fast
        add     x0, x0, x3
        ldp     d5, d6, [x0]
        fsqrt   d6, d6
        ldr     d7, [x0, #16]
        lad     x0, truth
        ldr     d0, [x0, x19, lsl #3]
        lad     x0, readings
        ldr     d1, [x0, x19, lsl #3]
        mov     w1, w19
        lad     x0, fmt_row
        bl      printf
        add     x20, x20, #1
        cmp     x20, #9
        b.ne    .Lrow

        fmov    d0, xzr
        lad     x1, readings
        lad     x2, truth
        mov     x3, #60
1:      ldr     d1, [x1, x3, lsl #3]
        ldr     d2, [x2, x3, lsl #3]
        fsub    d1, d1, d2
        fmul    d1, d1, d1
        fadd    d0, d0, d1
        add     x3, x3, #1
        cmp     x3, #READINGS
        b.ne    1b
        ldd     d1, sixty
        fdiv    d0, d0, d1
        fsqrt   d0, d0
        lad     x0, fmt_raw
        bl      printf

        mov     x20, #0
.Lq:
        lad     x0, q_values
        ldr     d8, [x0, x20, lsl #3]   // Q
        fmul    d1, d8, d8
        fmov    d2, #4.0
        fmul    d2, d2, d8
        fmov    d3, #1.0
        fmul    d2, d2, d3
        fadd    d1, d1, d2
        fsqrt   d1, d1
        fadd    d1, d8, d1
        fmov    d2, #2.0
        fdiv    d1, d1, d2              // P^- once settled, from P^- = P^- R / (P^- + R) + Q
        fadd    d2, d1, d3
        fdiv    d9, d1, d2              // the gain that gives
        lad     x1, slow
        lad     x0, fast
        cmp     x20, #0
        csel    x1, x1, x0, eq
        fmov    d3, xzr
        lad     x2, truth
        mov     x3, #60
2:      mov     x4, #24
        mul     x4, x3, x4
        ldr     d4, [x1, x4]
        ldr     d5, [x2, x3, lsl #3]
        fsub    d4, d4, d5
        fmul    d4, d4, d4
        fadd    d3, d3, d4
        add     x3, x3, #1
        cmp     x3, #READINGS
        b.ne    2b
        ldd     d4, sixty
        fdiv    d3, d3, d4
        fsqrt   d3, d3
        ldr     d1, [x1, #2872]         // the last gain: 24 (READINGS - 1) + 16
        fmov    d2, d9
        fmov    d0, d8
        lad     x0, fmt_q
        bl      printf
        add     x20, x20, #1
        cmp     x20, #2
        b.ne    .Lq

        mov     w0, #0
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .section .note.GNU-stack,"",%progbits
