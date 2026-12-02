/* The diode equation, an LED's series resistor, and a rectifier's ripple.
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
boltzmann:  .double 1.380649e-23
charge:     .double 1.602176634e-19
zero_c:     .double 273.15              // 0 C in kelvin
c85:        .double 85.0
i_s:        .double 2.52e-9             // a small-signal silicon diode
n_ideal:    .double 1.752
fifty:      .double 50.0
sixty:      .double 60.0
volts:      .double 0.4, 0.5, 0.6, 0.7
amps:       .double 0.1e-3, 1e-3, 10e-3
leds:       .double 5.0, 2.0, 10e-3     // supply, forward voltage, current
            .double 3.3, 2.0, 5e-3
            .double 3.3, 3.0, 10e-3
caps:       .double 2200e-6, 4700e-6, 10000e-6
kilo:       .double 1e3
mega:       .double 1e6
e12:        .word 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82   // standard values in each decade
fmt_vt:     .asciz "V_T: %.2f mV at 25 C, %.2f mV at 85 C\n"
fmt_fwd:    .asciz "  %.1f V forward: %9.4f mA\n"
fmt_need:   .asciz "  %4.1f mA needs %.4f V\n"
fmt_ln10:   .asciz "  each tenfold current adds n V_T ln 10 = %.1f mV\n"
fmt_led:    .asciz "LED at %.1f V from %.1f V for %.0f mA: %.0f ohm, use %.0f ohm for %.2f mA, %.1f mW in it\n"
fmt_rip:    .asciz "full-wave at 50 Hz, 1 A load, %.0f uF: ripple %.2f V\n"
fmt_cap:    .asciz "for 1 V of ripple at 0.5 A and 60 Hz: C = %.0f uF\n"

        .text
// thermal_voltage: degrees Celsius in d0.  V_T = k T / q.
thermal_voltage:
        ldd     d1, zero_c
        fadd    d0, d0, d1
        ldd     d1, boltzmann
        fmul    d0, d1, d0
        ldd     d1, charge
        fdiv    d0, d0, d1
        ret

// diode_current: v in d0, I_S in d1, n in d2, V_T in d3.  I = I_S (e^(V / (n V_T)) - 1).
diode_current:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        str     d8, [sp, #16]
        fmov    d8, d1
        fmul    d2, d2, d3
        fdiv    d0, d0, d2
        bl      exp
        fmov    d1, #1.0
        fsub    d0, d0, d1
        fmul    d0, d8, d0
        ldr     d8, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

// diode_voltage: i in d0, I_S in d1, n in d2, V_T in d3.  The diode equation solved for V.
diode_voltage:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        str     d8, [sp, #16]
        fmul    d8, d2, d3              // n V_T
        fdiv    d0, d0, d1
        fmov    d1, #1.0
        fadd    d0, d0, d1
        bl      log
        fmul    d0, d8, d0
        ldr     d8, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

// standard_above: r in d0.  The smallest E12 value at least r, so the current comes out no larger.
standard_above:
        fmov    d1, #1.0                // the decade
        fmov    d3, #10.0
1:      fmul    d2, d1, d3
        fcmp    d2, d0
        b.gt    2f                      // while decade * 10 <= r
        fmov    d1, d2
        b       1b
2:      lad     x0, e12
        mov     x1, #0
3:      ldr     w2, [x0, x1, lsl #2]
        scvtf   d2, w2
        fmul    d2, d2, d1
        fdiv    d2, d2, d3              // E12[k] decade / 10
        fcmp    d2, d0
        b.ge    4f
        add     x1, x1, #1
        cmp     x1, #12
        b.ne    3b
        fmul    d2, d3, d1              // 10 decade
4:      fmov    d0, d2
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]       // V_T, the resistor's voltage
        stp     d10, d11, [sp, #48]     // R, the E12 value

        fmov    d0, #25.0
        bl      thermal_voltage
        fmov    d8, d0
        ldd     d0, c85
        bl      thermal_voltage
        ldd     d2, kilo
        fmul    d1, d0, d2
        fmul    d0, d8, d2
        lad     x0, fmt_vt
        bl      printf

        mov     x19, #0
.Lfwd:
        lad     x0, volts
        ldr     d0, [x0, x19, lsl #3]
        ldd     d1, i_s
        ldd     d2, n_ideal
        fmov    d3, d8
        bl      diode_current
        ldd     d1, kilo
        fmul    d1, d0, d1
        lad     x0, volts
        ldr     d0, [x0, x19, lsl #3]
        lad     x0, fmt_fwd
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lfwd

        mov     x19, #0
.Lneed:
        lad     x0, amps
        ldr     d0, [x0, x19, lsl #3]
        ldd     d1, i_s
        ldd     d2, n_ideal
        fmov    d3, d8
        bl      diode_voltage
        fmov    d1, d0
        lad     x0, amps
        ldr     d0, [x0, x19, lsl #3]
        ldd     d2, kilo
        fmul    d0, d0, d2
        lad     x0, fmt_need
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lneed

        fmov    d0, #10.0
        bl      log
        ldd     d1, n_ideal
        fmul    d1, d1, d8
        fmul    d1, d1, d0
        ldd     d2, kilo
        fmul    d0, d1, d2              // n V_T ln 10, in mV
        lad     x0, fmt_ln10
        bl      printf

        mov     x19, #0
.Lled:
        mov     x1, #24
        lad     x0, leds
        madd    x20, x19, x1, x0        // this LED's row
        ldp     d0, d1, [x20]
        fsub    d9, d0, d1              // the resistor's voltage, supply - V_F
        ldr     d2, [x20, #16]
        fdiv    d10, d9, d2             // R = (supply - V_F) / I
        fmov    d0, d10
        bl      standard_above
        fmov    d11, d0                 // the E12 value to use
        ldd     d7, kilo
        fdiv    d5, d9, d11
        fmul    d5, d5, d7              // the current it gives, in mA
        fmul    d6, d9, d9
        fdiv    d6, d6, d11
        fmul    d6, d6, d7              // the power in the resistor, in mW
        fmov    d4, d11
        fmov    d3, d10
        ldr     d2, [x20, #16]
        fmul    d2, d2, d7
        ldp     d1, d0, [x20]
        lad     x0, fmt_led
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lled

        mov     x19, #0
.Lripple:
        lad     x0, caps
        ldr     d2, [x0, x19, lsl #3]
        fmov    d1, #2.0
        ldd     d3, fifty
        fmul    d1, d1, d3
        fmul    d1, d1, d2
        fmov    d3, #1.0
        fdiv    d1, d3, d1              // ripple = I / (2 f C), with I = 1 A
        ldd     d3, mega
        fmul    d0, d2, d3
        lad     x0, fmt_rip
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lripple

        fmov    d1, #2.0
        ldd     d2, sixty
        fmul    d1, d1, d2
        fmov    d2, #1.0
        fmul    d1, d1, d2
        fmov    d0, #0.5
        fdiv    d0, d0, d1              // C = I / (2 f ripple)
        ldd     d2, mega
        fmul    d0, d0, d2
        lad     x0, fmt_cap
        bl      printf

        mov     w0, #0
        ldp     d10, d11, [sp, #48]
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
