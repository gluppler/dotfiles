/* An RC circuit charging and discharging, step by time constant, and the time to reach a threshold.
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
res:        .double 10e3
cap:        .double 100e-6
hundred:    .double 100.0
kilo:       .double 1e3
thresholds: .double 1.0, 2.5, 4.0
fmt_tau:    .asciz "10k and 100 uF from %.0f V: tau = %.2f s, first current %.2f mA\n"
fmt_t:      .asciz "  t = %d tau: charged to %.3f V (%.1f%%), %.3f V left discharging (%.1f%%), current %.4f mA\n"
fmt_th:     .asciz "  reaches %.1f V after %.3f s\n"

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]       // tau, V
        str     d10, [sp, #40]          // one threshold

        ldd     d0, res
        ldd     d1, cap
        fmul    d8, d0, d1              // tau = R C
        fmov    d9, #5.0                // V
        fdiv    d2, d9, d0
        ldd     d3, kilo
        fmul    d2, d2, d3              // the first current, V / R
        fmov    d1, d8
        fmov    d0, d9
        lad     x0, fmt_tau
        bl      printf

        mov     w19, #1                 // n
.Lstep:
        scvtf   d0, w19
        fmul    d0, d0, d8              // t = n tau
        fneg    d0, d0
        fdiv    d0, d0, d8
        bl      exp                     // fall = e^(-t/tau)
        fmov    d5, #1.0
        fsub    d5, d5, d0
        fmul    d5, d9, d5              // up = V (1 - fall)
        fdiv    d1, d5, d9
        ldd     d6, hundred
        fmul    d1, d1, d6              // per cent charged
        fmul    d2, d9, d0              // left while discharging
        fmul    d3, d0, d6              // per cent left
        ldd     d7, res
        fdiv    d4, d9, d7
        fmul    d4, d4, d0
        ldd     d7, kilo
        fmul    d4, d4, d7              // the current, V / R fall, in mA
        fmov    d0, d5
        mov     w1, w19
        lad     x0, fmt_t
        bl      printf
        add     w19, w19, #1
        cmp     w19, #5
        b.le    .Lstep

        mov     x19, #0
.Lth:   // Solve V (1 - e^(-t/tau)) = v_th for t.
        lad     x0, thresholds
        ldr     d10, [x0, x19, lsl #3]
        fdiv    d1, d10, d9
        fmov    d0, #1.0
        fsub    d0, d0, d1
        bl      log
        fneg    d1, d8
        fmul    d1, d1, d0              // t = -tau ln(1 - v_th / V)
        fmov    d0, d10
        lad     x0, fmt_th
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lth

        mov     w0, #0
        ldr     d10, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .section .note.GNU-stack,"",%progbits
