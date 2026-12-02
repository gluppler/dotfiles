/* Inverting, non-inverting, summing and difference amplifiers, with ideal op-amps.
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
r100k:      .double 100e3
r90k:       .double 90e3
r10k:       .double 10e3
r5k:        .double 5e3
high:       .double 3.3                 // a logic 1
tenth:      .double 0.1                 // the shunt, in ohms
v12_1:      .double 12.1
amps:       .double 0.5, 1.0, 2.0
codes:      .word 0, 1, 2, 3, 8, 15
fmt_inv:    .asciz "inverting, 100k over 10k: gain %.1f, 0.25 V in gives %.2f V, input impedance 10k\n"
fmt_non:    .asciz "non-inverting, 90k over 10k: gain %.1f; the follower: gain %.1f\n"
fmt_dac:    .asciz "DAC code %2d (%s): %7.4f V\n"
fmt_shunt:  .asciz "%.1f A through 0.1 ohm, gain 100k / 10k: %.3f V\n"
fmt_rail:   .asciz "the same shunt on a 12 V rail, inputs 12.000 and 12.100 V: %.3f V\n"

        .text
// tidy: x in d0.  Rounding can leave a remainder such as -2e-15 where the answer is zero.
tidy:
        fabs    d1, d0
        ldd     d2, tiny
        movi    d3, #0
        fcmp    d1, d2
        fcsel   d0, d3, d0, mi
        ret

// inverting: v in d0, R_f in d1, R_in in d2.  v_out = -R_f / R_in v.
inverting:
        fneg    d1, d1
        fdiv    d1, d1, d2
        fmul    d0, d1, d0
        ret

// noninverting: v in d0, R_f in d1, R_g in d2.  v_out = (1 + R_f / R_g) v.
noninverting:
        fdiv    d1, d1, d2
        fmov    d2, #1.0
        fadd    d1, d2, d1
        fmul    d0, d1, d0
        ret

// difference: v1 in d0, v2 in d1, R1 in d2, R2 in d3.  v_out = R2 / R1 (v2 - v1).
difference:
        fdiv    d3, d3, d2
        fsub    d1, d1, d0
        fmul    d0, d3, d1
        ret

        .globl  main
main:
        stp     x29, x30, [sp, #-64]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]     // which code, the code
        str     x21, [sp, #32]          // bit
        str     d8, [sp, #40]           // one saved result
        // [sp, #48] the code's bits as text

        fmov    d0, #1.0
        ldd     d1, r100k
        ldd     d2, r10k
        bl      inverting
        fmov    d8, d0
        fmov    d0, #0.25
        ldd     d1, r100k
        ldd     d2, r10k
        bl      inverting
        fmov    d1, d0
        fmov    d0, d8
        lad     x0, fmt_inv
        bl      printf

        fmov    d0, #1.0
        ldd     d1, r90k
        ldd     d2, r10k
        bl      noninverting
        fmov    d8, d0
        fmov    d0, #1.0
        movi    d1, #0                  // the follower: no R_f
        ldd     d2, r10k
        bl      noninverting
        fmov    d1, d0
        fmov    d0, d8
        lad     x0, fmt_non
        bl      printf

// A 4-bit DAC: bit 3 through R, bit 2 through 2R, bit 1 through 4R, bit 0 through 8R, summed into R_f.
        strb    wzr, [sp, #52]          // ends the text of the bits
        mov     x19, #0
.Lcode:
        lad     x0, codes
        ldr     w20, [x0, x19, lsl #2]  // the code
        movi    d4, #0                  // the total current into the sum
        mov     w21, #0                 // bit
.Lbit:
        lsr     w2, w20, w21
        and     w2, w2, #1
        cbz     w2, 1f
        mov     w3, #8
        lsr     w3, w3, w21             // 1 << (3 - bit)
        scvtf   d1, w3
        ldd     d2, r10k
        fmul    d1, d2, d1
        ldd     d0, high
        fdiv    d0, d0, d1
        fadd    d4, d4, d0              // total += high / (R 2^(3 - bit))
1:      add     w2, w2, #48             // the digit, '0' or '1'
        mov     w3, #3
        sub     w3, w3, w21
        add     x4, sp, #48
        add     x4, x4, x3
        strb    w2, [x4]                // most significant first
        add     w21, w21, #1
        cmp     w21, #4
        b.ne    .Lbit
        ldd     d0, r5k
        fneg    d0, d0
        fmul    d0, d0, d4              // v_out = -R_f total
        bl      tidy
        add     x2, sp, #48
        mov     w1, w20
        lad     x0, fmt_dac
        bl      printf
        add     x19, x19, #1
        cmp     x19, #6
        b.ne    .Lcode

        mov     x19, #0
.Lshunt:
        lad     x0, amps
        ldr     d8, [x0, x19, lsl #3]
        ldd     d1, tenth
        fmul    d1, d8, d1              // across a 0.1 ohm shunt to ground
        movi    d0, #0
        ldd     d2, r10k
        ldd     d3, r100k
        bl      difference
        fmov    d1, d0
        fmov    d0, d8
        lad     x0, fmt_shunt
        bl      printf
        add     x19, x19, #1
        cmp     x19, #3
        b.ne    .Lshunt

        fmov    d0, #12.0
        ldd     d1, v12_1
        ldd     d2, r10k
        ldd     d3, r100k
        bl      difference
        lad     x0, fmt_rail
        bl      printf

        mov     w0, #0
        ldr     d8, [sp, #40]
        ldr     x21, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #64
        ret

        .section .note.GNU-stack,"",%progbits
