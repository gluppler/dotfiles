/* Poles of first- and second-order systems, their step responses, and the same poles sampled.
   AArch64 Linux, in the syntax of Jon's Arm Reference.  gcc main.s -o main -lm && ./main */

        .macro  lad reg, sym            // the address of a label
        adrp    \reg, \sym
        add     \reg, \reg, #:lo12:\sym
        .endm
        .macro  ldd reg, sym            // a double stored at a label
        adrp    x16, \sym
        ldr     \reg, [x16, #:lo12:\sym]
        .endm

        .section .rodata
        .align 3
period:     .double 0.01                // a 10 ms sampling period, for z = e^(sT)
hundred:    .double 100.0
minus_pi:   .double -3.14159265358979323846
times:      .double 0.5, 1.0, 2.5
zetas:      .double 0.2, 0.7, 1.0, 2.0, -0.1
stable:     .asciz "stable"
unstable:   .asciz "unstable"
fmt_first:  .asciz "first order, K = %.0f, tau = %.1f s: one pole, at s = %.1f\n"
fmt_step:   .asciz "  step response at %.1f s: %.4f\n"
fmt_zeta:   .asciz "zeta %4.1f: "
fmt_under:  .asciz "s = %.3f +- %.3fj, overshoot %.1f%%"
fmt_over:   .asciz "s = %.3f and %.3f, no overshoot"
fmt_z:      .asciz "; |z| = %.4f, %s\n"

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]
        stp     d10, d11, [sp, #48]

        fmov    d0, #2.0                // K
        fmov    d1, #0.5                // tau, s
        fmov    d2, #-1.0
        fdiv    d2, d2, d1              // the pole, -1 / tau
        lad     x0, fmt_first
        bl      printf

        lad     x19, times
        mov     x20, #0
.Ltime:
        ldr     d8, [x19, x20, lsl #3]  // t
        fneg    d0, d8
        fmov    d1, #0.5
        fdiv    d0, d0, d1
        bl      exp
        fmov    d1, #1.0
        fsub    d1, d1, d0
        fmov    d2, #2.0
        fmul    d1, d2, d1              // K (1 - e^(-t / tau))
        fmov    d0, d8
        lad     x0, fmt_step
        bl      printf
        add     x20, x20, #1
        cmp     x20, #3
        b.ne    .Ltime

        lad     x19, zetas
        mov     x20, #0
.Lzeta:
        ldr     d8, [x19, x20, lsl #3]  // zeta
        fmov    d0, d8
        lad     x0, fmt_zeta
        bl      printf
        fmov    d0, #1.0
        fmov    d2, #10.0               // w0, rad/s
        fcmp    d8, d0
        b.pl    .Lover                  // zeta < 1: two complex poles
        fmul    d1, d8, d8
        fsub    d1, d0, d1
        fsqrt   d9, d1                  // sqrt(1 - zeta^2)
        fneg    d1, d8
        fmul    d10, d1, d2             // re = -zeta w0
        fmul    d11, d2, d9             // im = w0 sqrt(1 - zeta^2)
        ldd     d0, minus_pi
        fmul    d0, d0, d8
        fdiv    d0, d0, d9
        bl      exp
        ldd     d1, hundred
        fmul    d2, d0, d1              // the overshoot, %
        fmov    d0, d10
        fmov    d1, d11
        lad     x0, fmt_under
        bl      printf
        b       .Lsampled
.Lover:                                 // zeta >= 1: two real poles
        fmul    d1, d8, d8
        fsub    d1, d1, d0
        fsqrt   d1, d1
        fmul    d1, d2, d1              // root = w0 sqrt(zeta^2 - 1)
        fneg    d3, d8
        fmul    d3, d3, d2              // -zeta w0
        fadd    d10, d3, d1             // a: the slower pole, whose z is the larger
        fsub    d1, d3, d1              // b
        fmov    d0, d10
        lad     x0, fmt_over
        bl      printf
.Lsampled:
        ldd     d0, period
        fmul    d0, d10, d0
        bl      exp                     // |z| = e^(re T)
        lad     x1, stable
        lad     x2, unstable
        fmov    d1, #1.0
        fcmp    d0, d1
        csel    x1, x1, x2, mi          // stable inside the unit circle
        lad     x0, fmt_z
        bl      printf
        add     x20, x20, #1
        cmp     x20, #5
        b.ne    .Lzeta

        mov     w0, #0
        ldp     d10, d11, [sp, #48]
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
