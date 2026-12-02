/* An integrator fed a square wave, stepped through time, and a differentiator that undoes it.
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
res:        .double 10e3
cap:        .double 100e-9
step:       .double 10e-6               // dt
tiny:       .double 1e-9
kilo:       .double 1e3
mega:       .double 1e6
fmt_head:   .asciz "RC %.0f ms; input +1 V for 2 ms, then -1 V for 2 ms; steps of %.0f us\n"
fmt_step:   .asciz "  %.1f ms: in %2.0f V, integrator %7.4f V, differentiator of that %7.4f V\n"

        .text
// tidy: x in d0.  Rounding can leave a remainder such as -4e-15 where the answer is zero.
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
        str     x19, [sp, #16]
        stp     d8, d9, [sp, #24]       // RC, the output
        stp     d10, d11, [sp, #40]     // v_in, the differentiator

        ldd     d0, res
        ldd     d1, cap
        fmul    d8, d0, d1              // RC
        movi    d9, #0                  // the integrator's output starts at 0
        ldd     d1, kilo
        fmul    d0, d8, d1
        ldd     d1, step
        ldd     d2, mega
        fmul    d1, d1, d2
        lad     x0, fmt_head
        bl      printf

        mov     w19, #1                 // k
.Lstep:
        fmov    d10, #1.0
        fmov    d0, #-1.0
        cmp     w19, #200
        fcsel   d10, d10, d0, le        // v_in: +1 V for 2 ms, then -1 V
        fmov    d1, d9                  // the output before this step
        ldd     d2, step
        fmul    d0, d10, d2
        fdiv    d0, d0, d8
        fsub    d9, d9, d0              // v_out -= v_in dt / RC: -(1/RC) times the integral of v_in
        mov     w3, #50
        udiv    w4, w19, w3
        msub    w4, w4, w3, w19         // k mod 50
        cbnz    w4, 1f                  // print every 50th step
        fneg    d0, d8
        fsub    d1, d9, d1
        fmul    d0, d0, d1
        fdiv    d11, d0, d2             // the differentiator: v = -RC dv_in/dt
        fmov    d0, d9
        bl      tidy
        fmov    d2, d0
        fmov    d3, d11
        fmov    d1, d10
        scvtf   d0, w19
        ldd     d4, step
        fmul    d0, d0, d4
        ldd     d4, kilo
        fmul    d0, d0, d4              // the time, in ms
        lad     x0, fmt_step
        bl      printf
1:      add     w19, w19, #1
        cmp     w19, #400
        b.le    .Lstep

        mov     w0, #0
        ldp     d10, d11, [sp, #40]
        ldp     d8, d9, [sp, #24]
        ldr     x19, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
