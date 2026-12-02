/* Aliasing: where frequencies above half the sampling rate land, and samples that cannot
   tell two sines apart.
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
tiny:       .double 1e-9
kilo:       .double 1e3
f_s:        .double 10e3                // the sampling rate, Hz
f_11k:      .double 11e3
f_20k:      .double 20e3
two_pi:     .double 6.283185307179586476925286766559
freqs:      .double 1e3, 4e3, 6e3, 9e3, 11e3, 21e3, 49e3
fmt_alias:  .asciz "%2.0f kHz sampled at %.0f kHz looks like %.0f kHz\n"
fmt_sample: .asciz "sample %d: 1 kHz gives %7.4f, 11 kHz gives %7.4f\n"
fmt_cd:     .asciz "to keep audio up to 20 kHz, sample faster than %.0f kHz; CDs use 44.1 kHz\n"

        .text
// tidy: x in d0.  Rounding can leave a remainder such as -5e-16 where the answer is zero; show it as zero.
tidy:
        fabs    d1, d0
        ldd     d2, tiny
        fmov    d3, xzr
        fcmp    d1, d2
        fcsel   d0, d3, d0, mi
        ret

// alias: f in d0, fs in d1.  |f - k f_s| for the nearest whole k: the frequency the samples show.
alias:
        fdiv    d2, d0, d1
        fmov    d3, #0.5
        fadd    d2, d2, d3
        frintm  d2, d2                  // k, by floor
        fmul    d2, d2, d1
        fsub    d0, d0, d2
        fabs    d0, d0
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]

        ldd     d8, f_s
        lad     x19, freqs
        mov     x20, #0
.Lfreq:
        ldr     d0, [x19, x20, lsl #3]
        fmov    d1, d8
        bl      alias
        ldd     d3, kilo
        fdiv    d2, d0, d3              // what the samples show, kHz
        ldr     d0, [x19, x20, lsl #3]
        fdiv    d0, d0, d3
        fdiv    d1, d8, d3
        lad     x0, fmt_alias
        bl      printf
        add     x20, x20, #1
        cmp     x20, #7
        b.ne    .Lfreq

        mov     w19, #0                 // n
.Lsample:
        ldd     d0, two_pi
        ldd     d1, kilo                // 1 kHz
        fmul    d0, d0, d1
        scvtf   d1, w19
        fmul    d0, d0, d1
        fdiv    d0, d0, d8
        bl      sin                     // sin(2 pi 1 kHz n / f_s)
        bl      tidy
        fmov    d9, d0
        ldd     d0, two_pi
        ldd     d1, f_11k
        fmul    d0, d0, d1
        scvtf   d1, w19
        fmul    d0, d0, d1
        fdiv    d0, d0, d8
        bl      sin                     // sin(2 pi 11 kHz n / f_s)
        bl      tidy
        fmov    d1, d0
        fmov    d0, d9
        mov     w1, w19
        lad     x0, fmt_sample
        bl      printf
        add     w19, w19, #1
        cmp     w19, #6
        b.ne    .Lsample

        fmov    d0, #2.0
        ldd     d1, f_20k
        fmul    d0, d0, d1
        ldd     d1, kilo
        fdiv    d0, d0, d1              // the Nyquist rate for 20 kHz, kHz
        lad     x0, fmt_cd
        bl      printf

        mov     w0, #0
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .section .note.GNU-stack,"",%progbits
