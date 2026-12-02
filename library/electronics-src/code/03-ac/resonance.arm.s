/* The resonant frequency, damping ratio and quality factor of a series RLC circuit.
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
pi:         .double 3.14159265358979323846
ind:        .double 10e-6
cap:        .double 100e-9
kilo:       .double 1e3
tiny:       .double 1e-9
rs:         .double 1.0, 5.0, 20.0, 50.0
fmt_f0:     .asciz "10 uH and 100 nF: omega_0 %.0f rad/s, f_0 %.3f kHz, sqrt(L/C) %.2f ohm\n"
fmt_ring:   .asciz "  R %4.0f ohm: zeta %.3f, Q %6.2f, bandwidth %7.3f kHz, rings at %.3f kHz\n"
fmt_crit:   .asciz "  R %4.0f ohm: zeta %.3f, Q %6.2f, bandwidth %7.3f kHz, critically damped\n"
fmt_over:   .asciz "  R %4.0f ohm: zeta %.3f, Q %6.2f, bandwidth %7.3f kHz, overdamped\n"

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        str     x19, [sp, #16]
        str     d8, [sp, #24]           // f_0

        ldd     d3, ind
        ldd     d4, cap
        fmul    d0, d3, d4
        fsqrt   d0, d0
        fmov    d1, #1.0
        fdiv    d0, d1, d0              // omega_0 = 1 / sqrt(L C)
        fmov    d1, #2.0
        ldd     d2, pi
        fmul    d1, d1, d2
        fdiv    d8, d0, d1              // f_0 = omega_0 / (2 pi)
        ldd     d2, kilo
        fdiv    d1, d8, d2
        fdiv    d2, d3, d4
        fsqrt   d2, d2                  // sqrt(L / C), the characteristic impedance
        lad     x0, fmt_f0
        bl      printf

        mov     x19, #0
.Lr:
        lad     x0, rs
        ldr     d0, [x0, x19, lsl #3]   // R
        fmov    d6, #2.0
        fdiv    d1, d0, d6
        ldd     d4, cap
        ldd     d5, ind
        fdiv    d5, d4, d5
        fsqrt   d5, d5
        fmul    d1, d1, d5              // zeta = R / 2 sqrt(C / L)
        fmul    d2, d6, d1
        fmov    d7, #1.0
        fdiv    d2, d7, d2              // Q = 1 / (2 zeta)
        fdiv    d3, d8, d2
        ldd     d6, kilo
        fdiv    d3, d3, d6              // bandwidth f_0 / Q, in kHz
        fsub    d5, d1, d7
        fabs    d5, d5
        ldd     d4, tiny
        lad     x0, fmt_crit
        fcmp    d5, d4
        b.mi    1f                      // |zeta - 1| < 1e-9: critically damped
        lad     x0, fmt_over
        fcmp    d1, d7
        b.ge    1f                      // zeta > 1: overdamped
        fmul    d4, d1, d1              // under 1, it rings at f_0 sqrt(1 - zeta^2)
        fsub    d4, d7, d4
        fsqrt   d4, d4
        fmul    d4, d8, d4
        fdiv    d4, d4, d6
        lad     x0, fmt_ring
1:      bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lr

        mov     w0, #0
        ldr     d8, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

        .section .note.GNU-stack,"",%progbits
