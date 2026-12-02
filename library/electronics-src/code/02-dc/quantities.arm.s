/* Charge, current, voltage, power and energy, and how long a battery lasts.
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
electron:   .double 1.602176634e-19     // charge on one electron, in coulombs
milliamp:   .double 0.001
e15:        .double 1e15
fifth:      .double 0.2
hour:       .double 3600.0
thousand:   .double 1000.0
cell_volts: .double 3.7, 3.0
cell_mah:   .word 2000, 220
cell_loads: .word 200, 50, 10, 10, 2, 1
fmt_e:      .asciz "1 mA is %.3f x 10^15 electrons a second\n"
fmt_j:      .asciz "%.0f C lifted through %.0f V gains %.0f J\n"
fmt_w:      .asciz "5 V at 200 mA is %.2f W; for an hour that is %.0f J, or %.2f Wh\n"
fmt_cell:   .asciz "%d mAh at %.1f V holds %.2f Wh\n"
fmt_load:   .asciz "  at %d mA it lasts about %.1f h\n"

        .text
// energy_wh: capacity in mAh in d0, volts in d1.  E = Q V, with the charge in ampere-hours.
energy_wh:
        ldd     d2, thousand
        fdiv    d0, d0, d2
        fmul    d0, d0, d1
        ret

// runtime_h: capacity in mAh in d0, average current in mA in d1.  t = Q / I_avg.
runtime_h:
        fdiv    d0, d0, d1
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]     // x19 the cell, x20 the load
        str     x21, [sp, #32]          // x21 the cell's capacity in mAh

        ldd     d0, milliamp
        ldd     d1, electron
        fdiv    d0, d0, d1
        ldd     d1, e15
        fdiv    d0, d0, d1
        lad     x0, fmt_e
        bl      printf

        fmov    d0, #2.0                // coulombs
        fmov    d1, #5.0                // volts
        fmul    d2, d0, d1
        lad     x0, fmt_j
        bl      printf

        fmov    d0, #5.0
        ldd     d1, fifth
        fmul    d0, d0, d1              // watts = 5 V times 0.2 A
        ldd     d1, hour
        fmul    d1, d0, d1
        fmov    d2, d0
        lad     x0, fmt_w
        bl      printf

        mov     x19, #0
.Lcell:
        lad     x0, cell_mah
        ldr     w21, [x0, x19, lsl #2]
        scvtf   d0, w21
        lad     x0, cell_volts
        ldr     d1, [x0, x19, lsl #3]
        bl      energy_wh
        fmov    d1, d0                  // watt-hours, the second double
        lad     x0, cell_volts
        ldr     d0, [x0, x19, lsl #3]
        mov     w1, w21
        lad     x0, fmt_cell
        bl      printf
        mov     x20, #0
.Lload:
        add     x0, x19, x19, lsl #1
        add     x0, x0, x20             // index 3 cell + load
        lad     x1, cell_loads
        ldr     w1, [x1, x0, lsl #2]
        str     w1, [sp, #40]           // keep the load for printing
        scvtf   d1, w1
        scvtf   d0, w21
        bl      runtime_h               // d0 hours
        ldr     w1, [sp, #40]
        lad     x0, fmt_load
        bl      printf
        add     x20, x20, #1
        cmp     x20, #3
        b.ne    .Lload
        add     x19, x19, #1
        cmp     x19, #2
        b.ne    .Lcell

        mov     w0, #0
        ldr     x21, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .section .note.GNU-stack,"",%progbits
