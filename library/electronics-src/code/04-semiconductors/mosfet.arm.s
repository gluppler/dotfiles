/* A MOSFET's drain current in its regions, its loss as a switch, and CMOS switching power.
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
gates:      .double 1.0, 2.5, 3.3
drains:     .double 0.2, 1.0, 3.0
switches:   .double 2.0, 0.030          // amps, ohms
            .double 5.0, 0.030
            .double 10.0, 0.025
alpha:      .double 0.1
c_sw:       .double 1e-9
chips:      .double 3.3, 100e6          // volts, hertz
            .double 1.8, 100e6
            .double 1.8, 50e6
            .double 1.0, 1e9
kilo:       .double 1e3
mega:       .double 1e6
off:        .asciz "off"
triode:     .asciz "triode"
saturation: .asciz "saturation"
fmt_i:      .asciz "v_GS %.1f V, v_DS %.1f V: %.3f A, %s\n"
fmt_r:      .asciz "  near v_DS = 0 it is a resistor of 1 / (k (v_GS - V_th)) = %.3f ohm\n"
fmt_sw:     .asciz "%.0f A through %.0f mohm: %.3f W\n"
fmt_cmos:   .asciz "CMOS, alpha %.1f, 1 nF switched, %.1f V at %.0f MHz: %.1f mW\n"

        .section .data.rel.ro
        .align 3
regions:    .xword off, triode, saturation

        .text
// drain_current: k in d0, V_th in d1, v_GS in d2, v_DS in d3.  The square-law model.
// Returns the current in d0 and the region in w0: 0 off, 1 triode, 2 saturation.
drain_current:
        fsub    d2, d2, d1              // vov = v_GS - V_th, the overdrive above threshold
        fcmp    d2, #0.0
        b.gt    1f
        mov     w0, #0                  // off
        movi    d0, #0
        ret
1:      fmov    d4, #0.5
        fcmp    d3, d2
        b.ge    2f
        mov     w0, #1                  // triode: k (vov v_DS - v_DS^2 / 2)
        fmul    d2, d2, d3
        fmul    d4, d4, d3
        fmul    d4, d4, d3
        fsub    d2, d2, d4
        fmul    d0, d0, d2
        ret
2:      mov     w0, #2                  // saturation: k vov^2 / 2
        fmul    d4, d4, d0
        fmul    d4, d4, d2
        fmul    d0, d4, d2
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]     // gate, drain

        mov     x19, #0
.Lgate:
        mov     x20, #0
.Ldrain:
        lad     x0, gates
        ldr     d2, [x0, x19, lsl #3]
        lad     x0, drains
        ldr     d3, [x0, x20, lsl #3]
        fmov    d0, #2.0                // k, A/V^2
        fmov    d1, #1.5                // V_th
        bl      drain_current
        fmov    d2, d0
        lad     x1, regions
        ldr     x1, [x1, w0, uxtw #3]
        lad     x0, gates
        ldr     d0, [x0, x19, lsl #3]
        lad     x0, drains
        ldr     d1, [x0, x20, lsl #3]
        lad     x0, fmt_i
        bl      printf
        add     x20, x20, #1
        cmp     x20, #3
        b.ne    .Ldrain
        lad     x0, gates
        ldr     d1, [x0, x19, lsl #3]
        fmov    d2, #1.5
        fcmp    d1, d2
        b.le    1f                      // only above threshold
        fsub    d1, d1, d2
        fmov    d2, #2.0
        fmul    d1, d2, d1
        fmov    d0, #1.0
        fdiv    d0, d0, d1              // 1 / (k (v_GS - V_th))
        lad     x0, fmt_r
        bl      printf
1:      add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lgate

        mov     x19, #0
.Lswitch:
        lad     x0, switches
        add     x0, x0, x19, lsl #4
        ldp     d0, d1, [x0]            // I, R_DS(on)
        fmul    d2, d0, d0
        fmul    d2, d2, d1              // I^2 R
        ldd     d3, kilo
        fmul    d1, d1, d3
        lad     x0, fmt_sw
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lswitch

        mov     x19, #0
.Lchip:
        lad     x0, chips
        add     x0, x0, x19, lsl #4
        ldp     d1, d2, [x0]            // V, f
        ldd     d0, alpha
        ldd     d3, c_sw
        fmul    d3, d0, d3
        fmul    d3, d3, d1
        fmul    d3, d3, d1
        fmul    d3, d3, d2
        ldd     d4, kilo
        fmul    d3, d3, d4              // alpha C V^2 f, in mW
        ldd     d4, mega
        fdiv    d2, d2, d4
        lad     x0, fmt_cmos
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lchip

        mov     w0, #0
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

        .section .note.GNU-stack,"",%progbits
