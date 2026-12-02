/* RC low-pass and high-pass filters swept through the corner frequency, and decibels.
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
res:        .double 1.6e3
cap:        .double 100e-9
deg180:     .double 180.0
ninety:     .double 90.0
fmt_fc:     .asciz "1.6k and 100 nF: f_c = %.1f Hz\n"
fmt_f:      .asciz "  %8.1f Hz: low-pass %8.3f dB at %6.1f deg, high-pass %8.3f dB at %5.1f deg\n"
fmt_ratio:  .asciz "ratio %.3f: %7.2f dB as voltages, %7.2f dB as powers\n"

        .data
        .align 3
freqs:      .double 10.0, 100.0, 0.0, 10e3, 100e3   // the middle one becomes f_c
ratios:     .double 2.0, 10.0, 0.5, 0.1, 0.0        // the last one becomes 1 / sqrt(2)

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-80]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #32]       // f, x
        stp     d10, d11, [sp, #48]     // the angle, sqrt(1 + x^2)
        str     d12, [sp, #64]          // the low-pass dB

        fmov    d0, #2.0
        ldd     d1, pi
        fmul    d0, d0, d1
        ldd     d1, res
        fmul    d0, d0, d1
        ldd     d1, cap
        fmul    d0, d0, d1
        fmov    d1, #1.0
        fdiv    d0, d1, d0              // f_c = 1 / (2 pi R C)
        lad     x0, freqs
        str     d0, [x0, #16]
        lad     x0, fmt_fc
        bl      printf

        mov     x19, #0
.Lfreq:
        lad     x0, freqs
        ldr     d8, [x0, x19, lsl #3]   // f
        fmov    d0, #2.0
        ldd     d1, pi
        fmul    d0, d0, d1
        fmul    d0, d0, d8
        ldd     d1, res
        fmul    d0, d0, d1
        ldd     d1, cap
        fmul    d9, d0, d1              // x = omega R C, which is f / f_c
        fmov    d0, d9
        bl      atan
        ldd     d1, deg180
        fmul    d0, d0, d1
        ldd     d1, pi
        fdiv    d10, d0, d1             // the angle, in degrees
        fmul    d0, d9, d9
        fmov    d1, #1.0
        fadd    d0, d1, d0
        fsqrt   d11, d0                 // sqrt(1 + x^2)
        fdiv    d0, d1, d11             // the low-pass gain
        bl      log10
        fmov    d1, #20.0
        fmul    d12, d0, d1             // in dB
        fdiv    d0, d9, d11             // the high-pass gain
        bl      log10
        fmov    d1, #20.0
        fmul    d3, d0, d1              // in dB
        ldd     d4, ninety
        fsub    d4, d4, d10             // the high-pass angle, 90 - angle
        fneg    d2, d10                 // the low-pass angle, -angle
        fmov    d1, d12
        fmov    d0, d8
        lad     x0, fmt_f
        bl      printf
        add     x19, x19, #1
        cmp     x19, #5
        b.ne    .Lfreq

        fmov    d0, #2.0
        fsqrt   d0, d0
        fmov    d1, #1.0
        fdiv    d0, d1, d0
        lad     x0, ratios
        str     d0, [x0, #32]
        mov     x19, #0
.Lratio:
        lad     x0, ratios
        ldr     d8, [x0, x19, lsl #3]
        fmov    d0, d8
        bl      log10
        fmov    d1, #20.0
        fmul    d1, d1, d0              // 20 log10 for voltages
        fmov    d2, #10.0
        fmul    d2, d2, d0              // 10 log10 for powers
        fmov    d0, d8
        lad     x0, fmt_ratio
        bl      printf
        add     x19, x19, #1
        cmp     x19, #5
        b.ne    .Lratio

        mov     w0, #0
        ldr     d12, [sp, #64]
        ldp     d10, d11, [sp, #48]
        ldp     d8, d9, [sp, #32]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #80
        ret

        .section .note.GNU-stack,"",%progbits
