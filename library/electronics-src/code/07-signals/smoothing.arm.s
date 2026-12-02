/* Smoothing noisy readings: an 8-sample moving average and an exponential moving average
   with alpha = 1/8, both in integers as firmware does them.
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
dt:         .double 1e-3                // s: sampling at 1 kHz
kilo:       .double 1e3
two_pi:     .double 6.283185307179586476925286766559
fmt_head:   .asciz " n   raw  mean8   ema8\n"
fmt_row:    .asciz "%2d  %4d   %4d   %4d\n"
fmt_rms:    .asciz "RMS error over the last 16 readings: raw %.1f, moving average %.1f, exponential %.1f\n"
fmt_rc:     .asciz "alpha = dt / (RC + dt) = 1/8 is RC = 7 dt: at 1 kHz sampling, %.0f ms, a cutoff of %.1f Hz\n"

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-112]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]
        stp     x23, x24, [sp, #48]
        stp     x25, x26, [sp, #64]
        // [sp, #80]: ring[8]

        add     x0, sp, #80
        mov     w1, #1000               // settled at the resting level
        mov     x2, #0
1:      str     w1, [x0, x2, lsl #2]
        add     x2, x2, #1
        cmp     x2, #8
        b.ne    1b
        mov     x24, #0                 // the three squared-error sums
        mov     x25, #0
        mov     x26, #0
        mov     x20, #1                 // seed
        mov     w21, #8000              // total: the sum of the ring
        mov     w22, #8000              // avg8: eight times the exponential average
        lad     x0, fmt_head
        bl      printf

        mov     w19, #0                 // n
.Lreading:
        mov     x0, #0x4e6d
        movk    x0, #0x41c6, lsl #16    // 1103515245
        mov     x1, #12345
        madd    x20, x20, x0, x1
        and     x20, x20, #0x7fffffff   // seed = (seed 1103515245 + 12345) mod 2^31
        lsr     x0, x20, #16
        mov     x1, #129
        udiv    x2, x0, x1
        msub    x2, x2, x1, x0
        sub     w23, w2, #64            // noise of up to 64 each way
        mov     w0, #1000
        mov     w1, #2000
        cmp     w19, #16
        csel    w0, w0, w1, lt          // a step at reading 16
        add     w23, w23, w0            // x
        add     x0, sp, #80
        and     w1, w19, #7             // n mod 8
        ldr     w2, [x0, w1, uxtw #2]
        sub     w2, w23, w2
        add     w21, w21, w2            // a running sum: add the newest, drop the oldest
        str     w23, [x0, w1, uxtw #2]
        asr     w2, w22, #3
        sub     w2, w23, w2
        add     w22, w22, w2            // y += (x - y) / 8, kept scaled up by 8 so no step is lost
        and     w0, w19, #3
        cmp     w0, #3
        b.ne    2f
        asr     w4, w22, #3             // the exponential average
        asr     w3, w21, #3             // the mean of eight
        mov     w2, w23
        mov     w1, w19
        lad     x0, fmt_row
        bl      printf
2:      cmp     w19, #32
        b.lt    3f
        sub     w0, w23, #2000
        smaddl  x24, w0, w0, x24        // the raw reading's error, squared
        asr     w0, w21, #3
        sub     w0, w0, #2000
        smaddl  x25, w0, w0, x25        // the moving average's
        asr     w0, w22, #3
        sub     w0, w0, #2000
        smaddl  x26, w0, w0, x26        // the exponential average's
3:      add     w19, w19, #1
        cmp     w19, #48
        b.ne    .Lreading

        fmov    d3, #16.0
        scvtf   d0, x24
        fdiv    d0, d0, d3
        fsqrt   d0, d0
        scvtf   d1, x25
        fdiv    d1, d1, d3
        fsqrt   d1, d1
        scvtf   d2, x26
        fdiv    d2, d2, d3
        fsqrt   d2, d2
        lad     x0, fmt_rms
        bl      printf
        fmov    d0, #7.0
        ldd     d1, dt
        fmul    d0, d0, d1
        ldd     d2, kilo
        fmul    d0, d0, d2              // RC = 7 dt, ms
        ldd     d2, two_pi
        fmov    d3, #7.0
        fmul    d2, d2, d3
        fmul    d2, d2, d1
        fmov    d3, #1.0
        fdiv    d1, d3, d2              // the cutoff, 1 / (2 pi 7 dt)
        lad     x0, fmt_rc
        bl      printf

        mov     w0, #0
        ldp     x25, x26, [sp, #64]
        ldp     x23, x24, [sp, #48]
        ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #112
        ret

        .section .note.GNU-stack,"",%progbits
