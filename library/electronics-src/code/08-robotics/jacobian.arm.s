/* The Jacobian of a two-link arm: tip velocity from joint speeds, checked by moving the
   joints a little; joint torques from a force at the tip; the determinant near a singularity;
   and the same arm built from Denavit-Hartenberg transforms.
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
tiny:       .double 1e-9
pi:         .double 3.14159265358979323846
k_180:      .double 180.0
k_30:       .double 30.0
k_60:       .double 60.0
link1:      .double 1.0                 // link lengths, m
link2:      .double 0.8
minus_l2:   .double -0.8
w2:         .double -0.2                // the second joint's speed, rad/s; the first's is 0.5
h_step:     .double 0.0001              // s: move the joints this long either way
tenth:      .double 0.1
angles:     .word 60, 10, 1, 0
fmt_j:      .asciz "theta1 30, theta2 60 degrees: J = [[%.4f, %.4f], [%.4f, %.4f]]\n"
fmt_v:      .asciz "joints at 0.5 and -0.2 rad/s: J w = (%.4f, %.4f) m/s; moving the joints: (%.4f, %.4f) m/s\n"
fmt_f:      .asciz "10 N pulling the tip down: J^T F = (%.4f, %.4f) N m at the joints\n"
fmt_sing:   .asciz "theta2 %2d: det J = %.6f, l1 l2 sin(theta2) = %.6f: a singularity, the arm straight out\n"
fmt_det:    .asciz "theta2 %2d: det J = %.6f, l1 l2 sin(theta2) = %.6f; 0.1 m/s along x takes %8.4f and %8.4f rad/s\n"
fmt_dh:     .asciz "A1 A2 times the origin: (%.4f, %.4f, %.4f); forward kinematics: (%.4f, %.4f)\n"

        .bss
        .align 3
jm:         .zero 32                    // J, 2 by 2, row by row
a1:         .zero 128                   // the Denavit-Hartenberg transforms, 4 by 4, row by row
a2:         .zero 128
tip:        .zero 128

        .text
// tidy: x in d0.  Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
tidy:
        fabs    d1, d0
        ldd     d2, tiny
        fmov    d3, xzr
        fcmp    d1, d2
        fcsel   d0, d3, d0, mi
        ret

// forward: t1 in d0, t2 in d1.  Returns the tip's x in d0 and y in d1.
forward:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     d8, d9, [sp, #16]
        stp     d10, d11, [sp, #32]
        fmov    d8, d0
        fadd    d9, d0, d1
        bl      cos
        ldd     d1, link1
        fmul    d10, d1, d0
        fmov    d0, d9
        bl      cos
        ldd     d1, link2
        fmul    d0, d1, d0
        fadd    d11, d10, d0            // x = L1 cos t1 + L2 cos(t1 + t2)
        fmov    d0, d8
        bl      sin
        ldd     d1, link1
        fmul    d10, d1, d0
        fmov    d0, d9
        bl      sin
        ldd     d1, link2
        fmul    d0, d1, d0
        fadd    d1, d10, d0             // y = L1 sin t1 + L2 sin(t1 + t2)
        fmov    d0, d11
        ldp     d10, d11, [sp, #32]
        ldp     d8, d9, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

// jacobian: t1 in d0, t2 in d1, J at x0.
jacobian:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]
        stp     d10, d11, [sp, #40]
        mov     x19, x0
        fmov    d8, d0                  // t1
        fadd    d9, d0, d1              // t1 + t2
        bl      sin
        fmov    d10, d0                 // s1
        fmov    d0, d8
        bl      cos
        fmov    d11, d0                 // c1
        fmov    d0, d9
        bl      sin
        fmov    d8, d0                  // s12
        fmov    d0, d9
        bl      cos                     // c12
        fmov    d1, #-1.0               // -L1
        fmul    d1, d1, d10
        ldd     d2, link2
        fmul    d3, d2, d8
        fsub    d1, d1, d3
        str     d1, [x19]               // -L1 s1 - L2 s12
        ldd     d1, minus_l2
        fmul    d1, d1, d8
        str     d1, [x19, #8]           // -L2 s12
        ldd     d1, link1
        fmul    d1, d1, d11
        fmul    d3, d2, d0
        fadd    d1, d1, d3
        str     d1, [x19, #16]          // L1 c1 + L2 c12
        fmul    d1, d2, d0
        str     d1, [x19, #24]          // L2 c12
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

// dh_link: out at x0, theta in d0, d in d1, a in d2, alpha in d3.
// One link's Denavit-Hartenberg transform.
dh_link:
        stp     x29, x30, [sp, #-80]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]
        stp     d10, d11, [sp, #40]
        stp     d12, d13, [sp, #56]
        mov     x19, x0
        fmov    d8, d0                  // theta
        fmov    d9, d1                  // d
        fmov    d10, d2                 // a
        fmov    d11, d3                 // alpha
        bl      cos
        fmov    d12, d0                 // ct
        fmov    d0, d8
        bl      sin
        fmov    d13, d0                 // st
        fmov    d0, d11
        bl      cos
        fmov    d8, d0                  // ca
        fmov    d0, d11
        bl      sin                     // sa
        str     d12, [x19]              // [ct  -st ca   st sa   a ct]
        fneg    d1, d13
        fmul    d1, d1, d8
        str     d1, [x19, #8]
        fmul    d1, d13, d0
        str     d1, [x19, #16]
        fmul    d1, d10, d12
        str     d1, [x19, #24]
        str     d13, [x19, #32]         // [st   ct ca  -ct sa   a st]
        fmul    d1, d12, d8
        str     d1, [x19, #40]
        fneg    d1, d12
        fmul    d1, d1, d0
        str     d1, [x19, #48]
        fmul    d1, d10, d13
        str     d1, [x19, #56]
        str     xzr, [x19, #64]         // [0    sa      ca      d]
        stp     d0, d8, [x19, #72]
        str     d9, [x19, #88]
        stp     xzr, xzr, [x19, #96]    // [0    0       0       1]
        str     xzr, [x19, #112]
        fmov    d1, #1.0
        str     d1, [x19, #120]
        ldp     d12, d13, [sp, #56]
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #80
        ret

// multiply: out at x0 = a at x1 times b at x2, all 4 by 4.
multiply:
        mov     x3, #0                  // i
1:      mov     x4, #0                  // j
2:      fmov    d0, xzr
        mov     x5, #0                  // k
3:      add     x7, x5, x3, lsl #2
        ldr     d1, [x1, x7, lsl #3]
        add     x7, x4, x5, lsl #2
        ldr     d2, [x2, x7, lsl #3]
        fmul    d1, d1, d2
        fadd    d0, d0, d1              // total += a[i][k] b[k][j]
        add     x5, x5, #1
        cmp     x5, #4
        b.ne    3b
        add     x7, x4, x3, lsl #2
        str     d0, [x0, x7, lsl #3]
        add     x4, x4, #1
        cmp     x4, #4
        b.ne    2b
        add     x3, x3, #1
        cmp     x3, #4
        b.ne    1b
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

        ldd     d1, pi
        ldd     d2, k_180
        ldd     d0, k_30
        fmul    d0, d0, d1
        fdiv    d8, d0, d2              // t1
        ldd     d0, k_60
        fmul    d0, d0, d1
        fdiv    d9, d0, d2              // t2
        fmov    d0, d8
        fmov    d1, d9
        lad     x0, jm
        bl      jacobian
        lad     x19, jm
        ldr     d0, [x19]
        bl      tidy
        fmov    d10, d0
        ldr     d0, [x19, #8]
        bl      tidy
        fmov    d11, d0
        ldr     d0, [x19, #16]
        bl      tidy
        fmov    d12, d0
        ldr     d0, [x19, #24]
        bl      tidy
        fmov    d3, d0
        fmov    d0, d10
        fmov    d1, d11
        fmov    d2, d12
        lad     x0, fmt_j
        bl      printf

        fmov    d4, #0.5                // the first joint's speed, rad/s
        ldd     d5, w2
        ldp     d0, d1, [x19]
        fmul    d0, d0, d4
        fmul    d1, d1, d5
        fadd    d10, d0, d1             // vx = J w
        ldp     d0, d1, [x19, #16]
        fmul    d0, d0, d4
        fmul    d1, d1, d5
        fadd    d11, d0, d1             // vy
        ldd     d6, h_step
        fmul    d2, d4, d6
        fsub    d0, d8, d2
        fmul    d2, d5, d6
        fsub    d1, d9, d2
        bl      forward                 // the joints a moment before
        fmov    d12, d0
        fmov    d13, d1
        fmov    d4, #0.5
        ldd     d5, w2
        ldd     d6, h_step
        fmul    d2, d4, d6
        fadd    d0, d8, d2
        fmul    d2, d5, d6
        fadd    d1, d9, d2
        bl      forward                 // and a moment after
        fmov    d4, #2.0
        ldd     d6, h_step
        fmul    d4, d4, d6
        fsub    d2, d0, d12
        fdiv    d2, d2, d4
        fsub    d3, d1, d13
        fdiv    d3, d3, d4
        fmov    d0, d10
        fmov    d1, d11
        lad     x0, fmt_v
        bl      printf

        fmov    d4, xzr                 // a load pulling the tip down, N
        fmov    d5, #-10.0
        ldr     d0, [x19]
        fmul    d0, d0, d4
        ldr     d1, [x19, #16]
        fmul    d1, d1, d5
        fadd    d0, d0, d1
        bl      tidy
        fmov    d10, d0                 // J^T F
        fmov    d4, xzr
        fmov    d5, #-10.0
        ldr     d0, [x19, #8]
        fmul    d0, d0, d4
        ldr     d1, [x19, #24]
        fmul    d1, d1, d5
        fadd    d0, d0, d1
        bl      tidy
        fmov    d1, d0
        fmov    d0, d10
        lad     x0, fmt_f
        bl      printf

        mov     x20, #0
.Langle:
        lad     x0, angles
        ldr     w19, [x0, x20, lsl #2]  // theta2, degrees
        scvtf   d1, w19
        ldd     d2, pi
        fmul    d1, d1, d2
        ldd     d2, k_180
        fdiv    d14, d1, d2
        fmov    d0, d8
        fmov    d1, d14
        lad     x0, jm
        bl      jacobian
        lad     x0, jm
        ldp     d0, d1, [x0]
        ldp     d2, d3, [x0, #16]
        fmul    d0, d0, d3
        fmul    d1, d1, d2
        fsub    d10, d0, d1             // det J
        fmov    d0, d14
        bl      sin
        ldd     d1, link1
        ldd     d2, link2
        fmul    d1, d1, d2
        fmul    d11, d1, d0             // l1 l2 sin(theta2)
        fabs    d0, d10
        ldd     d1, tiny
        fcmp    d0, d1
        b.pl    .Lsolve
        fmov    d0, d10
        bl      tidy
        fmov    d12, d0
        fmov    d0, d11
        bl      tidy
        fmov    d1, d0
        fmov    d0, d12
        mov     w1, w19
        lad     x0, fmt_sing
        bl      printf
        b       .Lnext
// Joint speeds for the tip to move at 0.1 m/s along x: w = J^-1 v.
.Lsolve:
        lad     x0, jm
        ldr     d0, [x0, #24]
        ldd     d1, tenth
        fmul    d0, d0, d1
        fdiv    d0, d0, d10
        bl      tidy
        fmov    d12, d0
        lad     x0, jm
        ldr     d0, [x0, #16]
        fneg    d0, d0
        ldd     d1, tenth
        fmul    d0, d0, d1
        fdiv    d0, d0, d10
        bl      tidy
        fmov    d3, d0
        fmov    d2, d12
        fmov    d0, d10
        fmov    d1, d11
        mov     w1, w19
        lad     x0, fmt_det
        bl      printf
.Lnext:
        add     x20, x20, #1
        cmp     x20, #4
        b.ne    .Langle

        lad     x0, a1
        fmov    d0, d8
        fmov    d1, xzr
        ldd     d2, link1
        fmov    d3, xzr
        bl      dh_link
        lad     x0, a2
        fmov    d0, d9
        fmov    d1, xzr
        ldd     d2, link2
        fmov    d3, xzr
        bl      dh_link
        lad     x0, tip
        lad     x1, a1
        lad     x2, a2
        bl      multiply
        fmov    d0, d8
        fmov    d1, d9
        bl      forward
        fmov    d10, d0
        fmov    d11, d1
        lad     x0, tip
        ldr     d0, [x0, #88]           // the z of A1 A2 times the origin
        bl      tidy
        fmov    d2, d0
        lad     x0, tip
        ldr     d0, [x0, #24]
        ldr     d1, [x0, #56]
        fmov    d3, d10
        fmov    d4, d11
        lad     x0, fmt_dh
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
