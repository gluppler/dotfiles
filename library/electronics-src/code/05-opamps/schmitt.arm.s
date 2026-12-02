/* Schmitt trigger thresholds, and a noisy signal through a plain comparator and a Schmitt trigger.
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
r1:         .double 10e3
r2:         .double 100e3
slope:      .double 0.02                // volts a sample
two31:      .double 2147483648.0
fmt_th:     .asciz "R1 10k, R2 100k, output +-%.0f V: thresholds +-%.2f V, hysteresis %.2f V\n"
fmt_plain:  .asciz "plain comparator: %d switches\n"
fmt_sch:    .asciz "Schmitt trigger: %d switches, at samples "
fmt_first:  .asciz "%d"
fmt_next:   .asciz ", %d"
fmt_nl:     .asciz "\n"

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-128]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]
        str     d8, [sp, #48]           // V_t, kept across the first printf
        // [sp, #64] when[16], the samples where the Schmitt trigger switched

        ldd     d0, r1
        ldd     d1, r2
        fdiv    d1, d0, d1
        fmov    d0, #12.0               // V_sat
        fmul    d1, d1, d0              // V_t = R1 / R2 V_sat
        fmov    d8, d1
        fmov    d2, #2.0
        fmul    d2, d2, d1
        lad     x0, fmt_th
        bl      printf

        fmov    d18, d8                 // V_t
        mov     x19, #1                 // the generator's seed
        fmov    d19, #12.0              // V_sat
        fmov    d21, #-12.0
        fmov    d16, d21                // the plain comparator's output
        fmov    d17, d21                // the Schmitt trigger's
        fneg    d20, d18                // -V_t
        mov     w20, #0                 // the plain comparator's switches
        mov     w21, #0                 // the Schmitt trigger's
        mov     w22, #0                 // k
        mov     x5, #0x4e6d
        movk    x5, #0x41c6, lsl #16    // 1103515245
        mov     x6, #12345
        mov     w7, #400
        ldd     d22, slope
        ldd     d23, two31
.Lsample:
        // Two periods of a triangle from -2 V to +2 V ...
        udiv    w2, w22, w7
        msub    w2, w2, w7, w22         // the phase, k mod 400
        scvtf   d0, w2
        fmul    d0, d0, d22
        cmp     w2, #200
        b.ge    1f
        fmov    d1, #-2.0
        fadd    d1, d1, d0              // rising: -2 + 0.02 phase
        b       2f
1:      fmov    d1, #6.0
        fsub    d1, d1, d0              // falling: 6 - 0.02 phase
        // ... plus repeatable noise of up to 0.5 V each way, from a linear congruential generator.
2:      madd    x19, x19, x5, x6
        and     x19, x19, #0x7fffffff   // mod 2^31
        scvtf   d0, x19
        fdiv    d0, d0, d23
        fmov    d2, #0.5
        fsub    d0, d0, d2
        fmov    d2, #1.0
        fmul    d0, d0, d2
        fadd    d1, d1, d0              // v
        fcmp    d1, #0.0
        fcsel   d2, d19, d21, gt        // the plain comparator follows the sign of v
        fcmp    d2, d16
        b.eq    3f
        fmov    d16, d2
        add     w20, w20, #1
3:      fcmp    d17, #0.0               // the Schmitt trigger: low and above V_t, or high and below -V_t
        b.ge    4f
        fcmp    d1, d18
        b.gt    5f
        b       6f
4:      b.le    6f
        fcmp    d1, d20
        b.pl    6f
5:      fneg    d17, d17                // it switches
        cmp     w21, #16
        b.ge    7f
        add     x3, sp, #64
        str     w22, [x3, w21, uxtw #2]
7:      add     w21, w21, #1
6:      add     w22, w22, #1
        cmp     w22, #800
        b.ne    .Lsample

        mov     w1, w20
        lad     x0, fmt_plain
        bl      printf
        mov     w1, w21
        lad     x0, fmt_sch
        bl      printf
        mov     w20, #16
        cmp     w21, #16
        csel    w20, w21, w20, lt       // how many were kept
        mov     w22, #0
.Lwhen:
        cmp     w22, w20
        b.ge    8f
        add     x3, sp, #64
        ldr     w1, [x3, w22, uxtw #2]
        lad     x0, fmt_first
        lad     x2, fmt_next
        cmp     w22, #0
        csel    x0, x0, x2, eq          // no comma before the first
        bl      printf
        add     w22, w22, #1
        b       .Lwhen
8:      lad     x0, fmt_nl
        bl      printf

        mov     w0, #0
        ldr     d8, [sp, #48]
        ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #128
        ret

        .section .note.GNU-stack,"",%progbits
