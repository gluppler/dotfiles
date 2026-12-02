/* A sine wave's numbers, and RMS found by averaging the square over one period.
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
v_rms:      .double 230.0
freq:       .double 50.0
phase:      .double 30.0
kilo:       .double 1e3
times:      .double 0.0, 2.5e-3, 5e-3, 10e-3
name0:      .asciz "sine"
name1:      .asciz "square"
name2:      .asciz "triangle"
fmt_mains:  .asciz "mains, %.0f V RMS at %.0f Hz: V_p %.1f V, V_pp %.1f V, omega %.2f rad/s, T %.0f ms\n"
fmt_t:      .asciz "  with a %.0f deg phase, at %.1f ms: %.1f V\n"
fmt_rms:    .asciz "RMS of a %s of peak 1: %.6f from 1000 samples, exactly %.6f\n"

        .section .data.rel.ro
        .align 3
names:      .xword name0, name1, name2

        .data
        .align 3
exact:      .double 0.0, 1.0, 0.0       // 1 / sqrt(2) and 1 / sqrt(3) are filled in

        .text
// wave: kind in w0 (0 sine, 1 square, 2 triangle), x from 0 to 1 in d0.
// One period of a wave of peak 1; returns its value in d0.
wave:
        cbnz    w0, 1f
        fmov    d1, #2.0
        ldd     d2, pi
        fmul    d1, d1, d2
        fmul    d0, d1, d0
        b       sin                     // sin(2 pi x), as a tail call
1:      fmov    d1, #0.5
        cmp     w0, #1
        b.ne    2f
        fmov    d2, #1.0
        fmov    d3, #-1.0
        fcmp    d0, d1
        fcsel   d0, d2, d3, mi          // x < 0.5: 1, else -1
        ret
2:      fmov    d2, #4.0
        fmul    d2, d2, d0              // 4 x
        fmov    d3, #1.0
        fsub    d3, d2, d3              // 4 x - 1
        fmov    d4, #3.0
        fsub    d4, d4, d2              // 3 - 4 x
        fcmp    d0, d1
        fcsel   d0, d3, d4, mi          // x < 0.5: 4 x - 1, else 3 - 4 x
        ret

// rms: kind in w0, samples in w1.  The square root of the mean of v^2, by the midpoint rule.
rms:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        str     x21, [sp, #32]
        str     d8, [sp, #40]           // the running total
        mov     w19, w0                 // kind
        mov     w20, w1                 // samples
        mov     w21, #0                 // k
        movi    d8, #0
1:      cmp     w21, w20
        b.ge    2f
        scvtf   d0, w21
        fmov    d1, #0.5
        fadd    d0, d0, d1
        scvtf   d1, w20
        fdiv    d0, d0, d1              // the middle of sample k, (k + 0.5) / samples
        mov     w0, w19
        bl      wave
        fmul    d0, d0, d0
        fadd    d8, d8, d0              // total += v^2
        add     w21, w21, #1
        b       1b
2:      scvtf   d1, w20
        fdiv    d0, d8, d1
        fsqrt   d0, d0
        ldr     d8, [sp, #40]
        ldr     x21, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        str     x19, [sp, #16]
        str     d8, [sp, #24]           // V_p

        fmov    d6, #2.0
        fsqrt   d2, d6
        ldd     d0, v_rms
        fmul    d8, d2, d0              // V_p = V_RMS sqrt(2)
        fmov    d2, d8
        fmul    d3, d6, d8              // V_pp
        ldd     d1, freq
        ldd     d4, pi
        fmul    d4, d6, d4
        fmul    d4, d4, d1              // omega = 2 pi f
        fmov    d5, #1.0
        fdiv    d5, d5, d1
        ldd     d7, kilo
        fmul    d5, d5, d7              // T = 1 / f, in ms
        lad     x0, fmt_mains
        bl      printf

        mov     x19, #0
.Ltime:
        fmov    d0, #2.0
        ldd     d1, pi
        fmul    d0, d0, d1
        ldd     d1, freq
        fmul    d0, d0, d1
        lad     x0, times
        ldr     d1, [x0, x19, lsl #3]
        fmul    d0, d0, d1
        ldd     d1, phase
        ldd     d2, pi
        fmul    d1, d1, d2
        ldd     d2, deg180
        fdiv    d1, d1, d2
        fadd    d0, d0, d1              // 2 pi f t + phase in radians
        bl      sin
        fmul    d2, d8, d0              // V_p sin(...)
        lad     x0, times
        ldr     d1, [x0, x19, lsl #3]
        ldd     d3, kilo
        fmul    d1, d1, d3
        ldd     d0, phase
        lad     x0, fmt_t
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Ltime

        lad     x0, exact
        fmov    d1, #1.0
        fmov    d0, #2.0
        fsqrt   d0, d0
        fdiv    d0, d1, d0
        str     d0, [x0]                // 1 / sqrt(2)
        fmov    d0, #3.0
        fsqrt   d0, d0
        fdiv    d0, d1, d0
        str     d0, [x0, #16]           // 1 / sqrt(3)
        mov     x19, #0                 // kind
.Lkind:
        mov     w0, w19
        mov     w1, #1000
        bl      rms
        lad     x0, exact
        ldr     d1, [x0, x19, lsl #3]
        lad     x0, names
        ldr     x1, [x0, x19, lsl #3]
        lad     x0, fmt_rms
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lkind

        mov     w0, #0
        ldr     d8, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

        .section .note.GNU-stack,"",%progbits
