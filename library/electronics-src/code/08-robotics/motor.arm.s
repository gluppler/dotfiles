/* A brushed DC motor from its constants: no-load speed, stall torque and current, the most
   power; then speed, current, power and efficiency across the load with friction, the
   best-efficiency point, and a gearbox.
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
k_e:        .double 0.02                // k_e = k_t, in V s/rad or N m/A
i_0:        .double 0.3                 // the no-load current, 5% of stall: friction inside the motor
two_pi:     .double 6.283185307179586476925286766559
sixty:      .double 60.0
hundred:    .double 100.0
milli:      .double 0.001
eta:        .double 0.8                 // the gearbox's efficiency
fractions:  .double 0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9
fmt_free:   .asciz "no-load speed V/k_e = %.0f rad/s, %.0f rpm\n"
fmt_stall:  .asciz "stall: current V/R = %.1f A, torque k_t V/R = %.3f N m\n"
fmt_power:  .asciz "most power, at half the stall torque: tau_stall omega_0 / 4 = %.2f W\n"
fmt_fric:   .asciz "with friction, 0.3 A of the current turns nothing:\n"
fmt_head:   .asciz "  torque (N m)  speed (rpm)  current (A)  power (W)  efficiency\n"
fmt_row:    .asciz "  %12.4f  %11.0f  %11.3f  %9.3f  %9.1f%%\n"
fmt_best:   .asciz "peak efficiency %.1f%% at %.3f A; sqrt(I_0 I_stall) = %.3f A\n"
fmt_gear:   .asciz "through %d:1 gears at %.0f%%, half stall torque becomes %.3f N m at %.1f rpm\n"

// Registers through main: d8 V, d9 R, d10 k_e, d11 I_0, d12 2 pi, d13 60.
        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-80]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]
        stp     d10, d11, [sp, #40]
        stp     d12, d13, [sp, #56]

        fmov    d8, #12.0               // V
        fmov    d9, #2.0                // R, ohms
        ldd     d10, k_e
        ldd     d11, i_0
        ldd     d12, two_pi
        ldd     d13, sixty
        fdiv    d0, d8, d10             // omega_0 = V / k_e
        fmul    d1, d0, d13
        fdiv    d1, d1, d12
        lad     x0, fmt_free
        bl      printf
        fdiv    d0, d8, d9              // I_stall = V / R
        fmul    d1, d10, d8
        fdiv    d1, d1, d9              // tau_stall = k_t V / R
        lad     x0, fmt_stall
        bl      printf
        fmul    d0, d10, d8
        fdiv    d0, d0, d9
        fdiv    d1, d8, d10
        fmul    d0, d0, d1
        fmov    d1, #4.0
        fdiv    d0, d0, d1
        lad     x0, fmt_power
        bl      printf
        lad     x0, fmt_fric
        bl      printf
        lad     x0, fmt_head
        bl      printf

        mov     x19, #0
.Lload:
        fmul    d0, d10, d8
        fdiv    d0, d0, d9
        fmul    d1, d10, d11
        fsub    d0, d0, d1
        lad     x0, fractions
        ldr     d1, [x0, x19, lsl #3]
        fmul    d0, d1, d0              // tau: a fraction of the torque left at stall
        fdiv    d2, d0, d10
        fadd    d2, d2, d11             // i = tau / k_t + I_0
        fmul    d3, d2, d9
        fsub    d4, d8, d3
        fdiv    d4, d4, d10             // omega = (V - i R) / k_e
        fmul    d1, d4, d13
        fdiv    d1, d1, d12             // rpm
        fmul    d3, d0, d4              // the power out, tau omega
        fmul    d5, d8, d2              // the power in, V i
        fdiv    d4, d3, d5
        ldd     d5, hundred
        fmul    d4, d4, d5              // efficiency, %
        lad     x0, fmt_row
        bl      printf
        add     x19, x19, #1
        cmp     x19, #8
        b.ne    .Lload

        fmov    d6, xzr                 // the best efficiency
        fmov    d7, xzr                 // and its current
        ldd     d16, milli
        mov     w0, #0                  // every milliamp from I_0 to stall
1:      scvtf   d0, w0
        fmul    d0, d0, d16
        fadd    d0, d11, d0             // i
        fmul    d1, d10, d0
        fmul    d2, d10, d11
        fsub    d1, d1, d2
        fmul    d2, d0, d9
        fsub    d3, d8, d2
        fdiv    d3, d3, d10
        fmul    d1, d1, d3
        fmul    d2, d8, d0
        fdiv    d1, d1, d2              // (k i - k I_0) omega / (V i)
        fcmp    d1, d6
        fcsel   d6, d1, d6, gt
        fcsel   d7, d0, d7, gt
        add     w0, w0, #1
        mov     w1, #5700
        cmp     w0, w1
        b.le    1b
        ldd     d2, hundred
        fmul    d0, d6, d2
        fmov    d1, d7
        fdiv    d3, d8, d9
        fmul    d2, d11, d3
        fsqrt   d2, d2
        lad     x0, fmt_best
        bl      printf

        ldd     d4, eta
        ldd     d5, hundred
        fmul    d0, d4, d5
        fmul    d3, d10, d8
        fdiv    d3, d3, d9              // tau_stall
        fmov    d6, #30.0               // the gear ratio
        fmul    d1, d4, d6
        fmul    d1, d1, d3
        fmov    d7, #2.0
        fdiv    d1, d1, d7              // eta n tau_stall / 2
        fdiv    d2, d8, d10
        fdiv    d2, d2, d7
        fdiv    d2, d2, d6
        fmul    d2, d2, d13
        fdiv    d2, d2, d12             // omega_0 / 2 / n, in rpm
        mov     w1, #30
        lad     x0, fmt_gear
        bl      printf

        mov     w0, #0
        ldp     d12, d13, [sp, #56]
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #80
        ret

        .section .note.GNU-stack,"",%progbits
