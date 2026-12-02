/* Every two-input gate's truth table, Boolean identities checked on every input,
   and NOT, AND, OR and XOR built from NAND gates alone.
   AArch64 Linux, in the syntax of Jon's Arm Reference.  gcc main.s -o main -lm && ./main */

        .macro  lad reg, sym            // the address of a label
        adrp    \reg, \sym
        add     \reg, \reg, #:lo12:\sym
        .endm

        .section .rodata
fmt_head:   .asciz "A B  AND OR XOR NAND NOR XNOR\n"
fmt_row:    .asciz "%d %d   %d   %d   %d    %d    %d    %d\n"
fmt_holds:  .asciz "holds for %d of 8 inputs: %s\n"
fmt_built:  .asciz "%s: right on %d of 4 inputs\n"
rule0:      .asciz "A + 0 = A"
rule1:      .asciz "A . 1 = A"
rule2:      .asciz "A + not A = 1"
rule3:      .asciz "A . not A = 0"
rule4:      .asciz "A + A = A"
rule5:      .asciz "A + A B = A"
rule6:      .asciz "A + not A B = A + B"
rule7:      .asciz "A (B + C) = A B + A C"
rule8:      .asciz "not (A B) = not A + not B"
rule9:      .asciz "not (A + B) = not A . not B"
built0:     .asciz "NOT from 1 NAND"
built1:     .asciz "AND from 2 NANDs"
built2:     .asciz "OR from 3 NANDs"
built3:     .asciz "XOR from 4 NANDs"

        .section .data.rel.ro
        .align 3
names:      .xword rule0, rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9
builts:     .xword built0, built1, built2, built3

        .text
// nand: a in w0, b in w1.  1 - (a b).
nand:
        and     w0, w0, w1
        mov     w1, #1
        sub     w0, w1, w0
        ret

// rule: identity n in w0, tested at a in w1, b in w2, c in w3.  Returns 1 if it holds.
// Each case leaves its left side in w4 and its right side in w5.
rule:
        adr     x9, .Lcases
        ldrsw   x10, [x9, w0, uxtw #2]
        add     x9, x9, x10
        br      x9
.Lr0:   orr     w4, w1, wzr             // A + 0 = A
        mov     w5, w1
        b       .Lcompare
.Lr1:   and     w4, w1, #1              // A . 1 = A
        mov     w5, w1
        b       .Lcompare
.Lr2:   mov     w6, #1                  // A + not A = 1
        sub     w6, w6, w1
        orr     w4, w1, w6
        mov     w5, #1
        b       .Lcompare
.Lr3:   mov     w6, #1                  // A . not A = 0
        sub     w6, w6, w1
        and     w4, w1, w6
        mov     w5, #0
        b       .Lcompare
.Lr4:   orr     w4, w1, w1              // A + A = A
        mov     w5, w1
        b       .Lcompare
.Lr5:   and     w4, w1, w2              // A + A B = A
        orr     w4, w1, w4
        mov     w5, w1
        b       .Lcompare
.Lr6:   mov     w6, #1                  // A + not A B = A + B
        sub     w6, w6, w1
        and     w6, w6, w2
        orr     w4, w1, w6
        orr     w5, w1, w2
        b       .Lcompare
.Lr7:   orr     w4, w2, w3              // A (B + C) = A B + A C
        and     w4, w1, w4
        and     w5, w1, w2
        and     w6, w1, w3
        orr     w5, w5, w6
        b       .Lcompare
.Lr8:   and     w4, w1, w2              // not (A B) = not A + not B
        mov     w6, #1
        sub     w4, w6, w4
        sub     w5, w6, w1
        sub     w7, w6, w2
        orr     w5, w5, w7
        b       .Lcompare
.Lr9:   orr     w4, w1, w2              // not (A + B) = not A . not B
        mov     w6, #1
        sub     w4, w6, w4
        sub     w5, w6, w1
        sub     w7, w6, w2
        and     w5, w5, w7
.Lcompare:
        cmp     w4, w5
        cset    w0, eq
        ret
// The switch, as a table of each case's distance from the table.
        .align  2
.Lcases:
        .word   .Lr0 - .Lcases, .Lr1 - .Lcases, .Lr2 - .Lcases, .Lr3 - .Lcases, .Lr4 - .Lcases
        .word   .Lr5 - .Lcases, .Lr6 - .Lcases, .Lr7 - .Lcases, .Lr8 - .Lcases, .Lr9 - .Lcases

        .globl  main
main:
        sub     sp, sp, #96
        stp     x29, x30, [sp, #16]     // [sp]: the printf argument past the eighth
        add     x29, sp, #16
        stp     x19, x20, [sp, #32]
        stp     x21, x22, [sp, #48]
        stp     x23, x24, [sp, #64]
        stp     x25, x26, [sp, #80]

        lad     x0, fmt_head
        bl      printf
        mov     w19, #0                 // a
.La:
        mov     w20, #0                 // b
.Lb:
        eor     w0, w19, w20
        mov     w1, #1
        sub     w0, w1, w0
        str     x0, [sp]                // XNOR
        mov     w0, w19
        mov     w1, w20
        bl      nand
        mov     w6, w0                  // NAND
        orr     w7, w19, w20
        mov     w1, #1
        sub     w7, w1, w7              // NOR
        eor     w5, w19, w20            // XOR
        orr     w4, w19, w20            // OR
        and     w3, w19, w20            // AND
        mov     w2, w20
        mov     w1, w19
        lad     x0, fmt_row
        bl      printf
        add     w20, w20, #1
        cmp     w20, #1
        b.le    .Lb
        add     w19, w19, #1
        cmp     w19, #1
        b.le    .La

        mov     w19, #0                 // n
.Lrule:
        mov     w20, #0                 // how many inputs it holds for
        mov     w21, #0                 // k: the inputs a, b, c as its three bits
.Linput:
        mov     w0, w19
        ubfx    w1, w21, #2, #1
        ubfx    w2, w21, #1, #1
        and     w3, w21, #1
        bl      rule
        add     w20, w20, w0
        add     w21, w21, #1
        cmp     w21, #8
        b.ne    .Linput
        lad     x0, names
        ldr     x2, [x0, w19, uxtw #3]
        mov     w1, w20
        lad     x0, fmt_holds
        bl      printf
        add     w19, w19, #1
        cmp     w19, #10
        b.ne    .Lrule

// NAND alone: NOT is a NAND with its inputs joined; the rest follow.
        mov     w23, #0                 // matches for NOT
        mov     w24, #0                 // AND
        mov     w25, #0                 // OR
        mov     w26, #0                 // XOR
        mov     w19, #0                 // k
.Lnand:
        ubfx    w20, w19, #1, #1        // a
        and     w21, w19, #1            // b
        mov     w0, w20
        mov     w1, w21
        bl      nand
        mov     w22, w0                 // t = nand(a, b)
        mov     w0, w20
        mov     w1, w20
        bl      nand
        mov     w1, #1
        sub     w1, w1, w20
        cmp     w0, w1
        cinc    w23, w23, eq            // NOT: nand(a, a) == not a
        mov     w0, w22
        mov     w1, w22
        bl      nand
        and     w1, w20, w21
        cmp     w0, w1
        cinc    w24, w24, eq            // AND: nand(t, t) == a b
        mov     w0, w21
        mov     w1, w21
        bl      nand
        str     x0, [sp, #8]
        mov     w0, w20
        mov     w1, w20
        bl      nand
        ldr     x1, [sp, #8]
        bl      nand
        orr     w1, w20, w21
        cmp     w0, w1
        cinc    w25, w25, eq            // OR: nand(nand(a, a), nand(b, b)) == a + b
        mov     w0, w21
        mov     w1, w22
        bl      nand
        str     x0, [sp, #8]
        mov     w0, w20
        mov     w1, w22
        bl      nand
        ldr     x1, [sp, #8]
        bl      nand
        eor     w1, w20, w21
        cmp     w0, w1
        cinc    w26, w26, eq            // XOR: nand(nand(a, t), nand(b, t)) == a xor b
        add     w19, w19, #1
        cmp     w19, #4
        b.ne    .Lnand

        lad     x19, builts
        mov     w2, w23
        ldr     x1, [x19]
        lad     x0, fmt_built
        bl      printf
        mov     w2, w24
        ldr     x1, [x19, #8]
        lad     x0, fmt_built
        bl      printf
        mov     w2, w25
        ldr     x1, [x19, #16]
        lad     x0, fmt_built
        bl      printf
        mov     w2, w26
        ldr     x1, [x19, #24]
        lad     x0, fmt_built
        bl      printf

        mov     w0, #0
        ldp     x25, x26, [sp, #80]
        ldp     x23, x24, [sp, #64]
        ldp     x21, x22, [sp, #48]
        ldp     x19, x20, [sp, #32]
        ldp     x29, x30, [sp, #16]
        add     sp, sp, #96
        ret

        .section .note.GNU-stack,"",%progbits
