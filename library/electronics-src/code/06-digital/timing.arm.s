/* The fastest clock between two flip-flops, and the hold-time check.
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
thousand:   .double 1e3
delays:     .double 3.0, 8.0, 20.0, 43.0
cases:      .double 5.0, 0.0, 1.0       // t_cq, t_pd,min, t_h
            .double 0.3, 0.0, 0.5
            .double 0.3, 0.4, 0.5
name0:      .asciz "slow flip-flops"
name1:      .asciz "fast flip-flops, a wire between"
name2:      .asciz "the same with a buffer added"
met:        .asciz "met"
violated:   .asciz "violated"
fmt_delay:  .asciz "logic delay %4.1f ns: period at least %4.1f ns, f_max %6.1f MHz\n"
fmt_hold:   .asciz "%s: t_cq + t_pd,min = %.1f ns against t_h %.1f ns, hold %s\n"

        .section .data.rel.ro
        .align 3
names:      .xword name0, name1, name2

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-32]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]

        mov     x19, #0
.Ldelay:
        lad     x0, delays
        ldr     d0, [x0, x19, lsl #3]   // the logic delay
        fmov    d1, #5.0                // t_cq, ns: clock to output
        fadd    d1, d1, d0
        fmov    d2, #2.0                // t_su, ns: setup time
        fadd    d1, d1, d2              // the period: t_cq + t_pd + t_su
        ldd     d2, thousand
        fdiv    d2, d2, d1              // f_max, MHz
        lad     x0, fmt_delay
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Ldelay

        mov     x19, #0
.Lhold:
        lad     x0, cases
        mov     x1, #24
        madd    x20, x19, x1, x0        // this case
        ldp     d0, d1, [x20]
        fadd    d0, d0, d1              // t_cq + t_pd,min
        ldr     d1, [x20, #16]          // t_h
        lad     x2, met
        lad     x3, violated
        fcmp    d0, d1
        csel    x2, x2, x3, ge          // met when the sum is at least t_h
        lad     x0, names
        ldr     x1, [x0, x19, lsl #3]
        lad     x0, fmt_hold
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lhold

        mov     w0, #0
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #32
        ret

        .section .note.GNU-stack,"",%progbits
