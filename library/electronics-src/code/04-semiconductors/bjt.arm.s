/* A bipolar transistor's currents, a saturated switch, and the gain of a common-emitter stage.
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
vt:         .double 0.02585             // thermal voltage near 27 C
beta:       .double 150.0
i_b0:       .double 20e-6
v_in:       .double 3.3
v_be:       .double 0.7
r_c:        .double 150.0
v_sat:      .double 0.1                 // a saturated transistor
hundred:    .double 100.0
currents:   .double 0.1e-3, 1e-3, 5e-3
kilo:       .double 1e3
mega:       .double 1e6
fmt_beta:   .asciz "beta %.0f and I_B %.0f uA: I_C %.2f mA, I_E %.2f mA, I_C / I_E %.4f\n"
fmt_sw:     .asciz "switch: I_B %.2f mA, I_C %.2f mA, forced gain %.1f; at beta 100 it needs only %.3f mA\n"
fmt_rb:     .asciz "  for a forced gain of 10, R_B at most %.0f ohm\n"
fmt_gm:     .asciz "I_C %.1f mA: g_m %7.2f mS, R_C %6.0f ohm, A_v %.1f\n"
fmt_end:    .asciz "  the gain is the voltage across R_C over V_T, whatever the current\n"

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]       // the base resistor's voltage, and I_C

        ldd     d0, beta
        ldd     d5, i_b0
        fmul    d6, d0, d5              // I_C = beta I_B
        fadd    d7, d6, d5              // I_E = I_C + I_B
        ldd     d16, kilo
        ldd     d1, mega
        fmul    d1, d5, d1
        fmul    d2, d6, d16
        fmul    d3, d7, d16
        fdiv    d4, d6, d7              // alpha = I_C / I_E
        lad     x0, fmt_beta
        bl      printf

// The page's switch: a 3.3 V pin through 1k drives the base; the collector feeds a red LED from 5 V.
        ldd     d8, v_in
        ldd     d0, v_be
        fsub    d8, d8, d0              // across R_B
        ldd     d16, kilo
        fdiv    d4, d8, d16             // I_B, through 1k
        fmov    d9, #5.0
        fmov    d0, #2.0
        fsub    d9, d9, d0
        ldd     d0, v_sat
        fsub    d9, d9, d0
        ldd     d0, r_c
        fdiv    d9, d9, d0              // I_C
        fmul    d0, d4, d16
        fmul    d1, d9, d16
        fdiv    d2, d9, d4              // the forced gain, I_C / I_B
        ldd     d3, hundred
        fdiv    d3, d9, d3
        fmul    d3, d3, d16             // the base current at beta 100
        lad     x0, fmt_sw
        bl      printf
        fmov    d1, #10.0
        fdiv    d1, d9, d1
        fdiv    d0, d8, d1              // R_B for I_B = I_C / 10
        lad     x0, fmt_rb
        bl      printf

        mov     x19, #0
.Lstage:
        lad     x0, currents
        ldr     d0, [x0, x19, lsl #3]   // I_C
        ldd     d1, vt
        fdiv    d1, d0, d1              // g_m = I_C / V_T
        fmov    d2, #2.5
        fdiv    d2, d2, d0              // R_C drops half the supply at the operating point
        fneg    d3, d1
        fmul    d3, d3, d2              // A_v = -g_m R_C
        ldd     d16, kilo
        fmul    d1, d1, d16
        fmul    d0, d0, d16
        lad     x0, fmt_gm
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lstage
        lad     x0, fmt_end
        bl      printf

        mov     w0, #0
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .section .note.GNU-stack,"",%progbits
