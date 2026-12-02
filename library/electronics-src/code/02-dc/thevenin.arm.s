/* Thevenin and Norton equivalents, maximum power transfer, and a real source's sag.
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
r1:         .double 6e3                 // a divider, seen from across the lower resistor
r2:         .double 3e3
loads:      .double 500.0, 1e3, 2e3, 4e3, 8e3
cells:      .double 1.55, 0.15, 1.0     // open-circuit volts, internal ohms, load amps
            .double 3.0, 15.0, 0.03
thousand:   .double 1e3
hundred:    .double 100.0
v_oc:       .double 1.55
v_meas:     .double 1.40
aa:         .asciz "AA cell"
coin:       .asciz "coin cell"
fmt_th:     .asciz "12 V on 6k over 3k: V_th %.3f V, R_th %.0f ohm, I_N %.3f mA, V_oc / I_sc %.0f ohm\n"
fmt_load:   .asciz "  load %.0f ohm: %.3f V, %.3f mA, %.3f mW, %.0f%% efficient\n"
fmt_max:    .asciz "  the most power, at R_L = R_th: %.3f mW\n"
fmt_cell:   .asciz "%s: %.2f V open, %.2f ohm inside; at %.0f mA it gives %.3f V\n"
fmt_meas:   .asciz "measured %.2f V open and %.2f V at %.1f A: R_int = %.3f ohm\n"

        .section .data.rel.ro
        .align 3
names:      .xword aa, coin

        .text
// parallel: a in d0, b in d1.  Returns a b / (a + b).
parallel:
        fmul    d2, d0, d1
        fadd    d0, d0, d1
        fdiv    d0, d2, d0
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        str     x19, [sp, #16]
        // [sp, 24] V_th, [sp, 32] R_th

        fmov    d0, #12.0               // vs
        ldd     d1, r1
        ldd     d2, r2
        fmul    d0, d0, d2
        fadd    d3, d1, d2
        fdiv    d0, d0, d3              // the open-circuit voltage
        str     d0, [sp, #24]
        fmov    d0, d1
        fmov    d1, d2
        bl      parallel                // with the source zeroed, the battery becomes a wire
        str     d0, [sp, #32]
        fmov    d1, d0                  // R_th
        ldr     d0, [sp, #24]           // V_th
        fdiv    d4, d0, d1              // I_N, the short-circuit current
        ldd     d5, thousand
        fmul    d2, d4, d5
        fdiv    d3, d0, d4              // V_oc / I_sc
        lad     x0, fmt_th
        bl      printf

        mov     x19, #0
.Lload:
        lad     x0, loads
        ldr     d0, [x0, x19, lsl #3]   // R_L
        ldp     d6, d5, [sp, #24]       // V_th, R_th
        fadd    d5, d5, d0              // R_th + R_L
        fdiv    d6, d6, d5              // i
        ldd     d7, thousand
        fmul    d1, d6, d0              // i R_L
        fmul    d2, d6, d7              // i in mA
        fmul    d3, d6, d6
        fmul    d3, d3, d0
        fmul    d3, d3, d7              // i^2 R_L in mW
        fdiv    d4, d0, d5
        ldd     d7, hundred
        fmul    d4, d4, d7              // efficiency, per cent
        lad     x0, fmt_load
        bl      printf
        add     x19, x19, #1
        cmp     x19, #5
        b.ne    .Lload

        ldp     d0, d1, [sp, #24]
        fmul    d0, d0, d0
        fmov    d2, #4.0
        fmul    d1, d2, d1
        fdiv    d0, d0, d1
        ldd     d2, thousand
        fmul    d0, d0, d2              // V_th^2 / (4 R_th)
        lad     x0, fmt_max
        bl      printf

        mov     x19, #0
.Lcell:
        mov     x1, #24
        lad     x0, cells
        madd    x2, x19, x1, x0         // this cell's row
        ldp     d0, d1, [x2]            // volts open, ohms inside
        ldr     d5, [x2, #16]           // load amps
        ldd     d6, thousand
        fmul    d2, d5, d6              // load in mA
        fmul    d4, d5, d1
        fsub    d3, d0, d4              // V - I R
        lad     x0, names
        ldr     x1, [x0, x19, lsl #3]
        lad     x0, fmt_cell
        bl      printf
        add     x19, x19, #1
        cmp     x19, #2
        b.ne    .Lcell

        ldd     d0, v_oc
        ldd     d1, v_meas
        fmov    d2, #1.0                // amps
        fsub    d3, d0, d1
        fdiv    d3, d3, d2
        lad     x0, fmt_meas
        bl      printf

        mov     w0, #0
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .section .note.GNU-stack,"",%progbits
