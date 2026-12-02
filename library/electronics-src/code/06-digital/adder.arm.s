/* Four-bit two's complement: a ripple-carry adder built from full adders, negation by
   inverting and adding 1, overflow, and how far each carry ripples.
   AArch64 Linux, in the syntax of Jon's Arm Reference.  gcc main.s -o main -lm && ./main */

        .macro  lad reg, sym            // the address of a label
        adrp    \reg, \sym
        add     \reg, \reg, #:lo12:\sym
        .endm

        .section .rodata
values:     .word 0, 1, 5, 7, 8, 15
pairs:      .word 3, 4, 5, 3, 15, 1, 9, 12, 6, 10, 7, 9
fmt_neg:    .asciz "%s: unsigned %2d, signed %2d; negated %s = %2d\n"
fmt_add:    .asciz "%s + %s = %s: unsigned %2d + %2d = %2d carry %d, signed %2d + %2d = %2d overflow %d, carry chain %d\n"
fmt_ps:     .asciz "%2d-bit ripple adder at 200 ps per carry: %5d ps at worst\n"

        .text
// full_adder: a in w0, b in w1, carry in w2.
// Returns S = A xor B xor C_in in w0, and C_out = A B + C_in (A xor B) in w1.
full_adder:
        eor     w3, w0, w1              // A xor B
        and     w4, w0, w1              // A B
        and     w5, w2, w3              // C_in (A xor B)
        eor     w0, w3, w2              // S
        orr     w1, w4, w5              // C_out
        ret

// ripple: x in w0, y in w1.  Adds two 4-bit numbers one bit at a time.
// Returns the sum in w0 and every bit's carry out in w1.
ripple:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]
        str     x23, [sp, #48]
        mov     w19, w0                 // x
        mov     w20, w1                 // y
        mov     w21, #0                 // the sum
        mov     w22, #0                 // the carries
        mov     w23, #0                 // i
        mov     w2, #0                  // the carry into bit 0
1:      lsr     w0, w19, w23
        and     w0, w0, #1
        lsr     w1, w20, w23
        and     w1, w1, #1
        bl      full_adder
        lsl     w0, w0, w23
        orr     w21, w21, w0            // total |= S << i
        lsl     w3, w1, w23
        orr     w22, w22, w3            // carries |= C_out << i
        mov     w2, w1                  // the carry goes on to the next bit
        add     w23, w23, #1
        cmp     w23, #4
        b.ne    1b
        mov     w0, w21
        mov     w1, w22
        ldr     x23, [sp, #48]
        ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

// as_signed: x in w0.  The top bit counts as -8.
as_signed:
        sub     w1, w0, #16
        tst     w0, #8
        csel    w0, w1, w0, ne
        ret

// longest_run: carries in w0.  The most bits in a row that pass a carry on: the delay, in carry delays.
longest_run:
        mov     w1, #0                  // best
        mov     w2, #0                  // run
        mov     w3, #0                  // i
1:      lsr     w4, w0, w3
        and     w4, w4, #1
        add     w5, w2, #1
        cmp     w4, #0
        csel    w2, w5, wzr, ne         // run = carry ? run + 1 : 0
        cmp     w2, w1
        csel    w1, w2, w1, gt
        add     w3, w3, #1
        cmp     w3, #4
        b.ne    1b
        mov     w0, w1
        ret

// bits4: x in w0, out at x1.  Writes x as four binary digits and a terminating 0.
bits4:
        mov     w2, #3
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
        sub     sp, sp, #144
        stp     x29, x30, [sp, #48]     // [sp] to [sp, #40]: printf arguments past the eighth
        add     x29, sp, #48
        stp     x19, x20, [sp, #64]
        stp     x21, x22, [sp, #80]
        stp     x23, x24, [sp, #96]
        // [sp, #112], [sp, #120], [sp, #128]: the texts a, b and c

        mov     x19, #0
.Lneg:
        lad     x0, values
        ldr     w20, [x0, x19, lsl #2]  // x
        mvn     w0, w20
        and     w0, w0, #15             // invert every bit ...
        mov     w1, #1                  // ... then add 1
        bl      ripple
        mov     w21, w0                 // -x
        mov     w0, w20
        add     x1, sp, #112
        bl      bits4
        mov     w0, w21
        add     x1, sp, #120
        bl      bits4
        mov     w0, w21
        bl      as_signed
        mov     w22, w0
        mov     w0, w20
        bl      as_signed
        mov     w3, w0
        mov     w5, w22
        add     x4, sp, #120
        mov     w2, w20
        add     x1, sp, #112
        lad     x0, fmt_neg
        bl      printf
        add     x19, x19, #1
        cmp     x19, #6
        b.ne    .Lneg

        mov     x19, #0
.Ladd:
        lad     x0, pairs
        add     x0, x0, x19, lsl #3
        ldp     w20, w21, [x0]          // x, y
        mov     w0, w20
        mov     w1, w21
        bl      ripple
        mov     w22, w0                 // s
        mov     w23, w1                 // carries
        mov     w0, w20
        add     x1, sp, #112
        bl      bits4
        mov     w0, w21
        add     x1, sp, #120
        bl      bits4
        mov     w0, w22
        add     x1, sp, #128
        bl      bits4
        mov     w0, w23
        bl      longest_run
        str     x0, [sp, #32]           // the carry chain
        lsr     w0, w23, #2
        lsr     w1, w23, #3
        eor     w0, w0, w1
        and     w0, w0, #1              // overflow: the carry into the top bit differs from the carry out
        str     x0, [sp, #24]
        mov     w0, w22
        bl      as_signed
        sxtw    x0, w0
        str     x0, [sp, #16]
        mov     w0, w21
        bl      as_signed
        sxtw    x0, w0
        str     x0, [sp, #8]
        mov     w0, w20
        bl      as_signed
        sxtw    x0, w0
        str     x0, [sp]
        lsr     w7, w23, #3
        and     w7, w7, #1              // the carry out
        mov     w6, w22
        mov     w5, w21
        mov     w4, w20
        add     x3, sp, #128
        add     x2, sp, #120
        add     x1, sp, #112
        lad     x0, fmt_add
        bl      printf
        add     x19, x19, #1
        cmp     x19, #6
        b.ne    .Ladd

        mov     w19, #4                 // n
.Lwidth:
        mov     w0, #200
        mul     w2, w19, w0
        mov     w1, w19
        lad     x0, fmt_ps
        bl      printf
        add     w19, w19, w19
        cmp     w19, #64
        b.le    .Lwidth

        mov     w0, #0
        ldp     x23, x24, [sp, #96]
        ldp     x21, x22, [sp, #80]
        ldp     x19, x20, [sp, #64]
        ldp     x29, x30, [sp, #48]
        add     sp, sp, #144
        ret

        .section .note.GNU-stack,"",%progbits
