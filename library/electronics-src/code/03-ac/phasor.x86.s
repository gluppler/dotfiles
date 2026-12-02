/* Euler's formula summed from its series, and the impedance of R, L and C in series.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
signbit:    .quad 0x8000000000000000, 0 # flips the sign: negation
pi:         .double 3.14159265358979323846
two:        .double 2.0
three:      .double 3.0
one:        .double 1.0
deg180:     .double 180.0
res:        .double 100.0
ind:        .double 10e-6
cap:        .double 100e-9
freqs:      .double 1e3, 50e3, 500e3, 10e6
kilo:       .double 1e3
fmt_theta:  .asciz "theta %.4f: series %.6f + %.6fj, cos + j sin %.6f + %.6fj\n"
fmt_head:   .asciz "100 ohm, 10 uH and 100 nF in series:\n"
fmt_z:      .asciz "  %8.0f kHz: X_L %9.2f, X_C %9.2f, |Z| %9.2f ohm at %6.1f deg\n"

        .data
        .align 8
thetas:     .double 0.0, 1.0, 2.5       # the first becomes pi / 3

        .text
# euler: theta in xmm0, the number of terms in edi.  Returns e^(j theta) as re in xmm0, im in xmm1,
# summed as 1 + j theta + (j theta)^2 / 2! + ...; each term is the last times j theta / k.
euler:
        movsd   xmm2, [rip + one]       # re, the latest term
        xorpd   xmm3, xmm3              # im
        movapd  xmm4, xmm2              # the sum's real part
        xorpd   xmm5, xmm5              # its imaginary part
        mov     ecx, 1                  # k
1:      cmp     ecx, edi
        jge     2f
        cvtsi2sd xmm6, ecx
        movapd  xmm7, xmm3
        xorpd   xmm7, [rip + signbit]
        mulsd   xmm7, xmm0
        divsd   xmm7, xmm6              # next re = -im theta / k
        mulsd   xmm2, xmm0
        divsd   xmm2, xmm6              # next im = re theta / k
        movapd  xmm3, xmm2
        movapd  xmm2, xmm7
        addsd   xmm4, xmm2
        addsd   xmm5, xmm3
        inc     ecx
        jmp     1b
2:      movapd  xmm0, xmm4
        movapd  xmm1, xmm5
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 40                 # five saved values

        movsd   xmm0, [rip + pi]
        divsd   xmm0, [rip + three]
        movsd   [rip + thetas], xmm0
        xor     ebx, ebx
.Ltheta:
        lea     rax, [rip + thetas]
        movsd   xmm0, [rax + rbx*8]
        movsd   [rsp], xmm0             # theta
        mov     edi, 20
        call    euler
        movsd   [rsp + 8], xmm0
        movsd   [rsp + 16], xmm1
        movsd   xmm0, [rsp]
        call    cos@PLT
        movsd   [rsp + 24], xmm0
        movsd   xmm0, [rsp]
        call    sin@PLT
        movapd  xmm4, xmm0
        movsd   xmm3, [rsp + 24]
        movsd   xmm2, [rsp + 16]
        movsd   xmm1, [rsp + 8]
        movsd   xmm0, [rsp]
        lea     rdi, [rip + fmt_theta]
        mov     eax, 5
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Ltheta

        lea     rdi, [rip + fmt_head]
        xor     eax, eax
        call    printf@PLT

        xor     ebx, ebx
.Lfreq:
        lea     rax, [rip + freqs]
        movsd   xmm1, [rip + two]
        mulsd   xmm1, [rip + pi]
        mulsd   xmm1, [rax + rbx*8]     # omega = 2 pi f
        movapd  xmm0, xmm1
        mulsd   xmm0, [rip + ind]
        movsd   [rsp], xmm0             # X_L = omega L
        mulsd   xmm1, [rip + cap]
        movsd   xmm2, [rip + one]
        divsd   xmm2, xmm1
        movsd   [rsp + 8], xmm2         # X_C = 1 / (omega C)
        subsd   xmm0, xmm2
        movsd   [rsp + 16], xmm0        # Z = R + j (X_L - X_C)
        movapd  xmm1, xmm0
        movsd   xmm0, [rip + res]
        call    hypot@PLT
        movsd   [rsp + 24], xmm0        # |Z|
        movsd   xmm0, [rsp + 16]
        movsd   xmm1, [rip + res]
        call    atan2@PLT
        mulsd   xmm0, [rip + deg180]
        divsd   xmm0, [rip + pi]
        movapd  xmm4, xmm0              # its angle, in degrees
        movsd   xmm3, [rsp + 24]
        movsd   xmm2, [rsp + 8]
        movsd   xmm1, [rsp]
        lea     rax, [rip + freqs]
        movsd   xmm0, [rax + rbx*8]
        divsd   xmm0, [rip + kilo]
        lea     rdi, [rip + fmt_z]
        mov     eax, 5
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lfreq

        xor     eax, eax
        add     rsp, 40
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
