/* Points between frames in two dimensions: rotation, homogeneous transforms, chains of them,
   the inverse as a transpose, and why the order of transforms matters.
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
k_90:       .double 90.0
k_m45:      .double -45.0
name_t02:   .asciz "0T2 = 0T1 1T2:"
name_id:    .asciz "T T^-1:"
fmt_name:   .asciz "%s\n"
fmt_mrow:   .asciz "  [%8.4f %8.4f %8.4f]\n"
fmt_body:   .asciz "body frame at (6, 2) turned %2d degrees: body point (3, 1) is world (%.4f, %.4f)\n"
fmt_world:  .asciz "frame 2's point (1, 0) in the world: (%.4f, %.4f)\n"
fmt_back:   .asciz "and back through the inverse: (%.4f, %.4f)\n"
fmt_tm:     .asciz "(1, 0) turned 90 degrees, then moved 2 along x: (%.4f, %.4f)\n"
fmt_mt:     .asciz "(1, 0) moved 2 along x, then turned 90 degrees: (%.4f, %.4f)\n"

// Each transform is 3 by 3 doubles, row by row.
        .bss
        .align 3
body:       .zero 72
t01:        .zero 72                    // frame 1 in the world
t12:        .zero 72                    // frame 2 in frame 1
t02:        .zero 72
t_inv:      .zero 72
product:    .zero 72
turn:       .zero 72
move:       .zero 72

        .text
// tidy: x in d0.  Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
tidy:
        fabs    d1, d0
        ldd     d2, tiny
        fmov    d3, xzr
        fcmp    d1, d2
        fcsel   d0, d3, d0, mi
        ret

// transform: out at x0, degrees in d0, (tx, ty) in d1 and d2.
// The homogeneous transform of a frame turned by `degrees` and moved by (tx, ty).
transform:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]
        stp     d10, d11, [sp, #40]
        mov     x19, x0
        fmov    d8, d1                  // tx
        fmov    d9, d2                  // ty
        ldd     d1, pi
        fmul    d0, d0, d1
        ldd     d1, k_180
        fdiv    d10, d0, d1             // the angle, radians
        fmov    d0, d10
        bl      cos
        fmov    d11, d0                 // c
        fmov    d0, d10
        bl      sin                     // s
        fneg    d1, d0
        stp     d11, d1, [x19]          // [c  -s  tx]
        str     d8, [x19, #16]
        stp     d0, d11, [x19, #24]     // [s   c  ty]
        str     d9, [x19, #40]
        stp     xzr, xzr, [x19, #48]    // [0   0   1]
        fmov    d1, #1.0
        str     d1, [x19, #64]
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #64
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

// apply: T at x0, (x, y) in d0 and d1.  [x0, y0, 1] = T [x1, y1, 1], returned in d0 and d1.
apply:
        ldp     d2, d3, [x0]
        fmul    d2, d2, d0
        fmul    d3, d3, d1
        fadd    d2, d2, d3
        ldr     d3, [x0, #16]
        fadd    d2, d2, d3
        ldp     d3, d4, [x0, #24]
        fmul    d3, d3, d0
        fmul    d4, d4, d1
        fadd    d3, d3, d4
        ldr     d4, [x0, #40]
        fadd    d1, d3, d4
        fmov    d0, d2
        ret

// inverse: out at x0, T at x1.  R^-1 = R^T, and the move undone in the turned frame: -R^T t.
inverse:
        ldr     d0, [x1, #16]           // tx
        ldr     d1, [x1, #40]           // ty
        ldp     d2, d3, [x1]
        ldp     d4, d5, [x1, #24]
        fmul    d6, d2, d0
        fmul    d7, d4, d1
        fadd    d6, d6, d7
        fneg    d6, d6
        stp     d2, d4, [x0]
        str     d6, [x0, #16]
        fmul    d6, d3, d0
        fmul    d7, d5, d1
        fadd    d6, d6, d7
        fneg    d6, d6
        stp     d3, d5, [x0, #24]
        str     d6, [x0, #40]
        stp     xzr, xzr, [x0, #48]
        fmov    d6, #1.0
        str     d6, [x0, #64]
        ret

// show: a name at x0, T at x1.  Prints the name, then the matrix.
show:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]
        mov     x19, x1                 // the row
        add     x20, x1, #72            // the end
        mov     x1, x0
        lad     x0, fmt_name
        bl      printf
1:      ldr     d0, [x19]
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
        b.ne    1b
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

// print2: a format at x0, an int in w1, a point in d0 and d1.  Prints them, the point tidied.
print2:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]
        mov     x19, x0
        mov     w20, w1
        fmov    d9, d1
        bl      tidy
        fmov    d8, d0
        fmov    d0, d9
        bl      tidy
        fmov    d1, d0
        fmov    d0, d8
        mov     w1, w20
        mov     x0, x19
        bl      printf
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]
        stp     d10, d11, [sp, #40]

        mov     w19, #0                 // degrees
.Ldeg:
        lad     x0, body
        scvtf   d0, w19
        fmov    d1, #6.0
        fmov    d2, #2.0
        bl      transform
        lad     x0, body
        fmov    d0, #3.0
        fmov    d1, #1.0
        bl      apply
        mov     w1, w19
        lad     x0, fmt_body
        bl      print2
        add     w19, w19, #30
        cmp     w19, #90
        b.le    .Ldeg

        lad     x0, t01                 // turned 90 degrees, at (4, 0)
        ldd     d0, k_90
        fmov    d1, #4.0
        fmov    d2, xzr
        bl      transform
        lad     x0, t12                 // turned -45 degrees, 2 along frame 1's x axis
        ldd     d0, k_m45
        fmov    d1, #2.0
        fmov    d2, xzr
        bl      transform
        lad     x0, t02
        lad     x1, t01
        lad     x2, t12
        bl      multiply
        lad     x0, name_t02
        lad     x1, t02
        bl      show
        lad     x0, t02
        fmov    d0, #1.0
        fmov    d1, xzr
        bl      apply
        fmov    d8, d0
        fmov    d9, d1
        lad     x0, fmt_world
        bl      print2
        lad     x0, t_inv
        lad     x1, t02
        bl      inverse
        lad     x0, t_inv
        fmov    d0, d8
        fmov    d1, d9
        bl      apply
        lad     x0, fmt_back
        bl      print2
        lad     x0, product
        lad     x1, t02
        lad     x2, t_inv
        bl      multiply
        lad     x0, name_id
        lad     x1, product
        bl      show

        lad     x0, turn
        ldd     d0, k_90
        fmov    d1, xzr
        fmov    d2, xzr
        bl      transform
        lad     x0, move
        fmov    d0, xzr
        fmov    d1, #2.0
        fmov    d2, xzr
        bl      transform
        lad     x0, product
        lad     x1, move
        lad     x2, turn
        bl      multiply
        lad     x0, product
        fmov    d0, #1.0
        fmov    d1, xzr
        bl      apply
        fmov    d8, d0
        fmov    d9, d1
        lad     x0, product
        lad     x1, turn
        lad     x2, move
        bl      multiply
        lad     x0, product
        fmov    d0, #1.0
        fmov    d1, xzr
        bl      apply
        fmov    d10, d0
        fmov    d11, d1
        fmov    d0, d8
        fmov    d1, d9
        lad     x0, fmt_tm
        bl      print2
        fmov    d0, d10
        fmov    d1, d11
        lad     x0, fmt_mt
        bl      print2

        mov     w0, #0
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
