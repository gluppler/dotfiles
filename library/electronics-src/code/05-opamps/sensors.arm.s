/* A photodiode's transimpedance amplifier, and an instrumentation amplifier reading a load cell.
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
r_f:        .double 1e6
rail:       .double 3.3
ad620:      .double 49.4e3              // the AD620's gain resistor constant
r_g:        .double 499.0
sensitivity: .double 2e-3               // a 2 mV/V load cell
currents:   .double 10e-9, 100e-9, 1e-6, 5e-6
rgs:        .double 49.4, 499.0, 5490.0
loads:      .double 0.0, 2.5, 10.0
kilo:       .double 1e3
giga:       .double 1e9
fmt_ok:     .asciz "photodiode %5.0f nA through 1M: %.3f V\n"
fmt_clip:   .asciz "photodiode %5.0f nA through 1M: %.3f V asked, clipped at %.1f V\n"
fmt_gain:   .asciz "AD620 with R_G %6.1f ohm: gain %6.1f\n"
fmt_cell:   .asciz "load cell at %4.1f kg: %.3f mV in, %.4f V out at gain %.1f\n"

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        str     x19, [sp, #16]

        mov     x19, #0
.Lphoto:
        lad     x0, currents
        ldr     d0, [x0, x19, lsl #3]
        ldd     d1, r_f
        fmul    d1, d0, d1              // v = I R_f
        ldd     d2, giga
        fmul    d0, d0, d2
        ldd     d2, rail
        lad     x0, fmt_ok
        lad     x1, fmt_clip
        fcmp    d1, d2
        csel    x0, x0, x1, ls          // beyond the rail it clips
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lphoto

        mov     x19, #0
.Lrg:
        lad     x0, rgs
        ldr     d0, [x0, x19, lsl #3]
        ldd     d1, ad620
        fdiv    d1, d1, d0
        fmov    d2, #1.0
        fadd    d1, d2, d1              // G = 1 + 49.4k / R_G
        lad     x0, fmt_gain
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lrg

        mov     x19, #0
.Lcell:
        lad     x0, loads
        ldr     d0, [x0, x19, lsl #3]
        ldd     d1, sensitivity
        fmov    d2, #5.0                // excitation
        fmul    d1, d1, d2
        fmul    d1, d1, d0
        fmov    d2, #10.0               // full scale, kg
        fdiv    d1, d1, d2              // the bridge's output
        ldd     d3, ad620
        ldd     d2, r_g
        fdiv    d3, d3, d2
        fmov    d2, #1.0
        fadd    d3, d2, d3              // the gain with R_G 499 ohm
        fmul    d2, d1, d3
        ldd     d4, kilo
        fmul    d1, d1, d4
        lad     x0, fmt_cell
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lcell

        mov     w0, #0
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

        .section .note.GNU-stack,"",%progbits
