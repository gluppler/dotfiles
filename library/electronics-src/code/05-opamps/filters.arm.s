/* An inverting low-pass filter with gain, and Sallen-Key second-order low-pass filters.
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
tiny:       .double 1e-9
r_in:       .double 10e3
r_f:        .double 100e3
c_f:        .double 1.6e-9
near:       .double 0.1, 1.0, 10.0      // f / f_c
r10k:       .double 10e3                // R1 and R2 of the Sallen-Key
caps:       .double 10e-9, 10e-9        // C1, C2
            .double 20e-9, 10e-9
            .double 40e-9, 10e-9
ratios:     .double 0.5, 1.0, 2.0, 10.0
giga:       .double 1e9
fmt_inv:    .asciz "inverting low-pass, 100k over 10k with 1.6 nF: gain %.0f, f_c %.1f Hz\n"
fmt_near:   .asciz "  %7.1f Hz: gain %6.3f, %6.2f dB\n"
fmt_sk:     .asciz "Sallen-Key, 10k and 10k, C1 %.0f nF, C2 %.0f nF: f_c %.1f Hz, Q %.3f\n"
fmt_at:     .asciz "    at %4.1f f_c: %7.2f dB\n"

        .text
// tidy: x in d0.  Rounding can leave a remainder such as -2e-15 where the answer is zero.
tidy:
        fabs    d1, d0
        ldd     d2, tiny
        movi    d3, #0
        fcmp    d1, d2
        fcsel   d0, d3, d0, mi
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]       // f_c, the gain
        stp     d10, d11, [sp, #48]     // Q, x

        fmov    d1, #2.0
        ldd     d2, pi
        fmul    d1, d1, d2
        ldd     d2, r_f
        fmul    d1, d1, d2
        ldd     d2, c_f
        fmul    d1, d1, d2
        fmov    d0, #1.0
        fdiv    d8, d0, d1              // f_c = 1 / (2 pi R_f C_f)
        fmov    d1, d8
        ldd     d0, r_f
        ldd     d2, r_in
        fdiv    d0, d0, d2
        lad     x0, fmt_inv
        bl      printf

        mov     x19, #0
.Lnear:
        lad     x0, near
        ldr     d11, [x0, x19, lsl #3]
        fmul    d1, d11, d11
        fmov    d2, #1.0
        fadd    d2, d2, d1
        fsqrt   d2, d2
        ldd     d0, r_f
        ldd     d1, r_in
        fdiv    d0, d0, d1
        fdiv    d9, d0, d2              // |H| = R_f / R_in / sqrt(1 + (f / f_c)^2)
        fmov    d0, d9
        bl      log10
        fmov    d1, #20.0
        fmul    d2, d1, d0
        fmov    d1, d9
        fmul    d0, d11, d8
        lad     x0, fmt_near
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lnear

        mov     x19, #0
.Lsk:
        lad     x0, caps
        add     x0, x0, x19, lsl #4
        ldp     d4, d5, [x0]            // C1, C2
        ldd     d6, r10k
        fmul    d1, d6, d6
        fmul    d1, d1, d4
        fmul    d1, d1, d5
        fsqrt   d1, d1                  // sqrt(R1 R2 C1 C2)
        fadd    d2, d6, d6
        fmul    d2, d5, d2
        fdiv    d10, d1, d2             // Q = sqrt(R1 R2 C1 C2) / (C2 (R1 + R2))
        fmov    d2, #2.0
        ldd     d3, pi
        fmul    d2, d2, d3
        fmul    d2, d2, d1
        fmov    d3, #1.0
        fdiv    d2, d3, d2              // f_c = 1 / (2 pi sqrt(R1 R2 C1 C2))
        fmov    d3, d10
        ldd     d6, giga
        fmul    d0, d4, d6
        fmul    d1, d5, d6
        lad     x0, fmt_sk
        bl      printf
        mov     x20, #0
.Lratio:
        lad     x0, ratios
        ldr     d11, [x0, x20, lsl #3]  // x = f / f_c
        fmul    d1, d11, d11
        fmov    d2, #1.0
        fsub    d2, d2, d1              // re = 1 - x^2
        fdiv    d3, d11, d10            // im = x / Q, as H = 1 / (1 - x^2 + j x / Q)
        fmul    d2, d2, d2
        fmul    d3, d3, d3
        fadd    d0, d2, d3
        bl      log10
        fmov    d1, #-10.0
        fmul    d0, d1, d0
        bl      tidy
        fmov    d1, d0
        fmov    d0, d11
        lad     x0, fmt_at
        bl      printf
        add     x20, x20, #1
        cmp     x20, #4
        b.ne    .Lratio
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lsk

        mov     w0, #0
        ldp     d10, d11, [sp, #48]
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
