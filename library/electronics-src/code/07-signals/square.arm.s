/* A square wave rebuilt from its odd harmonics, and how a fast clock's harmonics fall off.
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
two_pi:     .double 6.283185307179586476925286766559
thousand:   .double 1000.0
counts:     .word 1, 3, 10, 50
harmonics:  .word 1, 3, 5, 7, 9, 21, 99
fmt_count:  .asciz "%2d odd harmonics: %.4f mid-way along the high half, peak %.4f\n"
fmt_gibbs:  .asciz "the peak settles near 1.18, not 1: the Gibbs overshoot never goes away\n"
fmt_clock:  .asciz "a 10 MHz clock's harmonic %2d, at %4d MHz: %6.1f dB\n"

        .text
// partial: t in d0, in periods; terms in w0.
// 4/pi times the sum of sin(k w t) / k over the first `terms` odd k.
partial:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]
        stp     d10, d11, [sp, #48]
        fmov    d8, d0                  // t
        fmov    d9, xzr                 // the sum
        ldd     d11, two_pi
        mov     w19, w0                 // terms
        mov     w20, #0                 // n
1:      cmp     w20, w19
        b.ge    2f
        lsl     w0, w20, #1
        add     w0, w0, #1
        scvtf   d10, w0                 // k = 2 n + 1
        fmul    d0, d11, d10
        fmul    d0, d0, d8
        bl      sin                     // sin(2 pi k t)
        fdiv    d0, d0, d10
        fadd    d9, d9, d0
        add     w20, w20, #1
        b       1b
2:      fmov    d0, #4.0
        ldd     d1, pi
        fdiv    d0, d0, d1
        fmul    d0, d0, d9
        ldp     d10, d11, [sp, #48]
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]
        str     d8, [sp, #48]

        mov     x20, #0
.Lcount:
        lad     x0, counts
        ldr     w21, [x0, x20, lsl #2]  // how many odd harmonics
        fmov    d8, xzr                 // the peak
        mov     w22, #1                 // s: the high half of the period, in thousandths
1:      scvtf   d0, w22
        ldd     d1, thousand
        fdiv    d0, d0, d1
        mov     w0, w21
        bl      partial
        fcmp    d0, d8
        fcsel   d8, d0, d8, gt
        add     w22, w22, #1
        cmp     w22, #500
        b.ne    1b
        fmov    d0, #0.25
        mov     w0, w21
        bl      partial                 // mid-way along the high half
        fmov    d1, d8
        mov     w1, w21
        lad     x0, fmt_count
        bl      printf
        add     x20, x20, #1
        cmp     x20, #4
        b.ne    .Lcount
        lad     x0, fmt_gibbs
        bl      printf

        mov     x20, #0
.Lharmonic:
        lad     x0, harmonics
        ldr     w21, [x0, x20, lsl #2]  // k
        scvtf   d1, w21
        fmov    d0, #1.0
        fdiv    d0, d0, d1
        bl      log10
        fmov    d1, #20.0
        fmul    d0, d0, d1              // 20 log10(1 / k) dB
        mov     w0, #10
        mul     w2, w21, w0
        mov     w1, w21
        lad     x0, fmt_clock
        bl      printf
        add     x20, x20, #1
        cmp     x20, #7
        b.ne    .Lharmonic

        mov     w0, #0
        ldr     d8, [sp, #48]
        ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
