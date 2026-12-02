/* An inverting low-pass filter with gain, and Sallen-Key second-order low-pass filters.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff   # clears the sign bit: fabs
pi:         .double 3.14159265358979323846
one:        .double 1.0
two:        .double 2.0
twenty:     .double 20.0
minus_ten:  .double -10.0
tiny:       .double 1e-9
r_in:       .double 10e3
r_f:        .double 100e3
c_f:        .double 1.6e-9
ratio_f:    .double 0.1, 1.0, 10.0      # f / f_c
r10k:       .double 10e3                # R1 and R2 of the Sallen-Key
caps:       .double 10e-9, 10e-9        # C1, C2
            .double 20e-9, 10e-9
            .double 40e-9, 10e-9
ratios:     .double 0.5, 1.0, 2.0, 10.0
giga:       .double 1e9
fmt_inv:    .asciz "inverting low-pass, 100k over 10k with 1.6 nF: gain %.0f, f_c %.1f Hz\n"
fmt_near:   .asciz "  %7.1f Hz: gain %6.3f, %6.2f dB\n"
fmt_sk:     .asciz "Sallen-Key, 10k and 10k, C1 %.0f nF, C2 %.0f nF: f_c %.1f Hz, Q %.3f\n"
fmt_at:     .asciz "    at %4.1f f_c: %7.2f dB\n"

        .text
# tidy: x in xmm0.  Rounding can leave a remainder such as -2e-15 where the answer is zero.
tidy:
        movapd  xmm1, xmm0
        andpd   xmm1, [rip + absmask]
        comisd  xmm1, [rip + tiny]
        jae     1f
        xorpd   xmm0, xmm0
1:      ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        sub     rsp, 32                 # f_c, the gain, Q, x

        movsd   xmm1, [rip + two]
        mulsd   xmm1, [rip + pi]
        mulsd   xmm1, [rip + r_f]
        mulsd   xmm1, [rip + c_f]
        movsd   xmm0, [rip + one]
        divsd   xmm0, xmm1
        movsd   [rsp], xmm0             # f_c = 1 / (2 pi R_f C_f)
        movapd  xmm1, xmm0
        movsd   xmm0, [rip + r_f]
        divsd   xmm0, [rip + r_in]
        lea     rdi, [rip + fmt_inv]
        mov     eax, 2
        call    printf@PLT

        xor     ebx, ebx
.Lnear:
        lea     rax, [rip + ratio_f]
        movsd   xmm1, [rax + rbx*8]
        mulsd   xmm1, xmm1
        movsd   xmm2, [rip + one]
        addsd   xmm2, xmm1
        sqrtsd  xmm2, xmm2
        movsd   xmm0, [rip + r_f]
        divsd   xmm0, [rip + r_in]
        divsd   xmm0, xmm2              # |H| = R_f / R_in / sqrt(1 + (f / f_c)^2)
        movsd   [rsp + 8], xmm0
        call    log10@PLT
        mulsd   xmm0, [rip + twenty]
        movapd  xmm2, xmm0
        movsd   xmm1, [rsp + 8]
        lea     rax, [rip + ratio_f]
        movsd   xmm0, [rax + rbx*8]
        mulsd   xmm0, [rsp]
        lea     rdi, [rip + fmt_near]
        mov     eax, 3
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lnear

        xor     ebx, ebx
.Lsk:
        mov     rax, rbx
        shl     rax, 4
        lea     rcx, [rip + caps]
        add     rcx, rax                # C1, C2
        movsd   xmm1, [rip + r10k]
        mulsd   xmm1, [rip + r10k]
        mulsd   xmm1, [rcx]
        mulsd   xmm1, [rcx + 8]
        sqrtsd  xmm1, xmm1              # sqrt(R1 R2 C1 C2)
        movsd   xmm2, [rip + r10k]
        addsd   xmm2, [rip + r10k]
        mulsd   xmm2, [rcx + 8]
        movapd  xmm3, xmm1
        divsd   xmm3, xmm2              # Q = sqrt(R1 R2 C1 C2) / (C2 (R1 + R2))
        movsd   [rsp + 16], xmm3
        movsd   xmm2, [rip + two]
        mulsd   xmm2, [rip + pi]
        mulsd   xmm2, xmm1
        movsd   xmm4, [rip + one]
        divsd   xmm4, xmm2
        movapd  xmm2, xmm4              # f_c = 1 / (2 pi sqrt(R1 R2 C1 C2))
        movsd   xmm0, [rcx]
        mulsd   xmm0, [rip + giga]
        movsd   xmm1, [rcx + 8]
        mulsd   xmm1, [rip + giga]
        lea     rdi, [rip + fmt_sk]
        mov     eax, 4
        call    printf@PLT
        xor     r12d, r12d
.Lratio:
        lea     rax, [rip + ratios]
        movsd   xmm0, [rax + r12*8]     # x = f / f_c
        movsd   [rsp + 24], xmm0
        movapd  xmm1, xmm0
        mulsd   xmm1, xmm0
        movsd   xmm2, [rip + one]
        subsd   xmm2, xmm1              # re = 1 - x^2
        divsd   xmm0, [rsp + 16]        # im = x / Q, as H = 1 / (1 - x^2 + j x / Q)
        mulsd   xmm2, xmm2
        mulsd   xmm0, xmm0
        addsd   xmm0, xmm2
        call    log10@PLT
        mulsd   xmm0, [rip + minus_ten]
        call    tidy
        movapd  xmm1, xmm0
        movsd   xmm0, [rsp + 24]
        lea     rdi, [rip + fmt_at]
        mov     eax, 2
        call    printf@PLT
        inc     r12d
        cmp     r12d, 4
        jne     .Lratio
        inc     ebx
        cmp     ebx, 3
        jne     .Lsk

        xor     eax, eax
        add     rsp, 32
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
