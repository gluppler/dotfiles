/* ADC steps and codes, and the quantisation noise of an ideal converter measured on a sine.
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
vref:       .double 3.3
thousand:   .double 1e3
k_602:      .double 6.02
k_176:      .double 1.76
steps12:    .double 4096.0
inputs:     .double 0.0, 1.0, 1.65, 3.2995
two_pi:     .double 6.283185307179586476925286766559
f_sig:      .double 0.0123456789        // the sine's frequency, in cycles per sample
widths:     .word 8, 10, 12, 16
tests:      .word 4, 8, 12
fmt_width:  .asciz "%2d bits: %5d steps, LSB %8.4f mV, ideal SNR %5.1f dB\n"
fmt_code:   .asciz "12 bits, %.4f V in: code %4d, reading back %.4f V\n"
fmt_sine:   .asciz "%2d bits on a sine: measured SNR %5.1f dB, 6.02 N + 1.76 = %5.1f dB\n"

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-96]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]
        stp     d8, d9, [sp, #48]
        stp     d10, d11, [sp, #64]
        stp     d12, d13, [sp, #80]

        lad     x19, widths
        mov     x20, #0
.Lwidth:
        ldr     w21, [x19, x20, lsl #2] // bits
        mov     w2, #1
        lsl     w2, w2, w21             // 2^bits steps
        scvtf   d1, w2
        ldd     d0, vref
        fdiv    d0, d0, d1              // the LSB
        ldd     d1, thousand
        fmul    d0, d0, d1              // in mV
        scvtf   d1, w21
        ldd     d2, k_602
        fmul    d1, d1, d2
        ldd     d2, k_176
        fadd    d1, d1, d2              // the ideal SNR, 6.02 N + 1.76 dB
        mov     w1, w21
        lad     x0, fmt_width
        bl      printf
        add     x20, x20, #1
        cmp     x20, #4
        b.ne    .Lwidth

        ldd     d8, vref
        ldd     d0, steps12
        fdiv    d8, d8, d0              // the LSB at 12 bits
        lad     x19, inputs
        mov     x20, #0
.Lcode:
        ldr     d9, [x19, x20, lsl #3]  // the input
        fdiv    d0, d9, d8
        fmov    d1, #0.5
        fadd    d0, d0, d1
        frintm  d0, d0                  // floor: to the nearest step
        fcvtzs  w21, d0                 // the code
        scvtf   d1, w21
        fmul    d1, d1, d8              // read back
        fmov    d0, d9
        mov     w1, w21
        lad     x0, fmt_code
        bl      printf
        add     x20, x20, #1
        cmp     x20, #4
        b.ne    .Lcode

// Quantise a full-scale sine, then compare the error's power with the signal's.
        ldd     d13, two_pi
        ldd     d0, f_sig
        fmul    d13, d13, d0            // 2 pi f, radians per sample
        lad     x19, tests
        mov     x20, #0
.Ltest:
        ldr     w21, [x19, x20, lsl #2] // bits
        mov     w0, #1
        lsl     w0, w0, w21
        sub     w0, w0, #1
        scvtf   d8, w0                  // top = 2^bits - 1
        fmov    d0, #2.0
        fdiv    d9, d8, d0              // top / 2, the sine's centre
        fmov    d10, xzr                // signal
        fmov    d11, xzr                // noise
        mov     w22, #0                 // n
.Lsample:
        scvtf   d0, w22
        fmul    d0, d13, d0
        bl      sin
        fmov    d1, #1.0
        fadd    d0, d0, d1
        fmov    d1, #2.0
        fdiv    d0, d0, d1
        fmul    d12, d0, d8             // x = (sin + 1) / 2 top
        fmov    d1, #0.5
        fadd    d0, d12, d1
        frintm  d0, d0
        fsub    d0, d0, d12             // error = the nearest step - x
        fmul    d0, d0, d0
        fadd    d11, d11, d0            // noise += error^2
        fsub    d0, d12, d9
        fmul    d0, d0, d0
        fadd    d10, d10, d0            // signal += (x - top / 2)^2
        add     w22, w22, #1
        mov     w0, #10000
        cmp     w22, w0
        b.ne    .Lsample
        fdiv    d0, d10, d11
        bl      log10
        fmov    d1, #10.0
        fmul    d0, d0, d1              // the measured SNR, dB
        scvtf   d1, w21
        ldd     d2, k_602
        fmul    d1, d1, d2
        ldd     d2, k_176
        fadd    d1, d1, d2
        mov     w1, w21
        lad     x0, fmt_sine
        bl      printf
        add     x20, x20, #1
        cmp     x20, #3
        b.ne    .Ltest

        mov     w0, #0
        ldp     d12, d13, [sp, #80]
        ldp     d10, d11, [sp, #64]
        ldp     d8, d9, [sp, #48]
        ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #96
        ret

        .section .note.GNU-stack,"",%progbits
