/* Servo pulses from a timer; stepper step angle and speed; the half-step coil sequence,
   forwards and in full steps backwards; and microstepping currents.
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
k_360:      .double 360.0
thousand:   .double 1000.0
runs:       .word 200, 1, 1000, 1, 1000, 16, 6400, 16   // steps a second, and microsteps a step
half:       .asciz "1000", "1100", "0100", "0110", "0010", "0011", "0001", "1001"  // coils A B /A /B, 5 bytes each
one_coil:   .asciz "one coil"
two_coils:  .asciz "two coils"
fmt_servo:  .asciz "servo: a 1 MHz timer counting to 20000 gives the 20 ms period\n"
fmt_compare: .asciz "  compare %d: a %.3f ms pulse, about %5.1f degrees\n"
fmt_stepper: .asciz "stepper: %d steps a revolution, %.1f degrees a step\n"
fmt_rpm:    .asciz "  %4d steps/s, m = %2d microsteps: %6.2f rpm\n"
fmt_half:   .asciz "half step %d: A B /A /B = %s, %s\n"
fmt_back:   .asciz "full steps backwards from 1100:"
fmt_word:   .asciz " %s"
newline:    .asciz "\n"
fmt_micro:  .asciz "  microstep %d: theta_e %5.2f, I_A %.4f A, I_B %.4f A, |I| %.4f A\n"

        .equ    STEPS, 200              // a revolution

        .text
// tidy: x in d0.  Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
tidy:
        fabs    d1, d0
        ldd     d2, tiny
        fmov    d3, xzr
        fcmp    d1, d2
        fcsel   d0, d3, d0, mi
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     d8, d9, [sp, #32]
        stp     d10, d11, [sp, #48]

        lad     x0, fmt_servo
        bl      printf
        mov     w19, #1000              // the pulse width, microseconds
.Lservo:
        ldd     d2, thousand
        scvtf   d0, w19
        fdiv    d0, d0, d2
        sub     w0, w19, #1500
        mov     w1, #90
        mul     w0, w0, w1
        scvtf   d1, w0
        fdiv    d1, d1, d2              // (width - 1500) 90 / 1000 degrees
        mov     w1, w19
        lad     x0, fmt_compare
        bl      printf
        add     w19, w19, #250
        cmp     w19, #2000
        b.le    .Lservo

        mov     w1, #STEPS
        scvtf   d1, w1
        ldd     d0, k_360
        fdiv    d0, d0, d1
        lad     x0, fmt_stepper
        bl      printf
        mov     x19, #0
.Lrun:
        lad     x0, runs
        add     x0, x0, x19, lsl #3
        ldp     w1, w2, [x0]            // f_step, m
        mov     w3, #60
        mul     w3, w1, w3
        scvtf   d0, w3
        mov     w3, #STEPS
        mul     w3, w2, w3
        scvtf   d1, w3
        fdiv    d0, d0, d1              // 60 f_step / (steps m)
        lad     x0, fmt_rpm
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lrun

        mov     x19, #0
.Lhalf:
        lad     x0, half
        add     x2, x19, x19, lsl #2
        add     x2, x0, x2              // HALF[k]
        lad     x3, one_coil
        lad     x4, two_coils
        tst     x19, #1
        csel    x3, x4, x3, ne
        mov     w1, w19
        lad     x0, fmt_half
        bl      printf
        add     x19, x19, #1
        cmp     x19, #8
        b.ne    .Lhalf

        lad     x0, fmt_back
        bl      printf
        mov     w19, #1                 // the phase, 1100
        mov     w20, #0
.Lback:
        add     w19, w19, #6            // back two half steps: full steps skip the one-coil states
        and     w19, w19, #7
        lad     x0, half
        add     x1, x19, x19, lsl #2
        add     x1, x0, x1
        lad     x0, fmt_word
        bl      printf
        add     w20, w20, #1
        cmp     w20, #4
        b.ne    .Lback
        lad     x0, newline
        bl      printf

// Eighth steps from one full step to the next: 0 to 90 electrical degrees, at 1 A.
        mov     w19, #0
.Lmicro:
        mov     w0, #90
        mul     w0, w19, w0
        scvtf   d0, w0
        fmov    d1, #8.0
        fdiv    d8, d0, d1              // the electrical angle, degrees
        ldd     d1, pi
        fmul    d0, d8, d1
        ldd     d1, k_180
        fdiv    d9, d0, d1
        fmov    d0, d9
        bl      cos
        fmov    d10, d0                 // I_A
        fmov    d0, d9
        bl      sin
        fmov    d11, d0                 // I_B
        fmov    d0, d10
        bl      tidy
        fmov    d1, d0
        fmul    d3, d10, d10
        fmul    d4, d11, d11
        fadd    d3, d3, d4
        fsqrt   d3, d3                  // |I|
        fmov    d2, d11
        fmov    d0, d8
        mov     w1, w19
        lad     x0, fmt_micro
        bl      printf
        add     w19, w19, #1
        cmp     w19, #8
        b.le    .Lmicro

        mov     w0, #0
        ldp     d10, d11, [sp, #48]
        ldp     d8, d9, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
