/* A binary counter as a frequency divider, timed the way a logic analyser would,
   and a shift register taking in a byte one bit per clock.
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
period:     .double 62.5                // ns: a 16 MHz clock
mega:       .double 1e6
f_clk:      .double 16e6
kilo:       .double 1e3
fmt_q:      .asciz "Q%d: measured %8.3f kHz, f_clk / 2^%d = %8.3f kHz\n"
fmt_clock:  .asciz "clock %d: in %d, outputs %s\n"

        .text
// bits8: x in w0, out at x1.  Writes x as eight binary digits and a terminating 0.
bits8:
        mov     w2, #7
1:      lsr     w3, w0, w2
        and     w3, w3, #1
        add     w3, w3, #48             // '0' or '1'
        strb    w3, [x1], #1
        subs    w2, w2, #1
        b.pl    1b
        strb    wzr, [x1]
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-192]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        str     x21, [sp, #32]
        // [sp, #48] first[8], [sp, #112] second[8]: when each output first and next rose; [sp, #176] text

        add     x9, sp, #48
        fmov    d0, #-1.0
        mov     x0, #0
1:      str     d0, [x9, x0, lsl #3]    // not yet seen
        add     x0, x0, #1
        cmp     x0, #16
        b.ne    1b
        ldd     d3, period
        mov     w19, #0                 // count
        mov     w20, #1                 // k: clock edges at k * period
.Ledge:
        mov     w21, w19                // the count before the edge
        add     w19, w19, #1
        and     w19, w19, #255          // (count + 1) mod 256
        scvtf   d1, w20
        fmul    d1, d1, d3              // the edge's time
        bic     w4, w19, w21            // the outputs that rose: now 1, before 0
        mov     x2, #0                  // bit
.Lbit:
        lsr     w5, w4, w2
        tbz     w5, #0, 2f              // this output did not rise
        ldr     d2, [x9, x2, lsl #3]
        fcmp    d2, #0.0
        b.pl    3f
        str     d1, [x9, x2, lsl #3]    // its first rise
        b       2f
3:      add     x6, x9, #64
        ldr     d2, [x6, x2, lsl #3]
        fcmp    d2, #0.0
        b.pl    2f
        str     d1, [x6, x2, lsl #3]    // its second
2:      add     x2, x2, #1
        cmp     x2, #8
        b.ne    .Lbit
        add     w20, w20, #1
        cmp     w20, #512
        b.le    .Ledge

        mov     w19, #0                 // bit
.Lfreq:
        add     x9, sp, #48
        ldr     d0, [x9, w19, uxtw #3]
        add     x9, sp, #112
        ldr     d1, [x9, w19, uxtw #3]
        fsub    d1, d1, d0              // one period of this output, ns
        ldd     d0, mega
        fdiv    d0, d0, d1              // in kHz
        add     w2, w19, #1
        mov     w3, #1
        lsl     w3, w3, w2
        scvtf   d2, w3
        ldd     d1, f_clk
        fdiv    d1, d1, d2
        ldd     d2, kilo
        fdiv    d1, d1, d2              // f_clk / 2^(bit + 1), in kHz
        mov     w1, w19
        lad     x0, fmt_q
        bl      printf
        add     w19, w19, #1
        cmp     w19, #8
        b.ne    .Lfreq

        mov     w19, #0                 // the shift register
        mov     w20, #0                 // k
.Lshift:
        mov     w0, #7
        sub     w0, w0, w20
        mov     w21, #0xB2              // 10110010, most significant bit first
        lsr     w21, w21, w0
        and     w21, w21, #1            // in
        orr     w19, w21, w19, lsl #1
        and     w19, w19, #255
        mov     w0, w19
        add     x1, sp, #176
        bl      bits8
        add     x3, sp, #176
        mov     w2, w21
        add     w1, w20, #1
        lad     x0, fmt_clock
        bl      printf
        add     w20, w20, #1
        cmp     w20, #8
        b.ne    .Lshift

        mov     w0, #0
        ldr     x21, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #192
        ret

        .section .note.GNU-stack,"",%progbits
