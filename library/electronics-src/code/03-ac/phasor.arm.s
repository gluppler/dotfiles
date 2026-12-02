/* Euler's formula summed from its series, and the impedance of R, L and C in series.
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
deg180:     .double 180.0
res:        .double 100.0
ind:        .double 10e-6
cap:        .double 100e-9
freqs:      .double 1e3, 50e3, 500e3, 10e6
kilo:       .double 1e3
fmt_theta:  .asciz "theta %.4f: series %.6f + %.6fj, cos + j sin %.6f + %.6fj\n"
fmt_head:   .asciz "100 ohm, 10 uH and 100 nF in series:\n"
fmt_z:      .asciz "  %8.0f kHz: X_L %9.2f, X_C %9.2f, |Z| %9.2f ohm at %6.1f deg\n"

        .data
        .align 3
thetas:     .double 0.0, 1.0, 2.5       // the first becomes pi / 3

        .text
// euler: theta in d0, the number of terms in w0.  Returns e^(j theta) as re in d0, im in d1,
// summed as 1 + j theta + (j theta)^2 / 2! + ...; each term is the last times j theta / k.
euler:
        fmov    d2, #1.0                // re, the latest term
        movi    d3, #0                  // im
        fmov    d4, d2                  // the sum's real part
        movi    d5, #0                  // its imaginary part
        mov     w1, #1                  // k
1:      cmp     w1, w0
        b.ge    2f
        scvtf   d6, w1
        fneg    d7, d3
        fmul    d7, d7, d0
        fdiv    d7, d7, d6              // next re = -im theta / k
        fmul    d3, d2, d0
        fdiv    d3, d3, d6              // next im = re theta / k
        fmov    d2, d7
        fadd    d4, d4, d2
        fadd    d5, d5, d3
        add     w1, w1, #1
        b       1b
2:      fmov    d0, d4
        fmov    d1, d5
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]
        stp     d10, d11, [sp, #40]
        str     d12, [sp, #56]

        ldd     d0, pi
        fmov    d1, #3.0
        fdiv    d0, d0, d1
        lad     x0, thetas
        str     d0, [x0]
        mov     x19, #0
.Ltheta:
        lad     x0, thetas
        ldr     d8, [x0, x19, lsl #3]   // theta
        fmov    d0, d8
        mov     w0, #20
        bl      euler
        fmov    d9, d0                  // the series' sum
        fmov    d10, d1
        fmov    d0, d8
        bl      cos
        fmov    d11, d0
        fmov    d0, d8
        bl      sin
        fmov    d4, d0
        fmov    d3, d11
        fmov    d2, d10
        fmov    d1, d9
        fmov    d0, d8
        lad     x0, fmt_theta
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Ltheta

        lad     x0, fmt_head
        bl      printf

        mov     x19, #0
.Lfreq:
        lad     x0, freqs
        ldr     d0, [x0, x19, lsl #3]
        fmov    d1, #2.0
        ldd     d2, pi
        fmul    d1, d1, d2
        fmul    d1, d1, d0              // omega = 2 pi f
        ldd     d2, ind
        fmul    d8, d1, d2              // X_L = omega L
        ldd     d2, cap
        fmul    d1, d1, d2
        fmov    d2, #1.0
        fdiv    d9, d2, d1              // X_C = 1 / (omega C)
        fsub    d10, d8, d9             // Z = R + j (X_L - X_C)
        ldd     d0, res
        fmov    d1, d10
        bl      hypot
        fmov    d11, d0                 // |Z|
        fmov    d0, d10
        ldd     d1, res
        bl      atan2
        ldd     d1, deg180
        fmul    d0, d0, d1
        ldd     d1, pi
        fdiv    d4, d0, d1              // its angle, in degrees
        fmov    d3, d11
        fmov    d2, d9
        fmov    d1, d8
        lad     x0, freqs
        ldr     d0, [x0, x19, lsl #3]
        ldd     d5, kilo
        fdiv    d0, d0, d5
        lad     x0, fmt_z
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lfreq

        mov     w0, #0
        ldr     d12, [sp, #56]
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
