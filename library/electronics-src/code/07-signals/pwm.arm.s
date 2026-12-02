/* PWM from a timer: the counter top for a frequency, the compare value for a duty cycle,
   the average it delivers, and the RC filter that smooths it into a voltage.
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
f_clk:      .double 16e6
f_pwm:      .double 20e3
supply:     .double 3.3
mega:       .double 1e6
kilo:       .double 1e3
hundred:    .double 100.0
prescaled:  .double 16384.0             // 64 * 256 counts
two_pi:     .double 6.283185307179586476925286766559
r_ohms:     .double 10e3
c_farads:   .double 1e-6
duties:     .double 0.10, 0.25, 0.50, 0.90
freqs:      .double 1e3, 20e3
fmt_head:   .asciz "%.0f MHz clock, %.0f kHz PWM: count 0 to %d, %d counts a period\n"
fmt_duty:   .asciz "  D = %2.0f%%: compare %3d, high for %3d of %d counts, average %.3f V\n"
fmt_slow:   .asciz "an 8-bit timer with a prescaler of 64: %.1f Hz\n"
fmt_rc:     .asciz "RC filter 10k and 1 uF, cutoff %.1f Hz: at %2.0f kHz the ripple is about %7.3f mV\n"

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]

        ldd     d0, f_clk
        ldd     d1, f_pwm
        fdiv    d2, d0, d1
        fcvtzs  w19, d2
        sub     w19, w19, #1            // top: the counter runs from 0 to top, then starts again
        ldd     d2, mega
        fdiv    d0, d0, d2
        ldd     d2, kilo
        fdiv    d1, d1, d2
        mov     w1, w19
        add     w2, w19, #1
        lad     x0, fmt_head
        bl      printf

        mov     x20, #0
.Lduty:
        lad     x0, duties
        ldr     d0, [x0, x20, lsl #3]
        add     w1, w19, #1
        scvtf   d1, w1
        fmul    d0, d0, d1
        fmov    d1, #0.5
        fadd    d0, d0, d1
        fcvtzs  w21, d0                 // compare = D (top + 1), to the nearest count
        mov     w22, #0                 // high
        mov     w0, #0                  // count, over one period
1:      cmp     w0, w21
        cinc    w22, w22, lt            // the pin is high while count < compare
        add     w0, w0, #1
        cmp     w0, w19
        b.le    1b
        lad     x0, duties
        ldr     d0, [x0, x20, lsl #3]
        ldd     d1, hundred
        fmul    d0, d0, d1
        ldd     d1, supply
        scvtf   d2, w22
        fmul    d1, d1, d2
        add     w3, w19, #1
        scvtf   d2, w3
        fdiv    d1, d1, d2              // the average: supply high / (top + 1)
        mov     w2, w22
        mov     w1, w21
        lad     x0, fmt_duty
        bl      printf
        add     x20, x20, #1
        cmp     x20, #4
        b.ne    .Lduty

        ldd     d0, f_clk
        ldd     d1, prescaled
        fdiv    d0, d0, d1
        lad     x0, fmt_slow
        bl      printf

// Ripple of the filtered 50% PWM, valid while RC is much longer than a period.
        mov     x20, #0
.Lripple:
        lad     x0, freqs
        ldr     d3, [x0, x20, lsl #3]   // f
        ldd     d4, r_ohms
        ldd     d5, c_farads
        fmul    d2, d3, d4
        fmul    d2, d2, d5              // f R C
        ldd     d6, supply
        fmov    d7, #0.25
        fmul    d6, d6, d7
        fdiv    d6, d6, d2
        ldd     d7, kilo
        fmul    d2, d6, d7              // the ripple, mV
        fdiv    d1, d3, d7              // f, kHz
        ldd     d6, two_pi
        fmul    d6, d6, d4
        fmul    d6, d6, d5
        fmov    d0, #1.0
        fdiv    d0, d0, d6              // the cutoff, 1 / (2 pi R C)
        lad     x0, fmt_rc
        bl      printf
        add     x20, x20, #1
        cmp     x20, #2
        b.ne    .Lripple

        mov     w0, #0
        ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .section .note.GNU-stack,"",%progbits
