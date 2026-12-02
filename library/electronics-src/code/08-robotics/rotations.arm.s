/* Rotations in three dimensions: roll, pitch and yaw as matrices, the angles read back,
   gimbal lock, and quaternions: rotating a vector, chaining rotations, and slerp.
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
k_50:       .double 50.0
k_90:       .double 90.0
q_one:      .double 1.0, 0.0, 0.0, 0.0  // no rotation
pitches:    .word 80, 89, 90
fmt_r:      .asciz "R = Rz(30) Ry(20) Rx(10):\n"
fmt_mrow:   .asciz "  [%8.4f %8.4f %8.4f]\n"
fmt_angles: .asciz "angles read back from R: roll %.4f, pitch %.4f, yaw %.4f\n"
fmt_gap:    .asciz "pitch %d: roll 30, yaw 10 and roll 50, yaw 30 differ by up to %.4f\n"
fmt_lock:   .asciz "at pitch 90 only roll - yaw matters: a degree of freedom is lost, which is gimbal lock\n"
fmt_qz:     .asciz "q for 90 degrees about z: (%.4f, %.4f, %.4f, %.4f); q v q* turns (1, 0, 0) to (%.4f, %.4f, %.4f)\n"
fmt_chain:  .asciz "90 about z, then 90 about x: qx qz gives (%.4f, %.4f, %.4f), Rx Rz gives (%.4f, %.4f, %.4f)\n"
fmt_both:   .asciz "qx qz = (%.4f, %.4f, %.4f, %.4f), length %.6f\n"
fmt_slerp:  .asciz "slerp to qz, t = %.2f: (%.4f, %.4f, %.4f, %.4f), %7.4f degrees about z\n"

// A matrix is 3 by 3 doubles, row by row; a quaternion is (w, x, y, z).
        .bss
        .align 3
r_mat:      .zero 72
m_a:        .zero 72
m_b:        .zero 72
m_x:        .zero 72
m_z:        .zero 72
m_out:      .zero 72
att_x:      .zero 72                    // attitude's working matrices
att_y:      .zero 72
att_z:      .zero 72
att_t:      .zero 72
qz:         .zero 32
qx:         .zero 32
both:       .zero 32
vq:         .zero 32
qs:         .zero 32
rot_v:      .zero 32                    // rotate's working quaternions
rot_c:      .zero 32
rot_t:      .zero 32

        .text
// tidy: x in d0.  Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
tidy:
        fabs    d1, d0
        ldd     d2, tiny
        fmov    d3, xzr
        fcmp    d1, d2
        fcsel   d0, d3, d0, mi
        ret

// axis_matrix: out at x0, the axis 0 (x), 1 (y) or 2 (z) in w1, degrees in d0.
// The basic rotation about that axis.
axis_matrix:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]
        mov     x19, x0
        mov     w20, w1
        ldd     d1, pi
        fmul    d0, d0, d1
        ldd     d1, k_180
        fdiv    d8, d0, d1              // the angle, radians
        fmov    d0, d8
        bl      cos
        fmov    d9, d0                  // c
        fmov    d0, d8
        bl      sin                     // s
        fneg    d2, d0                  // -s
        fmov    d3, xzr
        fmov    d4, #1.0
        cmp     w20, #1
        b.eq    .Laxis_y
        b.gt    .Laxis_z
        stp     d4, d3, [x19]           // [1  0  0]
        stp     d3, d3, [x19, #16]      // [0  c -s]
        stp     d9, d2, [x19, #32]
        stp     d3, d0, [x19, #48]      // [0  s  c]
        str     d9, [x19, #64]
        b       .Laxis_done
.Laxis_y:
        stp     d9, d3, [x19]           // [ c  0  s]
        stp     d0, d3, [x19, #16]      // [ 0  1  0]
        stp     d4, d3, [x19, #32]
        stp     d2, d3, [x19, #48]      // [-s  0  c]
        str     d9, [x19, #64]
        b       .Laxis_done
.Laxis_z:
        stp     d9, d2, [x19]           // [c -s  0]
        stp     d3, d0, [x19, #16]      // [s  c  0]
        stp     d9, d3, [x19, #32]
        stp     d3, d3, [x19, #48]      // [0  0  1]
        str     d4, [x19, #64]
.Laxis_done:
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

// multiply: out at x0 = a at x1 times b at x2.
multiply:
        mov     x6, #3
        mov     x3, #0                  // i
1:      mov     x4, #0                  // j
2:      fmov    d0, xzr
        mov     x5, #0                  // k
3:      madd    x7, x3, x6, x5
        ldr     d1, [x1, x7, lsl #3]
        madd    x7, x5, x6, x4
        ldr     d2, [x2, x7, lsl #3]
        fmul    d1, d1, d2
        fadd    d0, d0, d1              // total += a[i][k] b[k][j]
        add     x5, x5, #1
        cmp     x5, #3
        b.ne    3b
        madd    x7, x3, x6, x4
        str     d0, [x0, x7, lsl #3]
        add     x4, x4, #1
        cmp     x4, #3
        b.ne    2b
        add     x3, x3, #1
        cmp     x3, #3
        b.ne    1b
        ret

// attitude: out at x0; roll, pitch and yaw in d0 to d2, degrees.  R = Rz(yaw) Ry(pitch) Rx(roll).
attitude:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]
        mov     x19, x0
        fmov    d8, d1                  // pitch
        fmov    d9, d2                  // yaw
        lad     x0, att_x
        mov     w1, #0
        bl      axis_matrix
        lad     x0, att_y
        mov     w1, #1
        fmov    d0, d8
        bl      axis_matrix
        lad     x0, att_z
        mov     w1, #2
        fmov    d0, d9
        bl      axis_matrix
        lad     x0, att_t
        lad     x1, att_y
        lad     x2, att_x
        bl      multiply
        mov     x0, x19
        lad     x1, att_z
        lad     x2, att_t
        bl      multiply
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

// difference: matrices at x0 and x1.  The largest difference between their entries, in d0.
difference:
        fmov    d0, xzr
        mov     x2, #0
1:      ldr     d1, [x0, x2, lsl #3]
        ldr     d2, [x1, x2, lsl #3]
        fsub    d1, d1, d2
        fabs    d1, d1
        fmax    d0, d0, d1
        add     x2, x2, #1
        cmp     x2, #9
        b.ne    1b
        ret

// quaternion: out at x0, a unit axis in d0 to d2, degrees in d3.  q = (cos(theta/2), u sin(theta/2)).
quaternion:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]
        stp     d10, d11, [sp, #40]
        mov     x19, x0
        fmov    d8, d0
        fmov    d9, d1
        fmov    d10, d2
        ldd     d4, pi
        fmul    d3, d3, d4
        ldd     d4, k_180
        fdiv    d3, d3, d4
        fmov    d4, #2.0
        fdiv    d11, d3, d4             // half the angle
        fmov    d0, d11
        bl      cos
        str     d0, [x19]
        fmov    d0, d11
        bl      sin
        fmul    d1, d8, d0
        fmul    d2, d9, d0
        fmul    d3, d10, d0
        stp     d1, d2, [x19, #8]
        str     d3, [x19, #24]
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

// qmul: out at x0 = a at x1 times b at x2.  (w1 w2 - v1 . v2, w1 v2 + w2 v1 + v1 x v2).
// The out may be a or b: every part is worked out before any is stored.
qmul:
        ldp     d0, d1, [x1]            // w1, x1
        ldp     d2, d3, [x1, #16]       // y1, z1
        ldp     d4, d5, [x2]            // w2, x2
        ldp     d6, d7, [x2, #16]       // y2, z2
        fmul    d16, d0, d4             // w1 w2 - x1 x2 - y1 y2 - z1 z2
        fmul    d20, d1, d5
        fsub    d16, d16, d20
        fmul    d20, d2, d6
        fsub    d16, d16, d20
        fmul    d20, d3, d7
        fsub    d16, d16, d20
        fmul    d17, d0, d5             // w1 x2 + x1 w2 + y1 z2 - z1 y2
        fmul    d20, d1, d4
        fadd    d17, d17, d20
        fmul    d20, d2, d7
        fadd    d17, d17, d20
        fmul    d20, d3, d6
        fsub    d17, d17, d20
        fmul    d18, d0, d6             // w1 y2 - x1 z2 + y1 w2 + z1 x2
        fmul    d20, d1, d7
        fsub    d18, d18, d20
        fmul    d20, d2, d4
        fadd    d18, d18, d20
        fmul    d20, d3, d5
        fadd    d18, d18, d20
        fmul    d19, d0, d7             // w1 z2 + x1 y2 - y1 x2 + z1 w2
        fmul    d20, d1, d6
        fadd    d19, d19, d20
        fmul    d20, d2, d5
        fsub    d19, d19, d20
        fmul    d20, d3, d4
        fadd    d19, d19, d20
        stp     d16, d17, [x0]
        stp     d18, d19, [x0, #16]
        ret

// rotate: out at x0, q at x1, a vector in d0 to d2.  v' = q v q*, with v written as (0, v).
rotate:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        mov     x19, x0
        mov     x20, x1
        lad     x2, rot_v
        str     xzr, [x2]
        str     d0, [x2, #8]
        stp     d1, d2, [x2, #16]
        ldp     d3, d4, [x1]            // the conjugate, (w, -x, -y, -z)
        ldp     d5, d6, [x1, #16]
        fneg    d4, d4
        fneg    d5, d5
        fneg    d6, d6
        lad     x2, rot_c
        stp     d3, d4, [x2]
        stp     d5, d6, [x2, #16]
        lad     x0, rot_t
        mov     x1, x20
        lad     x2, rot_v
        bl      qmul
        mov     x0, x19
        lad     x1, rot_t
        lad     x2, rot_c
        bl      qmul
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

// slerp: out at x0, a at x1, b at x2, t in d0.
// Along the sphere of unit quaternions, from a at t = 0 to b at t = 1.
slerp:
        stp     x29, x30, [sp, #-80]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        str     x21, [sp, #32]
        stp     d8, d9, [sp, #40]
        stp     d10, d11, [sp, #56]
        mov     x19, x0
        mov     x20, x1
        mov     x21, x2
        fmov    d8, d0                  // t
        ldp     d0, d1, [x1]
        ldp     d2, d3, [x2]
        fmul    d0, d0, d2
        fmul    d1, d1, d3
        fadd    d0, d0, d1
        ldp     d4, d5, [x1, #16]
        ldp     d6, d7, [x2, #16]
        fmul    d4, d4, d6
        fadd    d0, d0, d4
        fmul    d5, d5, d7
        fadd    d0, d0, d5
        bl      acos
        fmov    d9, d0                  // the angle between them
        bl      sin
        fmov    d10, d0
        fmov    d0, #1.0
        fsub    d0, d0, d8
        fmul    d0, d0, d9
        bl      sin
        fdiv    d11, d0, d10            // wa = sin((1 - t) angle) / sin(angle)
        fmul    d0, d8, d9
        bl      sin
        fdiv    d0, d0, d10             // wb = sin(t angle) / sin(angle)
        mov     x3, #0
1:      ldr     d1, [x20, x3, lsl #3]
        fmul    d1, d11, d1
        ldr     d2, [x21, x3, lsl #3]
        fmul    d2, d0, d2
        fadd    d1, d1, d2
        str     d1, [x19, x3, lsl #3]
        add     x3, x3, #1
        cmp     x3, #4
        b.ne    1b
        ldp     d10, d11, [sp, #56]
        ldp     d8, d9, [sp, #40]
        ldr     x21, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #80
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-96]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]
        stp     d10, d11, [sp, #48]
        stp     d12, d13, [sp, #64]
        stp     d14, d15, [sp, #80]

        lad     x0, r_mat
        fmov    d0, #10.0
        fmov    d1, #20.0
        fmov    d2, #30.0
        bl      attitude
        lad     x0, fmt_r
        bl      printf
        lad     x19, r_mat
        add     x20, x19, #72
.Lrow:
        ldr     d0, [x19]
        bl      tidy
        fmov    d8, d0
        ldr     d0, [x19, #8]
        bl      tidy
        fmov    d9, d0
        ldr     d0, [x19, #16]
        bl      tidy
        fmov    d2, d0
        fmov    d0, d8
        fmov    d1, d9
        lad     x0, fmt_mrow
        bl      printf
        add     x19, x19, #24
        cmp     x19, x20
        b.ne    .Lrow

        lad     x19, r_mat
        ldr     d0, [x19, #56]          // roll = atan2(r21, r22)
        ldr     d1, [x19, #64]
        bl      atan2
        ldd     d1, k_180
        fmul    d0, d0, d1
        ldd     d1, pi
        fdiv    d8, d0, d1
        ldr     d1, [x19]               // pitch = atan2(-r20, sqrt(r00^2 + r10^2))
        fmul    d1, d1, d1
        ldr     d2, [x19, #24]
        fmul    d2, d2, d2
        fadd    d1, d1, d2
        fsqrt   d1, d1
        ldr     d0, [x19, #48]
        fneg    d0, d0
        bl      atan2
        ldd     d1, k_180
        fmul    d0, d0, d1
        ldd     d1, pi
        fdiv    d9, d0, d1
        ldr     d0, [x19, #24]          // yaw = atan2(r10, r00)
        ldr     d1, [x19]
        bl      atan2
        ldd     d1, k_180
        fmul    d0, d0, d1
        ldd     d1, pi
        fdiv    d2, d0, d1
        fmov    d0, d8
        fmov    d1, d9
        lad     x0, fmt_angles
        bl      printf

        mov     x20, #0
.Lpitch:
        lad     x0, pitches
        ldr     w19, [x0, x20, lsl #2]
        scvtf   d8, w19
        lad     x0, m_a
        fmov    d0, #30.0
        fmov    d1, d8
        fmov    d2, #10.0
        bl      attitude
        lad     x0, m_b
        ldd     d0, k_50
        fmov    d1, d8
        fmov    d2, #30.0
        bl      attitude
        lad     x0, m_a
        lad     x1, m_b
        bl      difference
        mov     w1, w19
        lad     x0, fmt_gap
        bl      printf
        add     x20, x20, #1
        cmp     x20, #3
        b.ne    .Lpitch
        lad     x0, fmt_lock
        bl      printf

        lad     x0, qz
        fmov    d0, xzr
        fmov    d1, xzr
        fmov    d2, #1.0
        ldd     d3, k_90
        bl      quaternion
        lad     x0, vq
        lad     x1, qz
        fmov    d0, #1.0
        fmov    d1, xzr
        fmov    d2, xzr
        bl      rotate
        lad     x19, vq
        ldr     d0, [x19, #8]
        bl      tidy
        fmov    d8, d0
        ldr     d0, [x19, #16]
        bl      tidy
        fmov    d9, d0
        ldr     d0, [x19, #24]
        bl      tidy
        fmov    d6, d0
        fmov    d4, d8
        fmov    d5, d9
        lad     x0, qz
        ldp     d0, d1, [x0]
        ldp     d2, d3, [x0, #16]
        lad     x0, fmt_qz
        bl      printf

        lad     x0, qx
        fmov    d0, #1.0
        fmov    d1, xzr
        fmov    d2, xzr
        ldd     d3, k_90
        bl      quaternion
        lad     x0, both                // first about z, then about x: the later rotation goes on the left
        lad     x1, qx
        lad     x2, qz
        bl      qmul
        lad     x0, vq
        lad     x1, both
        fmov    d0, #1.0
        fmov    d1, xzr
        fmov    d2, xzr
        bl      rotate
        lad     x0, m_x
        mov     w1, #0
        ldd     d0, k_90
        bl      axis_matrix
        lad     x0, m_z
        mov     w1, #2
        ldd     d0, k_90
        bl      axis_matrix
        lad     x0, m_out
        lad     x1, m_x
        lad     x2, m_z
        bl      multiply
        lad     x19, vq
        lad     x20, m_out
        ldr     d0, [x19, #8]
        bl      tidy
        fmov    d8, d0
        ldr     d0, [x19, #16]
        bl      tidy
        fmov    d9, d0
        ldr     d0, [x19, #24]
        bl      tidy
        fmov    d10, d0
        ldr     d0, [x20]               // the first column of Rx Rz: where (1, 0, 0) goes
        bl      tidy
        fmov    d11, d0
        ldr     d0, [x20, #24]
        bl      tidy
        fmov    d12, d0
        ldr     d0, [x20, #48]
        bl      tidy
        fmov    d5, d0
        fmov    d0, d8
        fmov    d1, d9
        fmov    d2, d10
        fmov    d3, d11
        fmov    d4, d12
        lad     x0, fmt_chain
        bl      printf

        lad     x0, both
        ldp     d0, d1, [x0]
        ldp     d2, d3, [x0, #16]
        fmul    d4, d0, d0
        fmul    d5, d1, d1
        fadd    d4, d4, d5
        fmul    d5, d2, d2
        fadd    d4, d4, d5
        fmul    d5, d3, d3
        fadd    d4, d4, d5
        fsqrt   d4, d4                  // its length
        lad     x0, fmt_both
        bl      printf

        mov     w19, #0
.Lslerp:
        scvtf   d0, w19
        fmov    d1, #0.25
        fmul    d8, d0, d1              // t
        fmov    d0, d8
        lad     x0, qs
        lad     x1, q_one
        lad     x2, qz
        bl      slerp
        lad     x20, qs
        ldr     d0, [x20, #8]
        bl      tidy
        fmov    d9, d0
        ldr     d0, [x20, #16]
        bl      tidy
        fmov    d10, d0
        ldr     d0, [x20]
        bl      acos
        fmov    d1, #2.0
        fmul    d0, d1, d0
        ldd     d1, k_180
        fmul    d0, d0, d1
        ldd     d1, pi
        fdiv    d5, d0, d1              // the angle it turns, 2 acos(w)
        fmov    d0, d8
        ldr     d1, [x20]
        fmov    d2, d9
        fmov    d3, d10
        ldr     d4, [x20, #24]
        lad     x0, fmt_slerp
        bl      printf
        add     w19, w19, #1
        cmp     w19, #4
        b.le    .Lslerp

        mov     w0, #0
        ldp     d14, d15, [sp, #80]
        ldp     d12, d13, [sp, #64]
        ldp     d10, d11, [sp, #48]
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #96
        ret

        .section .note.GNU-stack,"",%progbits
