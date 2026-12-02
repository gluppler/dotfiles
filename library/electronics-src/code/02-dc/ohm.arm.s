/* Ohm's law, the power a resistor turns into heat, and the resistance of a conductor.
   AArch64 Linux, in the syntax of Jon's Arm Reference.  gcc main.s -o main -lm && ./main */

        .section .rodata
        .align 3
cases:  .double 5.0, 220.0, 0.25            // volts, ohms, power rating of the part in watts
        .double 3.3, 1000.0, 0.125
        .double 12.0, 4.7, 0.25
thousand:   .double 1e3
pi:         .double 3.14159265358979323846
rho_copper: .double 1.68e-8                 // resistivity of copper, ohm metres
radius:     .double 0.1e-3
area0:      .double 0.5e-6
width:      .double 0.25e-3
thick:      .double 35e-6
length01:   .double 0.1
fine:       .asciz "fine"
too_much:   .asciz "too much"
fmt_case:   .asciz "%.1f V across %.1f ohm: %.2f mA, G %.3f mS, %.1f mW, %s for a %.3f W part\n"
fmt_power:  .asciz "%.1f A in %.0f ohm: V I %.3f W, I^2 R %.3f W, V^2 / R %.3f W\n"
fmt_wire:   .asciz "%s: %.1f mohm\n"
name0:      .asciz "1 m of 0.5 mm^2 wire"
name1:      .asciz "1 m of 0.2 mm diameter wire"
name2:      .asciz "10 cm trace, 0.25 mm wide and 35 um thick"

        .section .data.rel.ro
        .align 3
names:  .xword name0, name1, name2

        .text
// ohm: volts in d0, ohms in d1.
// Returns the current in d0, the conductance in d1 and the power in d2.
ohm:
        fmov    d2, d0                  // volts
        fdiv    d0, d0, d1              // amps = volts / ohms
        fmov    d3, #1.0
        fdiv    d1, d3, d1              // siemens = 1 / ohms
        fmul    d2, d2, d0              // watts = volts * amps
        ret

// conductor: rho in d0, length in d1, area in d2.  R = rho L / A, returned in d0.
conductor:
        fmul    d0, d0, d1
        fdiv    d0, d0, d2
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]     // x19 walks the table, x20 counts
        // [sp, 32] to [sp, 55]: the three areas

        adrp    x19, cases
        add     x19, x19, #:lo12:cases
        mov     x20, #3
.Lcase:
        ldp     d0, d1, [x19]           // volts, ohms
        bl      ohm                     // d0 amps, d1 siemens, d2 watts
        adrp    x0, thousand
        ldr     d7, [x0, #:lo12:thousand]
        ldr     d5, [x19, #16]          // rating
        adrp    x1, fine
        add     x1, x1, #:lo12:fine
        adrp    x2, too_much
        add     x2, x2, #:lo12:too_much
        fcmp    d2, d5                  // watts < rating: fine, else too much
        csel    x1, x1, x2, mi
        fmul    d4, d2, d7              // watts * 1e3
        fmul    d3, d1, d7              // siemens * 1e3
        fmul    d2, d0, d7              // amps * 1e3
        ldp     d0, d1, [x19]
        adrp    x0, fmt_case
        add     x0, x0, #:lo12:fmt_case
        bl      printf
        add     x19, x19, #24
        subs    x20, x20, #1
        b.ne    .Lcase

        fmov    d0, #0.5                // amps
        fmov    d1, #10.0               // ohms
        fmul    d5, d0, d1              // volts = amps * ohms
        fmul    d2, d5, d0              // V I
        fmul    d3, d0, d0
        fmul    d3, d3, d1              // I^2 R
        fmul    d4, d5, d5
        fdiv    d4, d4, d1              // V^2 / R
        adrp    x0, fmt_power
        add     x0, x0, #:lo12:fmt_power
        bl      printf

        adrp    x0, area0
        ldr     d0, [x0, #:lo12:area0]
        str     d0, [sp, #32]           // 0.5 mm^2
        adrp    x0, pi
        ldr     d0, [x0, #:lo12:pi]
        adrp    x0, radius
        ldr     d1, [x0, #:lo12:radius]
        fmul    d0, d0, d1
        fmul    d0, d0, d1
        str     d0, [sp, #40]           // pi r^2
        adrp    x0, width
        ldr     d0, [x0, #:lo12:width]
        adrp    x0, thick
        ldr     d1, [x0, #:lo12:thick]
        fmul    d0, d0, d1
        str     d0, [sp, #48]           // width times thickness

        mov     x19, #0
.Lwire:
        adrp    x0, rho_copper
        ldr     d0, [x0, #:lo12:rho_copper]
        fmov    d1, #1.0                // 1 m for the wires
        cmp     x19, #2
        b.ne    1f
        adrp    x0, length01
        ldr     d1, [x0, #:lo12:length01] // 10 cm for the trace
1:      add     x0, sp, #32
        ldr     d2, [x0, x19, lsl #3]
        bl      conductor
        adrp    x0, thousand
        ldr     d1, [x0, #:lo12:thousand]
        fmul    d0, d0, d1
        adrp    x0, names
        add     x0, x0, #:lo12:names
        ldr     x1, [x0, x19, lsl #3]
        adrp    x0, fmt_wire
        add     x0, x0, #:lo12:fmt_wire
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lwire

        mov     w0, #0
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
