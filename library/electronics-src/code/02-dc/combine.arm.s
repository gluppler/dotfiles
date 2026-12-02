/* Series and parallel resistors, and voltage and current dividers, with and without a load.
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
rs:         .double 1000.0, 2200.0, 4700.0
ra:         .double 10e3, 1e3
rb:         .double 10e3, 10e3
loads:      .double 0.0, 1e6, 220e3, 100e3
thousand:   .double 1e3
r10k:       .double 10e3
r4k7:       .double 4.7e3
r100k:      .double 100e3
v4_2:       .double 4.2
i3m:        .double 3e-3
r2k:        .double 2e3
fmt_sp:     .asciz "1k, 2.2k and 4.7k: %.0f ohm in series, %.1f ohm in parallel\n"
fmt_pp:     .asciz "10k in parallel with 1k: %.1f ohm; two 10k: %.1f ohm\n"
fmt_div:    .asciz "5 V on 10k over 4.7k: %.3f V\n"
fmt_none:   .asciz "4.2 V on 100k over 100k with no load: %.3f V\n"
fmt_load:   .asciz "4.2 V on 100k over 100k with a %.0fk load: %.3f V\n"
fmt_cur:    .asciz "%.0f mA into 1k and 2k in parallel: %.3f mA through 1k, %.3f mA through 2k\n"

        .text
// series: n resistances at x0, count in w1.  Returns their sum in d0.
series:
        movi    d0, #0
1:      ldr     d1, [x0], #8
        fadd    d0, d0, d1
        subs    w1, w1, #1
        b.ne    1b
        ret

// parallel: n resistances at x0, count in w1.  In parallel the conductances add.
parallel:
        movi    d2, #0                  // g
        fmov    d3, #1.0
1:      ldr     d1, [x0], #8
        fdiv    d1, d3, d1
        fadd    d2, d2, d1
        subs    w1, w1, #1
        b.ne    1b
        fdiv    d0, d3, d2
        ret

// divider: vin in d0, r1 in d1, r2 in d2.  V_out = V_in R2 / (R1 + R2), unloaded.
divider:
        fmul    d0, d0, d2
        fadd    d1, d1, d2
        fdiv    d0, d0, d1
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        str     x19, [sp, #16]          // x19 the load
        // [sp, 24] one saved result; [sp, 32] and [sp, 40] a pair of resistances

        lad     x0, rs
        mov     w1, #3
        bl      series
        str     d0, [sp, #24]
        lad     x0, rs
        mov     w1, #3
        bl      parallel
        fmov    d1, d0
        ldr     d0, [sp, #24]
        lad     x0, fmt_sp
        bl      printf

        lad     x0, ra
        mov     w1, #2
        bl      parallel
        str     d0, [sp, #24]
        lad     x0, rb
        mov     w1, #2
        bl      parallel
        fmov    d1, d0
        ldr     d0, [sp, #24]
        lad     x0, fmt_pp
        bl      printf

        fmov    d0, #5.0
        ldd     d1, r10k
        ldd     d2, r4k7
        bl      divider
        lad     x0, fmt_div
        bl      printf

        mov     x19, #0
.Lload:
        lad     x0, loads
        ldr     d0, [x0, x19, lsl #3]
        fcmp    d0, #0.0
        b.ne    1f
        ldd     d0, v4_2                // no load: the lower resistor alone
        ldd     d1, r100k
        ldd     d2, r100k
        bl      divider
        lad     x0, fmt_none
        bl      printf
        b       2f
1:      ldd     d1, r100k               // a load sits in parallel with the lower resistor
        stp     d1, d0, [sp, #32]
        add     x0, sp, #32
        mov     w1, #2
        bl      parallel
        fmov    d2, d0                  // bottom
        ldd     d0, v4_2
        ldd     d1, r100k
        bl      divider
        fmov    d1, d0
        lad     x0, loads
        ldr     d0, [x0, x19, lsl #3]
        ldd     d3, thousand
        fdiv    d0, d0, d3
        lad     x0, fmt_load
        bl      printf
2:      add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lload

        ldd     d3, i3m                 // i
        ldd     d4, thousand            // r1, and the scale to mA
        ldd     d5, r2k                 // r2
        fadd    d6, d4, d5              // r1 + r2
        fmul    d0, d3, d4              // i in mA
        fmul    d1, d3, d5
        fdiv    d1, d1, d6
        fmul    d1, d1, d4              // i r2 / (r1 + r2), through 1k
        fmul    d2, d3, d4
        fdiv    d2, d2, d6
        fmul    d2, d2, d4              // i r1 / (r1 + r2), through 2k
        lad     x0, fmt_cur
        bl      printf

        mov     w0, #0
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .section .note.GNU-stack,"",%progbits
