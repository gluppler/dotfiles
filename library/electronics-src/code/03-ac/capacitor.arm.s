/* Charge, current and energy in a capacitor, parallel plates, and capacitors combined.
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
eps0:       .double 8.854187817e-12     // permittivity of free space, farads per metre
cap:        .double 100e-9
super_v:    .double 2.7
slews:      .double 1e3, 1e6, 1e9
cases:      .double 1.0, 1e-4, 1e-3     // relative permittivity, area in m^2, gap in m
            .double 4.5, 1e-4, 1.6e-3
            .double 4.3, 1e-2, 0.1e-3
c10u:       .double 10e-6
c1u:        .double 1e-6
c10n:       .double 10e-9
kilo:       .double 1e3
mega:       .double 1e6
giga:       .double 1e9
tera:       .double 1e12
rate0:      .asciz "1 V/ms"
rate1:      .asciz "1 V/us"
rate2:      .asciz "1 V/ns"
name0:      .asciz "1 cm^2 in air, 1 mm apart"
name1:      .asciz "1 cm^2 pad over 1.6 mm FR-4"
name2:      .asciz "100 cm^2 of planes 0.1 mm apart"
fmt_q:      .asciz "100 nF at %.0f V: q = %.3f uC, W = %.3f uJ\n"
fmt_i:      .asciz "  changing at %s takes i = C dv/dt = %.1f mA\n"
fmt_super:  .asciz "a 1 F supercapacitor at 2.7 V holds %.3f J\n"
fmt_plate:  .asciz "%s: %.2f pF\n"
fmt_par:    .asciz "10 uF in parallel with 100 nF: %.2f uF\n"
fmt_ser:    .asciz "1 uF in series with 1 uF: %.2f uF; 100 nF in series with 10 nF: %.2f nF\n"

        .section .data.rel.ro
        .align 3
rates:      .xword rate0, rate1, rate2
names:      .xword name0, name1, name2

        .text
// plates: relative permittivity in d0, area in d1, gap in d2.  C = eps0 eps_r A / d.
plates:
        ldd     d3, eps0
        fmul    d3, d3, d0
        fmul    d3, d3, d1
        fdiv    d0, d3, d2
        ret

// series: a in d0, b in d1.  In series capacitors combine like resistors in parallel.
series:
        fmov    d2, #1.0
        fdiv    d0, d2, d0              // 1 / a
        fdiv    d1, d2, d1              // 1 / b
        fadd    d0, d0, d1
        fdiv    d0, d2, d0
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        str     x19, [sp, #16]
        // [sp, #24] one saved result

        fmov    d0, #5.0                // volts
        ldd     d3, cap
        ldd     d4, mega
        fmul    d1, d3, d0
        fmul    d1, d1, d4              // q = C V, in uC
        fmov    d2, #0.5
        fmul    d2, d2, d3
        fmul    d2, d2, d0
        fmul    d2, d2, d0
        fmul    d2, d2, d4              // W = C V^2 / 2, in uJ
        lad     x0, fmt_q
        bl      printf

        mov     x19, #0
.Lrate:
        ldd     d0, cap
        lad     x0, slews
        ldr     d1, [x0, x19, lsl #3]
        fmul    d0, d0, d1
        ldd     d1, kilo
        fmul    d0, d0, d1              // i = C dv/dt, in mA
        lad     x0, rates
        ldr     x1, [x0, x19, lsl #3]
        lad     x0, fmt_i
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lrate

        fmov    d0, #0.5
        fmov    d1, #1.0
        fmul    d0, d0, d1
        ldd     d1, super_v
        fmul    d0, d0, d1
        fmul    d0, d0, d1              // C V^2 / 2 with C = 1 F
        lad     x0, fmt_super
        bl      printf

        mov     x19, #0
.Lplate:
        mov     x1, #24
        lad     x0, cases
        madd    x0, x19, x1, x0         // this case's row
        ldp     d0, d1, [x0]
        ldr     d2, [x0, #16]
        bl      plates
        ldd     d1, tera
        fmul    d0, d0, d1              // in pF
        lad     x0, names
        ldr     x1, [x0, x19, lsl #3]
        lad     x0, fmt_plate
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lplate

        ldd     d0, c10u
        ldd     d1, cap
        fadd    d0, d0, d1              // in parallel capacitors add
        ldd     d1, mega
        fmul    d0, d0, d1
        lad     x0, fmt_par
        bl      printf

        ldd     d0, c1u
        fmov    d1, d0
        bl      series
        ldd     d1, mega
        fmul    d0, d0, d1
        str     d0, [sp, #24]
        ldd     d0, cap
        ldd     d1, c10n
        bl      series
        ldd     d1, giga
        fmul    d1, d0, d1
        ldr     d0, [sp, #24]
        lad     x0, fmt_ser
        bl      printf

        mov     w0, #0
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

        .section .note.GNU-stack,"",%progbits
