/* Open-loop gain, what negative feedback makes of it, and the limits set by bandwidth and slew rate.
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
hundred:    .double 100.0
open_a:     .double 100000.0
beta:       .double 0.01
gbw:        .double 1e6
diffs:      .double 1e-6, 10e-6, 100e-6, 1e-3
gains:      .double 1e3, 1e4, 1e5, 1e6
closed:     .double 1.0, 10.0, 100.0, 1000.0
slews:      .double 0.3e6, 0.6e6, 9e6, 13e6
kilo:       .double 1e3
mega:       .double 1e6
name0:      .asciz "LM358"
name1:      .asciz "MCP6002"
name2:      .asciz "NE5532"
name3:      .asciz "TL072"
fmt_open:   .asciz "open loop, inputs %4.0f uV apart: A (v+ - v-) = %5.1f V, the output reaches %4.1f V\n"
fmt_closed: .asciz "A %7.0f with beta %.2f: closed-loop gain %.3f, %.3f%% short of 1 / beta\n"
fmt_gbw:    .asciz "GBW 1 MHz at a gain of %4.0f: bandwidth %7.1f kHz\n"
fmt_slew:   .asciz "%-8s at %4.1f V/us: a %.0f V peak sine is full size up to %6.1f kHz\n"

        .section .data.rel.ro
        .align 3
names:      .xword name0, name1, name2, name3

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        str     x19, [sp, #16]

        mov     x19, #0
.Lopen:
        lad     x0, diffs
        ldr     d0, [x0, x19, lsl #3]
        ldd     d1, open_a
        fmul    d1, d1, d0              // A (v+ - v-)
        fmov    d3, #12.0               // the rail
        fcmp    d1, d3
        fcsel   d2, d1, d3, mi          // but no further than the rail
        ldd     d3, mega
        fmul    d0, d0, d3
        lad     x0, fmt_open
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lopen

        mov     x19, #0
.Lclosed:
        lad     x0, gains
        ldr     d0, [x0, x19, lsl #3]   // A
        ldd     d1, beta
        fmul    d2, d0, d1
        fmov    d3, #1.0
        fadd    d2, d3, d2
        fdiv    d2, d0, d2              // A / (1 + A beta)
        fdiv    d3, d3, d1
        fsub    d3, d3, d2
        fmul    d3, d3, d1
        ldd     d4, hundred
        fmul    d3, d3, d4              // how far short of 1 / beta, per cent
        lad     x0, fmt_closed
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lclosed

        mov     x19, #0
.Lgbw:
        lad     x0, closed
        ldr     d0, [x0, x19, lsl #3]
        ldd     d1, gbw
        fdiv    d1, d1, d0
        ldd     d2, kilo
        fdiv    d1, d1, d2              // GBW / gain, in kHz
        lad     x0, fmt_gbw
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lgbw

        mov     x19, #0
.Lslew:
        lad     x0, slews
        ldr     d3, [x0, x19, lsl #3]
        ldd     d4, mega
        fdiv    d0, d3, d4              // in V/us
        fmov    d1, #5.0                // V_p
        fmov    d4, #2.0
        ldd     d5, pi
        fmul    d4, d4, d5
        fmul    d4, d4, d1
        fdiv    d2, d3, d4
        ldd     d5, kilo
        fdiv    d2, d2, d5              // f = SR / (2 pi V_p), in kHz
        lad     x0, names
        ldr     x1, [x0, x19, lsl #3]
        lad     x0, fmt_slew
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lslew

        mov     w0, #0
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

        .section .note.GNU-stack,"",%progbits
