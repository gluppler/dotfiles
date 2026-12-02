/* A 2:1 multiplexer from gates, a 4:1 multiplexer from three of them, and a 2-to-4 decoder.
   AArch64 Linux, in the syntax of Jon's Arm Reference.  gcc main.s -o main -lm && ./main */

        .macro  lad reg, sym            // the address of a label
        adrp    \reg, \sym
        add     \reg, \reg, #:lo12:\sym
        .endm

        .section .rodata
fmt_head:   .asciz "S D0 D1  Y\n"
fmt_row:    .asciz "%d  %d  %d  %d\n"
fmt_mux4:   .asciz "4:1 with D3..D0 = %s, select %s: Y = %d\n"
fmt_dec:    .asciz "decoder input %s: Y3..Y0 = %s\n"

        .text
// mux2: s in w0, d0 in w1, d1 in w2.  Y = not S . D0 + S . D1
mux2:
        mov     w3, #1
        sub     w3, w3, w0
        and     w3, w3, w1              // not S . D0
        and     w4, w0, w2              // S . D1
        orr     w0, w3, w4
        ret

// mux4: s1 in w0, s0 in w1, d in w2.  Two 2:1 multiplexers pick within each pair; a third picks the pair.
mux4:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]
        mov     w19, w0                 // s1
        mov     w20, w1                 // s0
        mov     w21, w2                 // d
        mov     w0, w20
        and     w1, w21, #1
        ubfx    w2, w21, #1, #1
        bl      mux2
        mov     w22, w0                 // low: D1 or D0
        mov     w0, w20
        ubfx    w1, w21, #2, #1
        ubfx    w2, w21, #3, #1
        bl      mux2                    // high: D3 or D2
        mov     w2, w0
        mov     w1, w22
        mov     w0, w19
        bl      mux2
        ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

// decoder: a1 in w0, a0 in w1.  Exactly one output high: Y3 Y2 Y1 Y0 as a 4-bit number.
decoder:
        and     w2, w0, w1
        lsl     w2, w2, #3              // Y3 = A1 A0
        mov     w3, #1
        sub     w4, w3, w1              // not A0
        sub     w5, w3, w0              // not A1
        and     w6, w0, w4
        orr     w2, w2, w6, lsl #2      // Y2 = A1 not A0
        and     w6, w5, w1
        orr     w2, w2, w6, lsl #1      // Y1 = not A1 A0
        and     w6, w5, w4
        orr     w0, w2, w6              // Y0 = not A1 not A0
        ret

// bits: x in w0, n in w1, out at x2.  Writes x as n binary digits and a terminating 0.
bits:
1:      subs    w1, w1, #1
        b.mi    2f
        lsr     w3, w0, w1
        and     w3, w3, #1
        add     w3, w3, #48             // '0' or '1'
        strb    w3, [x2], #1
        b       1b
2:      strb    wzr, [x2]
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        // [sp, #32] and [sp, #40]: the texts a and b

        lad     x0, fmt_head
        bl      printf
        mov     w19, #0                 // k
.Ltable:
        ubfx    w0, w19, #2, #1         // s
        ubfx    w1, w19, #1, #1         // d0
        and     w2, w19, #1             // d1
        bl      mux2
        mov     w4, w0
        ubfx    w1, w19, #2, #1
        ubfx    w2, w19, #1, #1
        and     w3, w19, #1
        lad     x0, fmt_row
        bl      printf
        add     w19, w19, #1
        cmp     w19, #8
        b.ne    .Ltable

        mov     w0, #11                 // D3..D0 = 1011
        mov     w1, #4
        add     x2, sp, #32
        bl      bits
        mov     w19, #0                 // the select lines S1 S0
.Lselect:
        mov     w0, w19
        mov     w1, #2
        add     x2, sp, #40
        bl      bits
        lsr     w0, w19, #1
        and     w1, w19, #1
        mov     w2, #11
        bl      mux4
        mov     w3, w0
        add     x2, sp, #40
        add     x1, sp, #32
        lad     x0, fmt_mux4
        bl      printf
        add     w19, w19, #1
        cmp     w19, #4
        b.ne    .Lselect

        mov     w19, #0                 // the decoder's input A1 A0
.Ldecode:
        mov     w0, w19
        mov     w1, #2
        add     x2, sp, #32
        bl      bits
        lsr     w0, w19, #1
        and     w1, w19, #1
        bl      decoder
        mov     w1, #4
        add     x2, sp, #40
        bl      bits
        add     x2, sp, #40
        add     x1, sp, #32
        lad     x0, fmt_dec
        bl      printf
        add     w19, w19, #1
        cmp     w19, #4
        b.ne    .Ldecode

        mov     w0, #0
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .section .note.GNU-stack,"",%progbits
