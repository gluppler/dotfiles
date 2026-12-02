/* Noise margins of four logic families, and which family can safely drive which.
   AArch64 Linux, in the syntax of Jon's Arm Reference.  gcc main.s -o main -lm && ./main */

        .macro  lad reg, sym            // the address of a label
        adrp    \reg, \sym
        add     \reg, \reg, #:lo12:\sym
        .endm

        .section .rodata
ttl:        .asciz "TTL (74LS), 5 V"
ttl_s:      .asciz "74LS"
hc:         .asciz "CMOS (74HC), 5 V"
hc_s:       .asciz "74HC"
lv33:       .asciz "LVCMOS, 3.3 V"
lv33_s:     .asciz "3.3V"
lv18:       .asciz "LVCMOS, 1.8 V"
lv18_s:     .asciz "1.8V"
over:       .asciz "over"
ok:         .asciz "ok"
no:         .asciz "no"
comma:      .asciz ", "
empty:      .asciz ""
fmt_nm:     .asciz "%-16s: NM_H = V_OH - V_IH = %4d mV, NM_L = V_IL - V_OL = %4d mV\n"
fmt_key:    .asciz "over: a higher supply than the input's; no: the levels do not meet\n"
fmt_drives: .asciz "%s drives: "
fmt_pair:   .asciz "%s%s %s"
fmt_nl:     .asciz "\n"

// A family is 40 bytes: its name, a short name, then in millivolts the supply,
// V_IL, V_IH, V_OL and V_OH, and 4 bytes of padding.
        .equ    NAME, 0
        .equ    ABBREV, 8
        .equ    SUPPLY, 16
        .equ    VIL, 20
        .equ    VIH, 24
        .equ    VOL, 28
        .equ    VOH, 32
        .section .data.rel.ro
        .align 3
families:   .xword ttl, ttl_s
            .word 5000, 800, 2000, 500, 2700, 0
            .xword hc, hc_s
            .word 5000, 1500, 3500, 100, 4400, 0
            .xword lv33, lv33_s
            .word 3300, 800, 2000, 400, 2400, 0
            .xword lv18, lv18_s
            .word 1800, 630, 1170, 450, 1350, 0

        .text
        .globl  main
main:
        stp     x29, x30, [sp, #-48]!
        mov     x29, sp
        stp     x19, x20, [sp, #16]
        stp     x21, x22, [sp, #32]

        lad     x22, families
        mov     x19, #0
.Lmargins:
        mov     x0, #40
        madd    x20, x19, x0, x22       // this family
        ldr     w2, [x20, #VOH]
        ldr     w0, [x20, #VIH]
        sub     w2, w2, w0              // NM_H = V_OH - V_IH
        ldr     w3, [x20, #VIL]
        ldr     w0, [x20, #VOL]
        sub     w3, w3, w0              // NM_L = V_IL - V_OL
        ldr     x1, [x20, #NAME]
        lad     x0, fmt_nm
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lmargins
        lad     x0, fmt_key
        bl      printf

        mov     x19, #0                 // the driving family
.Lout:
        mov     x0, #40
        madd    x20, x19, x0, x22
        ldr     x1, [x20, #ABBREV]
        lad     x0, fmt_drives
        bl      printf
        mov     x21, #0                 // the driven family
.Lin:
        mov     x0, #40
        madd    x4, x21, x0, x22
        lad     x3, over
        ldr     w5, [x20, #SUPPLY]
        ldr     w6, [x4, #SUPPLY]
        cmp     w5, w6
        b.gt    1f                      // a higher supply than the input's
        lad     x3, no
        ldr     w5, [x20, #VOH]
        ldr     w6, [x4, #VIH]
        cmp     w5, w6
        b.lt    1f                      // its high is not high enough
        ldr     w5, [x20, #VOL]
        ldr     w6, [x4, #VIL]
        cmp     w5, w6
        b.gt    1f                      // its low is not low enough
        lad     x3, ok
1:      ldr     x2, [x4, #ABBREV]
        lad     x1, comma
        lad     x0, empty
        cmp     x21, #0
        csel    x1, x0, x1, eq          // no comma before the first
        lad     x0, fmt_pair
        bl      printf
        add     x21, x21, #1
        cmp     x21, #4
        b.ne    .Lin
        lad     x0, fmt_nl
        bl      printf
        add     x19, x19, #1
        cmp     x19, #4
        b.ne    .Lout

        mov     w0, #0
        ldp     x21, x22, [sp, #32]
        ldp     x19, x20, [sp, #16]
        ldp     x29, x30, [sp], #48
        ret

        .section .note.GNU-stack,"",%progbits
