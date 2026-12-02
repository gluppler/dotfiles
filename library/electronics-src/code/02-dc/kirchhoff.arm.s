/* Kirchhoff's laws checked: the currents at a node, and the voltages round a loop.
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
node:       .double 3.0, -1.0, -2.0     // currents into one node, mA: positive in, negative out
resistors:  .double 1000.0, 2000.0, 3000.0
tiny:       .double 1e-9
thousand:   .double 1e3
fmt_node:   .asciz "node: %.1f mA in, %.1f mA and %.1f mA out, signed sum %.3f mA\n"
fmt_loop:   .asciz "loop: %.3f mA through %.0fk\n"
fmt_lift:   .asciz "  the battery lifts the walk to %.3f V\n"
fmt_drop:   .asciz "  R%d, %.0fk, drops %.3f V, leaving %.3f V\n"
fmt_back:   .asciz "  back at the start at %.3f V: the rises and drops sum to zero\n"

        .text
// tidy: x in d0.  Rounding can leave a remainder such as -4e-16 where the answer is zero;
// return zero for anything smaller than 1e-9 either way.
tidy:
        fabs    d1, d0
        ldd     d2, tiny
        movi    d3, #0
        fcmp    d1, d2
        fcsel   d0, d3, d0, mi
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        str     x19, [sp, #16]          // x19 the resistor
        // [sp, 24] current, [sp, 32] potential, [sp, 40] drop

        lad     x0, node
        movi    d0, #0                  // the signed sum, in order
        ldr     d1, [x0]
        fadd    d0, d0, d1
        ldr     d1, [x0, #8]
        fadd    d0, d0, d1
        ldr     d1, [x0, #16]
        fadd    d0, d0, d1
        bl      tidy
        fmov    d3, d0
        lad     x0, node
        ldp     d0, d1, [x0]
        ldr     d2, [x0, #16]
        fneg    d1, d1
        fneg    d2, d2
        lad     x0, fmt_node
        bl      printf

        lad     x0, resistors
        movi    d1, #0                  // total resistance of the loop
        ldr     d2, [x0]
        fadd    d1, d1, d2
        ldr     d2, [x0, #8]
        fadd    d1, d1, d2
        ldr     d2, [x0, #16]
        fadd    d1, d1, d2
        fmov    d0, #9.0                // battery
        fdiv    d0, d0, d1              // one loop, one current
        str     d0, [sp, #24]
        ldd     d2, thousand
        fmul    d0, d0, d2
        fdiv    d1, d1, d2
        lad     x0, fmt_loop
        bl      printf

        fmov    d0, #9.0
        str     d0, [sp, #32]           // the walk starts at the battery's top
        lad     x0, fmt_lift
        bl      printf

        mov     x19, #0
.Lwalk:
        lad     x0, resistors
        ldr     d1, [x0, x19, lsl #3]
        ldr     d2, [sp, #24]
        fmul    d2, d2, d1              // drop = current R
        ldr     d0, [sp, #32]
        fsub    d0, d0, d2
        str     d0, [sp, #32]           // potential -= drop
        str     d2, [sp, #40]
        bl      tidy
        fmov    d2, d0                  // potential, tidied
        ldr     d1, [sp, #40]           // drop
        lad     x0, resistors
        ldr     d0, [x0, x19, lsl #3]
        ldd     d3, thousand
        fdiv    d0, d0, d3              // in kilohms
        add     w1, w19, #1
        lad     x0, fmt_drop
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lwalk

        ldr     d0, [sp, #32]
        bl      tidy
        lad     x0, fmt_back
        bl      printf

        mov     w0, #0
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
