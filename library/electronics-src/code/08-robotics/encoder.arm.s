/* A quadrature decoder: the lookup table generated from the state sequence, a shaft turning
   forwards then backwards with one missed edge, and speed from the count.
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
two_pi:     .double 6.283185307179586476925286766559
counts_rev: .double 1440.0              // counts a revolution: 360 lines, four edges each
dt:         .double 0.01                // the sampling period, s
k_96:       .double 96.0
k_60:       .double 60.0
k_0032:     .double 0.0032
sequence:   .word 0, 0, 1, 0, 1, 1, 0, 1   // A and B turning forwards: A leads B by a quarter cycle
ab00:       .asciz "00"
ab01:       .asciz "01"
ab10:       .asciz "10"
ab11:       .asciz "11"
comma:      .asciz ", "
empty:      .asciz ""
missed_txt: .asciz ", an edge missed"
fmt_open:   .asciz "step[16] = {"
fmt_item:   .asciz "%s%d"
fmt_close:  .asciz "}\n"
fmt_edge:   .asciz "%s -> %s: step %2d, count %2d%s\n"
fmt_errors: .asciz "errors: %d\n"
fmt_fast:   .asciz "96 counts in 10 ms: omega = 2 pi dn / (N dt) = %.3f rad/s, %.0f rpm\n"
fmt_slow:   .asciz "slowly, 3 counts in 10 ms reads %.3f rad/s; timing 3.2 ms between edges reads %.3f rad/s\n"

        .section .data.rel.ro
        .align 3
ab_text:    .xword ab00, ab01, ab10, ab11

        .bss
        .align 2
step:       .zero 64                    // previous AB in bits 3 and 2, new AB in bits 1 and 0

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]
        stp     x23, x24, [sp, #48]

// +1 forwards, -1 backwards, 0 otherwise.
        lad     x8, sequence
        lad     x9, step
        mov     w10, #1
        mov     w11, #-1
        mov     x0, #0                  // k
1:      add     x1, x8, x0, lsl #3
        ldp     w2, w3, [x1]            // a, b
        add     x1, x0, #1
        and     x1, x1, #3
        add     x1, x8, x1, lsl #3
        ldp     w4, w5, [x1]            // the next a, b
        lsl     w6, w2, #3
        orr     w6, w6, w3, lsl #2
        orr     w6, w6, w4, lsl #1
        orr     w6, w6, w5
        str     w10, [x9, x6, lsl #2]
        lsl     w6, w4, #3
        orr     w6, w6, w5, lsl #2
        orr     w6, w6, w2, lsl #1
        orr     w6, w6, w3
        str     w11, [x9, x6, lsl #2]
        add     x0, x0, #1
        cmp     x0, #4
        b.ne    1b
        lad     x0, fmt_open
        bl      printf
        mov     x19, #0
2:      lad     x1, comma
        lad     x0, empty
        cmp     x19, #0
        csel    x1, x0, x1, eq
        lad     x0, step
        ldr     w2, [x0, x19, lsl #2]
        lad     x0, fmt_item
        bl      printf
        add     x19, x19, #1
        cmp     x19, #16
        b.ne    2b
        lad     x0, fmt_close
        bl      printf

// Ten edges forwards, six back, a jump of two places (an edge missed), and two more forwards.
        mov     w19, #0                 // k
        mov     w20, #0                 // place
        mov     w21, #0                 // count
        mov     w22, #0                 // errors
        mov     w23, #0                 // last AB
.Ledge:
        mov     w0, #1
        cmp     w19, #10
        b.lt    3f
        mov     w0, #-1
        cmp     w19, #16
        b.lt    3f
        mov     w0, #2
        b.eq    3f
        mov     w0, #1
3:      add     w0, w0, w20
        add     w0, w0, #4
        and     w20, w0, #3             // place = (place + move + 4) mod 4
        lad     x8, sequence
        add     x8, x8, x20, lsl #3
        ldp     w1, w2, [x8]
        orr     w24, w2, w1, lsl #1     // now AB
        orr     w0, w24, w23, lsl #2
        lad     x8, step
        ldr     w3, [x8, w0, uxtw #2]   // the step
        add     w21, w21, w3
        eor     w0, w23, w24
        cmp     w0, #3                  // both lines changed at once: the table cannot say which way
        cinc    w22, w22, eq
        lad     x5, missed_txt
        lad     x6, empty
        csel    x5, x5, x6, eq
        mov     w4, w21
        lad     x8, ab_text
        ldr     x2, [x8, w24, uxtw #3]
        ldr     x1, [x8, w23, uxtw #3]
        mov     w23, w24                // last = now
        lad     x0, fmt_edge
        bl      printf
        add     w19, w19, #1
        cmp     w19, #19
        b.ne    .Ledge
        mov     w1, w22
        lad     x0, fmt_errors
        bl      printf

        ldd     d1, counts_rev
        ldd     d2, dt
        fmul    d1, d1, d2              // N dt
        ldd     d0, two_pi
        ldd     d3, k_96
        fmul    d0, d0, d3
        fdiv    d0, d0, d1              // omega = 2 pi dn / (N dt)
        fdiv    d2, d3, d1
        ldd     d3, k_60
        fmul    d1, d2, d3              // rpm
        lad     x0, fmt_fast
        bl      printf
        ldd     d2, counts_rev
        ldd     d3, dt
        fmul    d2, d2, d3
        ldd     d0, two_pi
        fmov    d3, #3.0
        fmul    d0, d0, d3
        fdiv    d0, d0, d2
        ldd     d1, counts_rev
        ldd     d3, k_0032
        fmul    d1, d1, d3
        ldd     d2, two_pi
        fdiv    d1, d2, d1
        lad     x0, fmt_slow
        bl      printf

        mov     w0, #0
        ldp     x23, x24, [sp, #48]
        ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
