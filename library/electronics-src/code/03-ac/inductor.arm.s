/* An inductor's voltage and energy, the RL current rise, and an ideal transformer.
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
l10m:       .double 10e-3
di:         .double 0.1
dt:         .double 1e-6
l100m:      .double 100e-3
cases:      .double 230.0, 12.0, 4.0    // primary volts, secondary volts, load ohms
            .double 120.0, 5.0, 1.0
kilo:       .double 1e3
mega:       .double 1e6
fmt_v:      .asciz "10 mH whose %.0f mA stops in %.0f us: v = L di/dt = %.0f V\n"
fmt_tau:    .asciz "12 V across 10 ohm and 100 mH: tau = %.0f ms, current heads for %.2f A\n"
fmt_t:      .asciz "  t = %d tau: %.4f A, storing %.2f mJ\n"
fmt_tr:     .asciz "%.0f V to %.0f V: %.2f turns to 1; %.2f A out takes %.1f mA in; the %.0f ohm load looks like %.0f ohm\n"
fmt_spk:    .asciz "an 8 ohm speaker through a %.0f:1 transformer looks like %.0f ohm\n"

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        str     x19, [sp, #16]
        str     d8, [sp, #24]           // tau

        ldd     d3, di
        ldd     d4, dt
        ldd     d1, kilo
        fmul    d0, d3, d1
        ldd     d1, mega
        fmul    d1, d4, d1
        ldd     d2, l10m
        fmul    d2, d2, d3
        fdiv    d2, d2, d4              // v = L di/dt
        lad     x0, fmt_v
        bl      printf

        ldd     d0, l100m
        fmov    d1, #10.0
        fdiv    d8, d0, d1              // tau = L / R
        ldd     d1, kilo
        fmul    d0, d8, d1
        fmov    d1, #12.0
        fmov    d2, #10.0
        fdiv    d1, d1, d2              // the final current, V / R
        lad     x0, fmt_tau
        bl      printf

        mov     w19, #1                 // n
.Lstep:
        scvtf   d0, w19
        fmul    d0, d0, d8              // t = n tau
        fneg    d0, d0
        fdiv    d0, d0, d8              // -t / tau
        bl      exp
        fmov    d1, #1.0
        fsub    d1, d1, d0
        fmov    d0, #12.0
        fmov    d2, #10.0
        fdiv    d0, d0, d2
        fmul    d0, d0, d1              // i = V / R (1 - e^(-t/tau))
        fmov    d1, #0.5
        ldd     d2, l100m
        fmul    d1, d1, d2
        fmul    d1, d1, d0
        fmul    d1, d1, d0
        ldd     d2, kilo
        fmul    d1, d1, d2              // L i^2 / 2, in mJ
        mov     w1, w19
        lad     x0, fmt_t
        bl      printf
        add     w19, w19, #1
        cmp     w19, #5
        b.le    .Lstep

        mov     x19, #0
.Lcase:
        mov     x1, #24
        lad     x0, cases
        madd    x0, x19, x1, x0         // this case's row
        ldp     d0, d1, [x0]            // V_p, V_s
        ldr     d5, [x0, #16]           // the load
        fdiv    d2, d0, d1              // n = V_p / V_s, the turns ratio N_p / N_s
        fdiv    d3, d1, d5              // i_s = V_s / load
        fdiv    d4, d3, d2
        ldd     d6, kilo
        fmul    d4, d4, d6              // i_s / n, in mA
        fmul    d6, d2, d2
        fmul    d6, d6, d5              // n^2 load, seen from the primary
        lad     x0, fmt_tr
        bl      printf
        add     x19, x19, #1
        cmp     x19, #2
        b.ne    .Lcase

        fmov    d0, #10.0               // n
        fmul    d1, d0, d0
        fmov    d2, #8.0
        fmul    d1, d1, d2
        lad     x0, fmt_spk
        bl      printf

        mov     w0, #0
        ldr     d8, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

        .section .note.GNU-stack,"",%progbits
