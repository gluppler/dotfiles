/* Real, reactive and apparent power in a load with a phase angle, and correcting its power factor.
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
volts:      .double 230.0
freq:       .double 50.0
z_re:       .double 40.0                // a motor-like load, resistive and inductive
z_im:       .double 30.0
mega:       .double 1e6
angles:     .double 0.0, 90.0, 45.0
name0:      .asciz "a resistor"
name1:      .asciz "an ideal inductor"
name2:      .asciz "equal R and X"
fmt_load:   .asciz "%.0f V RMS across %.0f + %.0fj ohm: %.2f A, current lags by %.2f deg\n"
fmt_pqs:    .asciz "  P %.1f W, Q %.1f var, S %.1f VA, power factor %.3f\n"
fmt_cap:    .asciz "  %.1f uF across it supplies the %.1f var; the line current falls to %.2f A\n"
fmt_pf:     .asciz "  %s: power factor %.3f\n"

        .section .data.rel.ro
        .align 3
names:      .xword name0, name1, name2

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]       // i, phi
        stp     d10, d11, [sp, #40]     // P, Q
        str     d12, [sp, #56]          // V

        ldd     d12, volts
        ldd     d0, z_re
        ldd     d1, z_im
        bl      hypot                   // |Z|
        fdiv    d8, d12, d0             // i = V / |Z|
        ldd     d0, z_im
        ldd     d1, z_re
        bl      atan2
        fmov    d9, d0                  // phi
        bl      cos
        fmul    d1, d12, d8
        fmul    d10, d1, d0             // P = V I cos phi
        fmov    d0, d9
        bl      sin
        fmul    d1, d12, d8
        fmul    d11, d1, d0             // Q = V I sin phi

        ldd     d1, deg180
        fmul    d4, d9, d1
        ldd     d1, pi
        fdiv    d4, d4, d1
        fmov    d3, d8
        ldd     d2, z_im
        ldd     d1, z_re
        fmov    d0, d12
        lad     x0, fmt_load
        bl      printf

        fmov    d0, d10
        fmov    d1, d11
        fmul    d2, d12, d8             // S = V I
        fdiv    d3, d0, d2              // power factor P / S
        lad     x0, fmt_pqs
        bl      printf

        fmov    d0, #2.0
        ldd     d1, pi
        fmul    d0, d0, d1
        ldd     d1, freq
        fmul    d0, d0, d1
        fmul    d0, d0, d12
        fmul    d0, d0, d12
        fdiv    d0, d11, d0             // a capacitor whose reactive power cancels Q
        ldd     d1, mega
        fmul    d0, d0, d1
        fmov    d1, d11
        fdiv    d2, d10, d12            // the line current once only P is drawn
        lad     x0, fmt_cap
        bl      printf

        mov     x19, #0
.Lpf:
        lad     x0, angles
        ldr     d0, [x0, x19, lsl #3]
        ldd     d1, pi
        fmul    d0, d0, d1
        ldd     d1, deg180
        fdiv    d0, d0, d1
        bl      cos
        lad     x0, names
        ldr     x1, [x0, x19, lsl #3]
        lad     x0, fmt_pf
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lpf

        mov     w0, #0
        ldr     d12, [sp, #56]
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
