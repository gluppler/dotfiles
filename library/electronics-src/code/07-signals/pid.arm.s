/* PID control of three lags in a row, the plant 1/(s + 1)^3, as the graph on this page:
   P, PI and PID gains, and the Ziegler-Nichols rule.
   AArch64 Linux, in the syntax of Jon's Arm Reference.  gcc main.s -o main -lm && ./main */

        .macro  lad reg, sym            // the address of a label
        adrp    \reg, \sym
        add     \reg, \reg, #:lo12:\sym
        .endm
        .macro  ldd reg, sym            // a double stored at a label
        adrp    x16, \sym
        ldr     \reg, [x16, #:lo12:\sym]
        .endm

        .equ    STEPS, 2000

        .section .rodata
        .align 3
t_step:     .double 0.01                // DT, s
k_09:       .double 0.9
k_002:      .double 0.02
k_06:       .double 0.6
two_pi:     .double 6.283185307179586476925286766559
pi_kp:      .double 1.2                 // gains of the PI, PID and Ziegler-Nichols runs
pid_ki:     .double 0.7
zn_kp:      .double 4.8
zn_ki:      .double 2.65
zn_kd:      .double 2.18
name_p:     .asciz "P"
name_pi:    .asciz "PI"
name_pid:   .asciz "PID"
name_zn:    .asciz "Z-N"
fmt_run:    .asciz "%-3s K_p %.2f, K_i %.2f, K_d %.2f: final %.3f, peak %.3f, 90%% at %5.2f s, within 2%% after %5.2f s\n"
fmt_ess:    .asciz "    e_ss = 1 / (1 + K_p P(0)) = %.3f, and 1 - final = %.3f\n"
fmt_zn:     .asciz "Ziegler-Nichols from K_u %.0f, T_u %.3f s: K_p %.2f, K_i %.3f, K_d %.3f\n"

        .bss
        .align 3
ys:         .zero   8 * (STEPS + 1)     // the step response, at t = 0, DT, 2 DT and so on

        .text
// simulate: kp in d0, ki in d1, kd in d2.  Fills ys; calls nothing, so every value stays in a register.
simulate:
        fmov    d3, xzr                 // integral
        fmov    d4, xzr                 // the last measurement
        fmov    d5, xzr                 // x[0], x[1], x[2]: the three lags
        fmov    d6, xzr
        fmov    d7, xzr
        ldd     d16, t_step
        fmov    d17, #-10.0             // the controller's output limits
        fmov    d18, #10.0
        fmov    d19, #1.0
        lad     x1, ys
        str     xzr, [x1]               // ys[0] = 0
        mov     w2, #0                  // n
.Lstep:
        fsub    d20, d19, d7            // error = 1 - x[2]
        fmov    d21, xzr                // rate: 0 on the first step
        cbz     w2, 1f
// Differentiate the measurement, not the error: no kick when the setpoint jumps.
        fsub    d21, d7, d4
        fdiv    d21, d21, d16           // rate = (x[2] - last) / DT
1:      fmov    d4, d7                  // last = x[2]
        fmul    d22, d1, d20
        fmul    d22, d22, d16
        fadd    d22, d3, d22            // trial = integral + ki error DT
        fmul    d23, d0, d20
        fadd    d23, d23, d22
        fmul    d24, d2, d21
        fsub    d23, d23, d24           // u = kp error + trial - kd rate
        fcmp    d23, d17
        b.le    2f
        fcmp    d23, d18
        b.pl    2f
        fmov    d3, d22                 // anti-windup: integrate only while the output is not pinned
2:      fmax    d23, d23, d17
        fmin    d23, d23, d18           // u, held between the limits
        fsub    d24, d23, d5
        fmul    d24, d24, d16
        fadd    d5, d5, d24             // x[0] += (u - x[0]) DT
        fsub    d24, d5, d6
        fmul    d24, d24, d16
        fadd    d6, d6, d24             // x[1] += (x[0] - x[1]) DT
        fsub    d24, d6, d7
        fmul    d24, d24, d16
        fadd    d7, d7, d24             // x[2] += (x[1] - x[2]) DT
        add     w2, w2, #1
        str     d7, [x1, w2, uxtw #3]   // ys[n + 1]
        cmp     w2, #STEPS
        b.ne    .Lstep
        ret

// summary: name at x0, kp in d0, ki in d1, kd in d2.  Runs the loop, prints what the
// response did, and returns its final value in d0.
summary:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]
        stp     d10, d11, [sp, #40]
        mov     x19, x0
        fmov    d8, d0
        fmov    d9, d1
        fmov    d10, d2
        bl      simulate
        lad     x1, ys
        ldr     d11, [x1, #16000]       // the final value, ys[STEPS]
        ldr     d4, [x1]                // the peak
        mov     x2, #0
1:      ldr     d5, [x1, x2, lsl #3]
        fmax    d4, d4, d5
        add     x2, x2, #1
        cmp     x2, #STEPS
        b.le    1b
        ldd     d7, k_09
        fmul    d7, d7, d11             // 90% of the final value
        fmov    d5, xzr                 // the rise time
        mov     x2, #0
2:      ldr     d6, [x1, x2, lsl #3]
        fcmp    d6, d7
        b.ge    3f                      // the first sample at 90% or more
        add     x2, x2, #1
        cmp     x2, #STEPS
        b.le    2b
        b       4f
3:      scvtf   d5, x2
        ldd     d6, t_step
        fmul    d5, d5, d6
4:      ldd     d7, k_002
        fmul    d7, d7, d11             // 2% of the final value
        fmov    d6, xzr                 // the settling time
        mov     x2, #STEPS
5:      ldr     d16, [x1, x2, lsl #3]
        fsub    d16, d16, d11
        fabs    d16, d16
        fcmp    d16, d7
        b.gt    6f                      // the last sample more than 2% away
        subs    x2, x2, #1
        b.pl    5b
        b       7f
6:      scvtf   d6, x2
        ldd     d16, t_step
        fmul    d6, d6, d16
7:      fmov    d3, d11
        fmov    d2, d10
        fmov    d1, d9
        fmov    d0, d8
        mov     x1, x19
        lad     x0, fmt_run
        bl      printf
        fmov    d0, d11
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-16]!
        mov     x29, sp

        lad     x0, name_p
        fmov    d0, #2.0
        fmov    d1, xzr
        fmov    d2, xzr
        bl      summary
        fmov    d3, #1.0
        fsub    d1, d3, d0              // 1 - final
        fmov    d2, #2.0
        fadd    d2, d3, d2              // 1 + K_p P(0)
        fdiv    d0, d3, d2
        lad     x0, fmt_ess
        bl      printf
        lad     x0, name_pi
        ldd     d0, pi_kp
        fmov    d1, #0.5
        fmov    d2, xzr
        bl      summary
        lad     x0, name_pid
        fmov    d0, #3.0
        ldd     d1, pid_ki
        fmov    d2, #2.5
        bl      summary

        fmov    d0, #3.0
        fsqrt   d0, d0
        ldd     d1, two_pi
        fdiv    d1, d1, d0              // T_u = 2 pi / sqrt 3
        ldd     d2, k_06
        fmov    d0, #8.0                // K_u
        fmul    d2, d2, d0              // K_p = 0.6 K_u
        fmov    d3, #2.0
        fdiv    d3, d1, d3              // T_i = T_u / 2
        fdiv    d3, d2, d3              // K_i = K_p / T_i
        fmov    d4, #8.0
        fdiv    d4, d1, d4              // T_d = T_u / 8
        fmul    d4, d2, d4              // K_d = K_p T_d
        lad     x0, fmt_zn
        bl      printf
        lad     x0, name_zn
        ldd     d0, zn_kp
        ldd     d1, zn_ki
        ldd     d2, zn_kd
        bl      summary

        mov     w0, #0
        ldp     x29, x30, [sp], #16
        ret

        .section .note.GNU-stack,"",%progbits
