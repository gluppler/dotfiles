/* RC low-pass and high-pass filters swept through the corner frequency, and decibels.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
signbit:    .quad 0x8000000000000000, 0 # flips the sign: negation
pi:         .double 3.14159265358979323846
two:        .double 2.0
one:        .double 1.0
res:        .double 1.6e3
cap:        .double 100e-9
deg180:     .double 180.0
ninety:     .double 90.0
twenty:     .double 20.0
ten:        .double 10.0
fmt_fc:     .asciz "1.6k and 100 nF: f_c = %.1f Hz\n"
fmt_f:      .asciz "  %8.1f Hz: low-pass %8.3f dB at %6.1f deg, high-pass %8.3f dB at %5.1f deg\n"
fmt_ratio:  .asciz "ratio %.3f: %7.2f dB as voltages, %7.2f dB as powers\n"

        .data
        .align 8
freqs:      .double 10.0, 100.0, 0.0, 10e3, 100e3   # the middle one becomes f_c
ratios:     .double 2.0, 10.0, 0.5, 0.1, 0.0        # the last one becomes 1 / sqrt(2)

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 40                 # f, x, the angle, the low-pass dB, sqrt(1 + x^2)

        movsd   xmm0, [rip + two]
        mulsd   xmm0, [rip + pi]
        mulsd   xmm0, [rip + res]
        mulsd   xmm0, [rip + cap]
        movsd   xmm1, [rip + one]
        divsd   xmm1, xmm0              # f_c = 1 / (2 pi R C)
        movsd   [rip + freqs + 16], xmm1
        movapd  xmm0, xmm1
        lea     rdi, [rip + fmt_fc]
        mov     eax, 1
        call    printf@PLT

        xor     ebx, ebx
.Lfreq:
        lea     rax, [rip + freqs]
        movsd   xmm0, [rax + rbx*8]
        movsd   [rsp], xmm0             # f
        movsd   xmm1, [rip + two]
        mulsd   xmm1, [rip + pi]
        mulsd   xmm1, xmm0
        mulsd   xmm1, [rip + res]
        mulsd   xmm1, [rip + cap]
        movsd   [rsp + 8], xmm1         # x = omega R C, which is f / f_c
        movapd  xmm0, xmm1
        call    atan@PLT
        mulsd   xmm0, [rip + deg180]
        divsd   xmm0, [rip + pi]
        movsd   [rsp + 16], xmm0        # the angle, in degrees
        movsd   xmm1, [rsp + 8]
        movapd  xmm0, xmm1
        mulsd   xmm0, xmm1
        movsd   xmm1, [rip + one]
        addsd   xmm1, xmm0
        sqrtsd  xmm1, xmm1
        movsd   [rsp + 32], xmm1        # sqrt(1 + x^2)
        movsd   xmm0, [rip + one]
        divsd   xmm0, xmm1              # the low-pass gain
        call    log10@PLT
        mulsd   xmm0, [rip + twenty]
        movsd   [rsp + 24], xmm0        # in dB
        movsd   xmm0, [rsp + 8]
        divsd   xmm0, [rsp + 32]        # the high-pass gain
        call    log10@PLT
        mulsd   xmm0, [rip + twenty]
        movapd  xmm3, xmm0              # in dB
        movsd   xmm4, [rip + ninety]
        subsd   xmm4, [rsp + 16]        # the high-pass angle, 90 - angle
        movsd   xmm2, [rsp + 16]
        xorpd   xmm2, [rip + signbit]   # the low-pass angle, -angle
        movsd   xmm1, [rsp + 24]
        movsd   xmm0, [rsp]
        lea     rdi, [rip + fmt_f]
        mov     eax, 5
        call    printf@PLT
        inc     ebx
        cmp     ebx, 5
        jne     .Lfreq

        movsd   xmm0, [rip + two]
        sqrtsd  xmm0, xmm0
        movsd   xmm1, [rip + one]
        divsd   xmm1, xmm0
        movsd   [rip + ratios + 32], xmm1
        xor     ebx, ebx
.Lratio:
        lea     rax, [rip + ratios]
        movsd   xmm0, [rax + rbx*8]
        movsd   [rsp], xmm0
        call    log10@PLT
        movsd   xmm1, [rip + twenty]
        mulsd   xmm1, xmm0              # 20 log10 for voltages
        movsd   xmm2, [rip + ten]
        mulsd   xmm2, xmm0              # 10 log10 for powers
        movsd   xmm0, [rsp]
        lea     rdi, [rip + fmt_ratio]
        mov     eax, 3
        call    printf@PLT
        inc     ebx
        cmp     ebx, 5
        jne     .Lratio

        xor     eax, eax
        add     rsp, 40
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
