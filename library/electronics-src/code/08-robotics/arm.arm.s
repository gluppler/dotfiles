/* A two-link arm: forward kinematics, inverse kinematics with both elbow solutions,
   and each solution run forwards again to check it reaches the target.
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
link1:      .double 1.0                 // link lengths, m
link2:      .double 0.8
pi:         .double 3.14159265358979323846
k_35:       .double 35.0
k_70:       .double 70.0
k_180:      .double 180.0
down:       .asciz "down"
up:         .asciz "up  "
fmt_fwd:    .asciz "forward: theta1 35, theta2 70 degrees put the tip at (%.4f, %.4f)\n"
fmt_far:    .asciz "(%.4f, %.4f): out of reach, %.4f m away against l1 + l2 = %.1f m\n"
fmt_ik:     .asciz "(%.4f, %.4f) elbow %s: theta1 %9.4f, theta2 %9.4f degrees; forwards again: (%.4f, %.4f)\n"

        .data
        .align 3
targets:    .double 0.0, 0.0            // filled in with where the forward example puts the tip
            .double 1.2, 0.6
            .double 0.3, -0.4
            .double 2.0, 0.5

        .text
// forward: t1 in d0, t2 in d1.  Returns the tip's x in d0 and y in d1.
forward:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     d8, d9, [sp, #16]
        stp     d10, d11, [sp, #32]
        fmov    d8, d0                  // t1
        fadd    d9, d0, d1              // t1 + t2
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

// solve: x in d0, y in d1, elbow in w0.  Joint angles that put the tip at (x, y):
// w0 1 with t1 in d0 and t2 in d1, or w0 0 if out of reach.
// elbow +1 bends the elbow below the line from base to tip, -1 above it.
solve:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]
        stp     d10, d11, [sp, #40]
        str     d12, [sp, #56]
        mov     w19, w0
        fmov    d8, d0                  // x
        fmov    d9, d1                  // y
        fmul    d2, d0, d0
        fmul    d3, d1, d1
        fadd    d2, d2, d3
        ldd     d4, link1
        fmul    d3, d4, d4
        fsub    d2, d2, d3
        ldd     d5, link2
        fmul    d3, d5, d5
        fsub    d2, d2, d3
        fmov    d3, #2.0
        fmul    d3, d3, d4
        fmul    d3, d3, d5
        fdiv    d10, d2, d3             // c = (x^2 + y^2 - L1^2 - L2^2) / (2 L1 L2)
        fabs    d2, d10
        fmov    d3, #1.0
        fcmp    d2, d3
        b.le    1f
        mov     w0, #0                  // |c| > 1: out of reach
        b       2f
1:      fmul    d2, d10, d10
        fsub    d2, d3, d2
        fsqrt   d2, d2
        scvtf   d3, w19
        fmul    d0, d3, d2              // elbow sqrt(1 - c^2)
        fmov    d1, d10
        bl      atan2
        fmov    d11, d0                 // t2
        fmov    d0, d9
        fmov    d1, d8
        bl      atan2
        fmov    d12, d0                 // atan2(y, x)
        fmov    d0, d11
        bl      cos
        ldd     d1, link2
        fmul    d0, d1, d0
        ldd     d1, link1
        fadd    d10, d1, d0             // L1 + L2 cos t2
        fmov    d0, d11
        bl      sin
        ldd     d1, link2
        fmul    d0, d1, d0
        fmov    d1, d10
        bl      atan2
        fsub    d0, d12, d0             // t1 = atan2(y, x) - atan2(L2 sin t2, L1 + L2 cos t2)
        fmov    d1, d11
        mov     w0, #1
2:      ldr     d12, [sp, #56]
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]
        stp     d10, d11, [sp, #48]

        ldd     d2, pi
        ldd     d3, k_180
        ldd     d0, k_35
        fmul    d0, d0, d2
        fdiv    d0, d0, d3
        ldd     d1, k_70
        fmul    d1, d1, d2
        fdiv    d1, d1, d3
        bl      forward
        lad     x0, targets
        stp     d0, d1, [x0]
        lad     x0, fmt_fwd
        bl      printf

        mov     x19, #0                 // k
.Ltarget:
        lad     x0, targets
        add     x0, x0, x19, lsl #4
        ldp     d8, d9, [x0]            // x, y
        mov     w20, #1                 // elbow: +1, then -1
.Lelbow:
        fmov    d0, d8
        fmov    d1, d9
        mov     w0, w20
        bl      solve
        cbz     w0, .Lfar
        fmov    d10, d0                 // t1
        fmov    d11, d1                 // t2
        bl      forward                 // forwards again
        fmov    d4, d0
        fmov    d5, d1
        ldd     d6, k_180
        ldd     d7, pi
        fmul    d2, d10, d6
        fdiv    d2, d2, d7
        fmul    d3, d11, d6
        fdiv    d3, d3, d7
        fmov    d0, d8
        fmov    d1, d9
        lad     x1, down
        lad     x2, up
        cmp     w20, #0
        csel    x1, x1, x2, gt
        lad     x0, fmt_ik
        bl      printf
        sub     w20, w20, #2
        cmn     w20, #1
        b.ge    .Lelbow
        b       .Lnext
.Lfar:
        fmul    d2, d8, d8
        fmul    d3, d9, d9
        fadd    d2, d2, d3
        fsqrt   d2, d2                  // how far away
        ldd     d3, link1
        ldd     d4, link2
        fadd    d3, d3, d4
        fmov    d0, d8
        fmov    d1, d9
        lad     x0, fmt_far
        bl      printf
.Lnext:
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Ltarget

        mov     w0, #0
        ldp     d10, d11, [sp, #48]
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
