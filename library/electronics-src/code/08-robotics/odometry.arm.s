/* Differential drive: wheel speeds to speed, turn rate and turning radius; then odometry
   from encoder counts against the exact path, and the drift from a track width 2% wrong.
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
track:      .double 0.15                // m between the wheels
wheel:      .double 0.065               // m, the wheel's diameter
k_360:      .double 360.0               // counts a turn
pi:         .double 3.14159265358979323846
k_180:      .double 180.0
k_400:      .double 400.0
k_500:      .double 500.0
thousand:   .double 1000.0
wide:       .double 1.02
speeds:     .double 0.2, 0.2, 0.1, 0.2, 0.15, 0.25, -0.1, 0.1   // (v_l, v_r), m/s
segments:   .word 10, 10, 50, 8, 12, 100    // counts a period on each wheel, and how many periods
fmt_speed:  .asciz "v_l %5.2f, v_r %5.2f m/s: v = %.3f m/s, omega = %.3f rad/s"
fmt_straight: .asciz ", straight on\n"
fmt_radius: .asciz ", R = %.3f m\n"
fmt_odo:    .asciz "odometry:  x %.4f m, y %.4f m, heading %.3f degrees\n"
fmt_arc:    .asciz "exact arc: x %.4f m, y %.4f m, heading %.3f degrees\n"
fmt_off:    .asciz "odometry is off by %.4f mm\n"
fmt_wide:   .asciz "with the track width taken 2%% too wide: heading %.3f degrees, off by %.1f mm\n"

        .bss
        .align 3
per_count:  .zero 8                     // m per encoder count: a 65 mm wheel, 360 counts a turn

        .text
// odometry: the track width in d0.  Ten counts a period on each wheel for 50 periods, then
// 8 left and 12 right for 100.  Returns x, y and the heading in d0, d1 and d2.
odometry:
        stp     x29, x30, [sp, #-96]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        str     x21, [sp, #32]
        stp     d8, d9, [sp, #40]
        stp     d10, d11, [sp, #56]
        stp     d12, d13, [sp, #72]
        fmov    d8, d0                  // track
        fmov    d9, xzr                 // x
        fmov    d10, xzr                // y
        fmov    d11, xzr                // theta
        mov     x19, #0                 // segment
.Lsegment:
        lad     x0, segments
        mov     x1, #12
        madd    x21, x19, x1, x0        // this segment
        ldr     w20, [x21, #8]          // periods
.Lperiod:
        ldp     w0, w1, [x21]
        ldd     d2, per_count
        scvtf   d0, w0
        fmul    d0, d0, d2              // dl
        scvtf   d1, w1
        fmul    d1, d1, d2              // dr
        fadd    d2, d1, d0
        fmov    d3, #2.0
        fdiv    d12, d2, d3             // ds = (dr + dl) / 2
        fsub    d2, d1, d0
        fdiv    d13, d2, d8             // dtheta = (dr - dl) / track
        fdiv    d2, d13, d3
        fadd    d0, d11, d2             // along the average heading
        str     d0, [sp, #88]
        bl      cos
        fmul    d0, d12, d0
        fadd    d9, d9, d0
        ldr     d0, [sp, #88]
        bl      sin
        fmul    d0, d12, d0
        fadd    d10, d10, d0
        fadd    d11, d11, d13
        subs    w20, w20, #1
        b.ne    .Lperiod
        add     x19, x19, #1
        cmp     x19, #2
        b.ne    .Lsegment
        fmov    d0, d9
        fmov    d1, d10
        fmov    d2, d11
        ldp     d12, d13, [sp, #72]
        ldp     d10, d11, [sp, #56]
        ldp     d8, d9, [sp, #40]
        ldr     x21, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #96
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-96]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]
        stp     d10, d11, [sp, #40]
        stp     d12, d13, [sp, #56]
        stp     d14, d15, [sp, #72]

        ldd     d0, pi
        ldd     d1, wheel
        fmul    d0, d0, d1
        ldd     d1, k_360
        fdiv    d0, d0, d1
        lad     x0, per_count
        str     d0, [x0]

        mov     x19, #0
.Lspeed:
        lad     x0, speeds
        add     x0, x0, x19, lsl #4
        ldp     d8, d9, [x0]            // v_l, v_r
        fadd    d2, d9, d8
        fmov    d4, #2.0
        fdiv    d2, d2, d4              // v
        fsub    d3, d9, d8
        ldd     d4, track
        fdiv    d3, d3, d4              // omega
        fmov    d0, d8
        fmov    d1, d9
        lad     x0, fmt_speed
        bl      printf
        fcmp    d9, d8
        b.ne    1f
        lad     x0, fmt_straight
        bl      printf
        b       2f
1:      ldd     d0, track
        fmov    d4, #2.0
        fdiv    d0, d0, d4
        fadd    d1, d9, d8
        fmul    d0, d0, d1
        fsub    d1, d9, d8
        fdiv    d0, d0, d1              // R = track / 2 (v_r + v_l) / (v_r - v_l)
        lad     x0, fmt_radius
        bl      printf
2:      add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lspeed

        ldd     d0, track
        bl      odometry
        fmov    d8, d0                  // x
        fmov    d9, d1                  // y
        ldd     d3, k_180
        fmul    d2, d2, d3
        ldd     d3, pi
        fdiv    d2, d2, d3
        lad     x0, fmt_odo
        bl      printf
// The exact path: 500 counts straight, then an arc of radius R through 400 counts' difference.
        ldd     d1, per_count
        ldd     d0, k_500
        fmul    d14, d0, d1             // start
        ldd     d0, track
        fmov    d2, #2.0
        fdiv    d0, d0, d2
        fmov    d2, #20.0
        fmul    d0, d0, d2
        fmov    d2, #4.0
        fdiv    d15, d0, d2             // radius = track / 2 (12 + 8) / (12 - 8)
        ldd     d0, k_400
        fmul    d0, d0, d1
        ldd     d1, track
        fdiv    d12, d0, d1             // turned = 100 (12 - 8) per count / track
        fmov    d0, d12
        bl      sin
        fmul    d0, d15, d0
        fadd    d10, d14, d0            // the exact x
        fmov    d0, d12
        bl      cos
        fmov    d1, #1.0
        fsub    d1, d1, d0
        fmul    d11, d15, d1            // the exact y
        fmov    d0, d10
        fmov    d1, d11
        ldd     d3, k_180
        fmul    d2, d12, d3
        ldd     d3, pi
        fdiv    d2, d2, d3
        lad     x0, fmt_arc
        bl      printf
        fsub    d0, d8, d10
        fmul    d0, d0, d0
        fsub    d1, d9, d11
        fmul    d1, d1, d1
        fadd    d0, d0, d1
        fsqrt   d0, d0
        ldd     d1, thousand
        fmul    d0, d1, d0
        lad     x0, fmt_off
        bl      printf
        ldd     d0, track
        ldd     d1, wide
        fmul    d0, d0, d1
        bl      odometry
        fsub    d0, d0, d10
        fmul    d0, d0, d0
        fsub    d1, d1, d11
        fmul    d1, d1, d1
        fadd    d0, d0, d1
        fsqrt   d0, d0
        ldd     d1, thousand
        fmul    d1, d1, d0
        ldd     d3, k_180
        fmul    d0, d2, d3
        ldd     d3, pi
        fdiv    d0, d0, d3
        lad     x0, fmt_wide
        bl      printf

        mov     w0, #0
        ldp     d14, d15, [sp, #72]
        ldp     d12, d13, [sp, #56]
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #96
        ret

        .section .note.GNU-stack,"",%progbits
