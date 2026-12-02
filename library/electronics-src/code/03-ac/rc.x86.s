/* An RC circuit charging and discharging, step by time constant, and the time to reach a threshold.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
signbit:    .quad 0x8000000000000000, 0 # flips the sign: negation
res:        .double 10e3
cap:        .double 100e-6
volts:      .double 5.0
one:        .double 1.0
hundred:    .double 100.0
kilo:       .double 1e3
thresholds: .double 1.0, 2.5, 4.0
fmt_tau:    .asciz "10k and 100 uF from %.0f V: tau = %.2f s, first current %.2f mA\n"
fmt_t:      .asciz "  t = %d tau: charged to %.3f V (%.1f%%), %.3f V left discharging (%.1f%%), current %.4f mA\n"
fmt_th:     .asciz "  reaches %.1f V after %.3f s\n"

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 24                 # tau, and one threshold

        movsd   xmm1, [rip + res]
        mulsd   xmm1, [rip + cap]
        movsd   [rsp], xmm1             # tau = R C
        movsd   xmm0, [rip + volts]
        movsd   xmm2, [rip + volts]
        divsd   xmm2, [rip + res]
        mulsd   xmm2, [rip + kilo]      # the first current, V / R
        lea     rdi, [rip + fmt_tau]
        mov     eax, 3
        call    printf@PLT

        mov     ebx, 1                  # n
.Lstep:
        cvtsi2sd xmm0, ebx
        mulsd   xmm0, [rsp]             # t = n tau
        xorpd   xmm0, [rip + signbit]
        divsd   xmm0, [rsp]
        call    exp@PLT                 # fall = e^(-t/tau)
        movsd   xmm1, [rip + one]
        subsd   xmm1, xmm0
        mulsd   xmm1, [rip + volts]     # up = V (1 - fall)
        movapd  xmm2, xmm1
        divsd   xmm2, [rip + volts]
        mulsd   xmm2, [rip + hundred]   # per cent charged
        movsd   xmm3, [rip + volts]
        mulsd   xmm3, xmm0              # left while discharging
        movapd  xmm4, xmm0
        mulsd   xmm4, [rip + hundred]   # per cent left
        movsd   xmm5, [rip + volts]
        divsd   xmm5, [rip + res]
        mulsd   xmm5, xmm0
        mulsd   xmm5, [rip + kilo]      # the current, V / R fall, in mA
        movapd  xmm0, xmm1
        movapd  xmm1, xmm2
        movapd  xmm2, xmm3
        movapd  xmm3, xmm4
        movapd  xmm4, xmm5
        mov     esi, ebx
        lea     rdi, [rip + fmt_t]
        mov     eax, 5
        call    printf@PLT
        inc     ebx
        cmp     ebx, 5
        jle     .Lstep

        xor     ebx, ebx
.Lth:   # Solve V (1 - e^(-t/tau)) = v_th for t.
        lea     rax, [rip + thresholds]
        movsd   xmm1, [rax + rbx*8]
        movsd   [rsp + 8], xmm1
        divsd   xmm1, [rip + volts]
        movsd   xmm0, [rip + one]
        subsd   xmm0, xmm1
        call    log@PLT
        movsd   xmm1, [rsp]
        xorpd   xmm1, [rip + signbit]
        mulsd   xmm1, xmm0              # t = -tau ln(1 - v_th / V)
        movsd   xmm0, [rsp + 8]
        lea     rdi, [rip + fmt_th]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lth

        xor     eax, eax
        add     rsp, 24
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
