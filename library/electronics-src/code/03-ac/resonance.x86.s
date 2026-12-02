/* The resonant frequency, damping ratio and quality factor of a series RLC circuit.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff   # clears the sign bit: fabs
pi:         .double 3.14159265358979323846
one:        .double 1.0
two:        .double 2.0
ind:        .double 10e-6
cap:        .double 100e-9
kilo:       .double 1e3
tiny:       .double 1e-9
rs:         .double 1.0, 5.0, 20.0, 50.0
fmt_f0:     .asciz "10 uH and 100 nF: omega_0 %.0f rad/s, f_0 %.3f kHz, sqrt(L/C) %.2f ohm\n"
fmt_ring:   .asciz "  R %4.0f ohm: zeta %.3f, Q %6.2f, bandwidth %7.3f kHz, rings at %.3f kHz\n"
fmt_crit:   .asciz "  R %4.0f ohm: zeta %.3f, Q %6.2f, bandwidth %7.3f kHz, critically damped\n"
fmt_over:   .asciz "  R %4.0f ohm: zeta %.3f, Q %6.2f, bandwidth %7.3f kHz, overdamped\n"

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 24                 # f_0

        movsd   xmm0, [rip + ind]
        mulsd   xmm0, [rip + cap]
        sqrtsd  xmm0, xmm0
        movsd   xmm1, [rip + one]
        divsd   xmm1, xmm0
        movapd  xmm0, xmm1              # omega_0 = 1 / sqrt(L C)
        movsd   xmm2, [rip + two]
        mulsd   xmm2, [rip + pi]
        divsd   xmm1, xmm2
        movsd   [rsp], xmm1             # f_0 = omega_0 / (2 pi)
        divsd   xmm1, [rip + kilo]
        movsd   xmm2, [rip + ind]
        divsd   xmm2, [rip + cap]
        sqrtsd  xmm2, xmm2              # sqrt(L / C), the characteristic impedance
        lea     rdi, [rip + fmt_f0]
        mov     eax, 3
        call    printf@PLT

        xor     ebx, ebx
.Lr:
        lea     rax, [rip + rs]
        movsd   xmm0, [rax + rbx*8]     # R
        movapd  xmm1, xmm0
        divsd   xmm1, [rip + two]
        movsd   xmm5, [rip + cap]
        divsd   xmm5, [rip + ind]
        sqrtsd  xmm5, xmm5
        mulsd   xmm1, xmm5              # zeta = R / 2 sqrt(C / L)
        movsd   xmm2, [rip + two]
        mulsd   xmm2, xmm1
        movsd   xmm5, [rip + one]
        divsd   xmm5, xmm2
        movapd  xmm2, xmm5              # Q = 1 / (2 zeta)
        movsd   xmm3, [rsp]
        divsd   xmm3, xmm2
        divsd   xmm3, [rip + kilo]      # bandwidth f_0 / Q, in kHz
        movapd  xmm5, xmm1
        subsd   xmm5, [rip + one]
        andpd   xmm5, [rip + absmask]
        lea     rdi, [rip + fmt_crit]
        mov     eax, 4
        comisd  xmm5, [rip + tiny]
        jb      1f                      # |zeta - 1| < 1e-9: critically damped
        lea     rdi, [rip + fmt_over]
        comisd  xmm1, [rip + one]
        jae     1f                      # zeta > 1: overdamped
        movapd  xmm4, xmm1              # under 1, it rings at f_0 sqrt(1 - zeta^2)
        mulsd   xmm4, xmm1
        movsd   xmm5, [rip + one]
        subsd   xmm5, xmm4
        sqrtsd  xmm5, xmm5
        movsd   xmm4, [rsp]
        mulsd   xmm4, xmm5
        divsd   xmm4, [rip + kilo]
        lea     rdi, [rip + fmt_ring]
        mov     eax, 5
1:      call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lr

        xor     eax, eax
        add     rsp, 24
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
