/* Poles of first- and second-order systems, their step responses, and the same poles sampled.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
signbit:    .quad 0x8000000000000000, 0
tau:        .double 0.5                 # s
gain:       .double 2.0
minus_one:  .double -1.0
one:        .double 1.0
w0:         .double 10.0                # rad/s
period:     .double 0.01                # a 10 ms sampling period, for z = e^(sT)
hundred:    .double 100.0
minus_pi:   .double -3.14159265358979323846
times:      .double 0.5, 1.0, 2.5
zetas:      .double 0.2, 0.7, 1.0, 2.0, -0.1
stable:     .asciz "stable"
unstable:   .asciz "unstable"
fmt_first:  .asciz "first order, K = %.0f, tau = %.1f s: one pole, at s = %.1f\n"
fmt_step:   .asciz "  step response at %.1f s: %.4f\n"
fmt_zeta:   .asciz "zeta %4.1f: "
fmt_under:  .asciz "s = %.3f +- %.3fj, overshoot %.1f%%"
fmt_over:   .asciz "s = %.3f and %.3f, no overshoot"
fmt_z:      .asciz "; |z| = %.4f, %s\n"

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 40                 # zeta, the real part, the imaginary part, sqrt(1 - zeta^2)

        movsd   xmm0, [rip + gain]
        movsd   xmm1, [rip + tau]
        movsd   xmm2, [rip + minus_one]
        divsd   xmm2, xmm1              # the pole, -1 / tau
        lea     rdi, [rip + fmt_first]
        mov     eax, 3
        call    printf@PLT

        xor     ebx, ebx
.Ltime:
        lea     rax, [rip + times]
        movsd   xmm0, [rax + rbx*8]
        xorpd   xmm0, [rip + signbit]
        divsd   xmm0, [rip + tau]
        call    exp@PLT
        movsd   xmm1, [rip + one]
        subsd   xmm1, xmm0
        mulsd   xmm1, [rip + gain]      # K (1 - e^(-t / tau))
        lea     rax, [rip + times]
        movsd   xmm0, [rax + rbx*8]
        lea     rdi, [rip + fmt_step]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Ltime

        xor     ebx, ebx
.Lzeta:
        lea     rax, [rip + zetas]
        movsd   xmm0, [rax + rbx*8]
        movsd   [rsp], xmm0             # zeta
        lea     rdi, [rip + fmt_zeta]
        mov     eax, 1
        call    printf@PLT
        movsd   xmm0, [rsp]
        movsd   xmm1, [rip + one]
        comisd  xmm1, xmm0
        jbe     .Lover                  # zeta < 1: two complex poles
        mulsd   xmm0, xmm0
        movsd   xmm2, [rip + one]
        subsd   xmm2, xmm0
        sqrtsd  xmm2, xmm2
        movsd   [rsp + 24], xmm2        # sqrt(1 - zeta^2)
        movsd   xmm1, [rsp]
        xorpd   xmm1, [rip + signbit]
        mulsd   xmm1, [rip + w0]
        movsd   [rsp + 8], xmm1         # re = -zeta w0
        mulsd   xmm2, [rip + w0]
        movsd   [rsp + 16], xmm2        # im = w0 sqrt(1 - zeta^2)
        movsd   xmm0, [rip + minus_pi]
        mulsd   xmm0, [rsp]
        divsd   xmm0, [rsp + 24]
        call    exp@PLT
        mulsd   xmm0, [rip + hundred]
        movsd   xmm2, xmm0              # the overshoot, %
        movsd   xmm0, [rsp + 8]
        movsd   xmm1, [rsp + 16]
        lea     rdi, [rip + fmt_under]
        mov     eax, 3
        call    printf@PLT
        jmp     .Lsampled
.Lover:                                 # zeta >= 1: two real poles
        mulsd   xmm0, xmm0
        subsd   xmm0, [rip + one]
        sqrtsd  xmm1, xmm0
        mulsd   xmm1, [rip + w0]        # root = w0 sqrt(zeta^2 - 1)
        movsd   xmm0, [rsp]
        xorpd   xmm0, [rip + signbit]
        mulsd   xmm0, [rip + w0]        # -zeta w0
        movsd   xmm2, xmm0
        addsd   xmm0, xmm1              # a
        subsd   xmm2, xmm1              # b
        movsd   [rsp + 8], xmm0         # the slower pole, whose z is the larger
        movsd   xmm1, xmm2
        lea     rdi, [rip + fmt_over]
        mov     eax, 2
        call    printf@PLT
.Lsampled:
        movsd   xmm0, [rsp + 8]
        mulsd   xmm0, [rip + period]
        call    exp@PLT                 # |z| = e^(re T)
        lea     rsi, [rip + unstable]
        lea     rax, [rip + stable]
        movsd   xmm1, [rip + one]
        comisd  xmm1, xmm0
        cmova   rsi, rax                # stable inside the unit circle
        lea     rdi, [rip + fmt_z]
        mov     eax, 1
        call    printf@PLT
        inc     ebx
        cmp     ebx, 5
        jne     .Lzeta

        xor     eax, eax
        add     rsp, 40
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
