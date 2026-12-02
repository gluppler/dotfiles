/* Tilt from an IMU at 100 Hz: an accelerometer alone, a gyro alone, and the two fused by a
   complementary filter, on simulated readings with noise and a gyro bias.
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
dt:         .double 0.01                // s
alpha:      .double 0.98                // the filter weight
pi:         .double 3.14159265358979323846
k_180:      .double 180.0
two31:      .double 2147483648.0
k_50:       .double 50.0
k_005:      .double 0.05
k_1001:     .double 1001.0
fmt_head:   .asciz "   t  actual  accel   gyro  fused  (degrees)\n"
fmt_row:    .asciz "%4.1f %7.2f %6.2f %6.2f %6.2f\n"
fmt_end:    .asciz "accelerometer alone: %.2f degrees RMS off; gyro alone: drifted %.2f degrees; fused: %.2f degrees RMS off\n"
fmt_tau:    .asciz "tau = alpha dt / (1 - alpha) = %.3f s\n"

        .data
        .align 3
seed:       .xword 11

        .text
// uniform: the next number from the generator, in [0, 1), in d0.
uniform:
        lad     x1, seed
        ldr     x0, [x1]
        mov     x2, #0x4e6d
        movk    x2, #0x41c6, lsl #16    // 1103515245
        mov     x3, #12345
        madd    x0, x0, x2, x3
        and     x0, x0, #0x7fffffff     // mod 2^31
        str     x0, [x1]
        ucvtf   d0, x0
        ldd     d1, two31
        fdiv    d0, d0, d1
        ret

// noise: roughly normal, with a standard deviation of 1: three uniform numbers added.  In d0.
noise:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        str     d8, [sp, #16]
        bl      uniform
        fmov    d8, d0
        bl      uniform
        fadd    d8, d8, d0
        bl      uniform
        fadd    d0, d8, d0
        fmov    d1, #1.5
        fsub    d0, d0, d1
        fmov    d1, #2.0
        fmul    d0, d0, d1
        ldr     d8, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

// ease: t in d0, a in d1, b in d2.  A smooth step from 0 at t = a to 1 at t = b.
ease:
        fsub    d0, d0, d1
        fsub    d2, d2, d1
        fdiv    d0, d0, d2
        fmov    d1, xzr
        fmax    d0, d0, d1
        fmov    d1, #1.0
        fmin    d0, d0, d1              // u, held between 0 and 1
        fmul    d1, d0, d0
        fmov    d2, #2.0
        fmul    d2, d2, d0
        fmov    d3, #3.0
        fsub    d2, d3, d2
        fmul    d0, d1, d2              // u^2 (3 - 2 u)
        ret

// tilt: t in d0.  The true tilt in degrees: up to 30, over to -20 and back to level.
tilt:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        stp     d8, d9, [sp, #16]
        fmov    d8, d0
        fmov    d1, #1.0
        fmov    d2, #2.5
        bl      ease
        fmov    d1, #30.0
        fmul    d9, d1, d0
        fmov    d0, d8
        fmov    d1, #5.0
        fmov    d2, #6.5
        bl      ease
        ldd     d1, k_50
        fmul    d0, d1, d0
        fsub    d9, d9, d0
        fmov    d0, d8
        fmov    d1, #8.0
        fmov    d2, #9.5
        bl      ease
        fmov    d1, #20.0
        fmul    d0, d1, d0
        fadd    d0, d9, d0
        ldp     d8, d9, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-112]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]
        stp     d10, d11, [sp, #48]
        stp     d12, d13, [sp, #64]
        stp     d14, d15, [sp, #80]
        // [sp, #96]: cos(actual), while noise runs

        fmov    d8, xzr                 // gyro
        fmov    d9, xzr                 // fused
        fmov    d10, xzr                // the accelerometer's squared errors
        fmov    d11, xzr                // the filter's
        lad     x0, fmt_head
        bl      printf
        mov     w19, #0                 // n
.Ltick:
        scvtf   d12, w19
        ldd     d0, dt
        fmul    d12, d12, d0            // t
        fmov    d0, d12
        bl      tilt
        fmov    d13, d0                 // actual
        ldd     d1, dt
        fadd    d0, d12, d1
        bl      tilt
        fsub    d0, d0, d13
        ldd     d1, dt
        fdiv    d0, d0, d1
        fmov    d1, #1.5                // the gyro's bias, degrees/s
        fadd    d14, d0, d1
        bl      noise
        fmov    d1, #0.5
        fmul    d0, d1, d0
        fadd    d14, d14, d0            // rate, degrees/s
        ldd     d1, pi
        fmul    d0, d13, d1
        ldd     d1, k_180
        fdiv    d0, d0, d1
        bl      sin
        fmov    d15, d0
        bl      noise
        ldd     d1, k_005
        fmul    d0, d1, d0
        fadd    d15, d15, d0            // ay: gravity, in g, with vibration
        ldd     d1, pi
        fmul    d0, d13, d1
        ldd     d1, k_180
        fdiv    d0, d0, d1
        bl      cos
        str     d0, [sp, #96]
        bl      noise
        ldd     d1, k_005
        fmul    d0, d1, d0
        ldr     d1, [sp, #96]
        fadd    d1, d1, d0              // az
        fmov    d0, d15
        bl      atan2
        ldd     d1, k_180
        fmul    d0, d0, d1
        ldd     d1, pi
        fdiv    d2, d0, d1              // accel, degrees
        ldd     d1, dt
        fmul    d3, d14, d1             // rate dt
        fadd    d8, d8, d3              // gyro += rate dt
        fadd    d4, d9, d3
        ldd     d5, alpha
        fmul    d4, d5, d4
        fmov    d6, #1.0
        fsub    d6, d6, d5
        fmul    d6, d6, d2
        fadd    d9, d4, d6              // fused = alpha (fused + rate dt) + (1 - alpha) accel
        fsub    d4, d2, d13
        fmul    d4, d4, d4
        fadd    d10, d10, d4
        fsub    d4, d9, d13
        fmul    d4, d4, d4
        fadd    d11, d11, d4
        mov     w0, #100
        udiv    w1, w19, w0
        msub    w1, w1, w0, w19
        cbnz    w1, 1f                  // every hundredth reading
        fmov    d0, d12
        fmov    d1, d13
        fmov    d3, d8
        fmov    d4, d9
        lad     x0, fmt_row
        bl      printf
1:      add     w19, w19, #1
        cmp     w19, #1000
        b.le    .Ltick

        ldd     d1, k_1001
        fdiv    d0, d10, d1
        fsqrt   d12, d0
        fdiv    d0, d11, d1
        fsqrt   d13, d0
        fmov    d0, #10.0
        bl      tilt
        fsub    d1, d8, d0              // how far the gyro alone drifted
        fmov    d0, d12
        fmov    d2, d13
        lad     x0, fmt_end
        bl      printf
        ldd     d0, alpha
        ldd     d1, dt
        fmul    d0, d0, d1
        fmov    d2, #1.0
        ldd     d3, alpha
        fsub    d2, d2, d3
        fdiv    d0, d0, d2              // tau = alpha dt / (1 - alpha)
        lad     x0, fmt_tau
        bl      printf

        mov     w0, #0
        ldp     d14, d15, [sp, #80]
        ldp     d12, d13, [sp, #64]
        ldp     d10, d11, [sp, #48]
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #112
        ret

        .section .note.GNU-stack,"",%progbits
