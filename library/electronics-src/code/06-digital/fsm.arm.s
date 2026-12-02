/* A traffic light as a state machine, run from a 32-bit millisecond clock that wraps round.
   AArch64 Linux, in the syntax of Jon's Arm Reference.  gcc main.s -o main -lm && ./main */

        .macro  lad reg, sym            // the address of a label
        adrp    \reg, \sym
        add     \reg, \reg, #:lo12:\sym
        .endm

        .section .rodata
green:      .asciz "GREEN"
yellow:     .asciz "YELLOW"
red:        .asciz "RED"
fmt_start:  .asciz "clock starts at %u, ten seconds before it wraps\n"
fmt_step:   .asciz "after %6u ms (clock %10u): %s\n"

// The table, one 16-byte step per state (0 GREEN, 1 YELLOW, 2 RED): the next state, how long
// this one lasts in ms, and its name.
        .section .data.rel.ro
        .align 3
table:      .word 1, 30000
            .xword green
            .word 2, 4000
            .xword yellow
            .word 0, 30000
            .xword red

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]
        str     x23, [sp, #48]

        mov     w19, #-10000            // UINT32_MAX - 9999: the clock wraps to 0 ten seconds in
        mov     w1, w19
        lad     x0, fmt_start
        bl      printf
        lad     x23, table
        mov     w20, #0                 // now: GREEN
        mov     w21, w19                // since
        mov     w22, #1                 // t
.Ltick:
        add     w0, w19, w22            // ms = start + t, wrapping as a hardware counter does
        sub     w1, w0, w21             // unsigned: the elapsed time stays right across the wrap
        add     x2, x23, w20, uxtw #4   // this state's step
        ldr     w3, [x2, #4]
        cmp     w1, w3
        b.lo    1f
        ldr     w20, [x2]               // the next state
        mov     w21, w0                 // since = ms
        add     x2, x23, w20, uxtw #4
        ldr     x3, [x2, #8]            // its name
        mov     w2, w0
        mov     w1, w22
        lad     x0, fmt_step
        bl      printf
1:      add     w22, w22, #1
        mov     w0, #0x22e0
        movk    w0, #0x2, lsl #16       // 140000
        cmp     w22, w0
        b.ls    .Ltick

        mov     w0, #0
        ldr     x23, [sp, #48]
        ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
