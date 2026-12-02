/* An inductor's voltage and energy, the RL current rise, and an ideal transformer.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
signbit:    .quad 0x8000000000000000, 0 # flips the sign: negation
l10m:       .double 10e-3
delta_i:    .double 0.1
delta_t:    .double 1e-6
volts:      .double 12.0
ohms:       .double 10.0
l100m:      .double 100e-3
one:        .double 1.0
half:       .double 0.5
cases:      .double 230.0, 12.0, 4.0    # primary volts, secondary volts, load ohms
            .double 120.0, 5.0, 1.0
ten:        .double 10.0
eight:      .double 8.0
kilo:       .double 1e3
mega:       .double 1e6
fmt_v:      .asciz "10 mH whose %.0f mA stops in %.0f us: v = L di/dt = %.0f V\n"
fmt_tau:    .asciz "12 V across 10 ohm and 100 mH: tau = %.0f ms, current heads for %.2f A\n"
fmt_t:      .asciz "  t = %d tau: %.4f A, storing %.2f mJ\n"
fmt_tr:     .asciz "%.0f V to %.0f V: %.2f turns to 1; %.2f A out takes %.1f mA in; the %.0f ohm load looks like %.0f ohm\n"
fmt_spk:    .asciz "an 8 ohm speaker through a %.0f:1 transformer looks like %.0f ohm\n"

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 24                 # tau

        movsd   xmm0, [rip + delta_i]
        mulsd   xmm0, [rip + kilo]
        movsd   xmm1, [rip + delta_t]
        mulsd   xmm1, [rip + mega]
        movsd   xmm2, [rip + l10m]
        mulsd   xmm2, [rip + delta_i]
        divsd   xmm2, [rip + delta_t]   # v = L di/dt
        lea     rdi, [rip + fmt_v]
        mov     eax, 3
        call    printf@PLT

        movsd   xmm0, [rip + l100m]
        divsd   xmm0, [rip + ohms]
        movsd   [rsp], xmm0             # tau = L / R
        mulsd   xmm0, [rip + kilo]
        movsd   xmm1, [rip + volts]
        divsd   xmm1, [rip + ohms]      # the final current, V / R
        lea     rdi, [rip + fmt_tau]
        mov     eax, 2
        call    printf@PLT

        mov     ebx, 1                  # n
.Lstep:
        cvtsi2sd xmm0, ebx
        mulsd   xmm0, [rsp]             # t = n tau
        xorpd   xmm0, [rip + signbit]
        divsd   xmm0, [rsp]             # -t / tau
        call    exp@PLT
        movsd   xmm1, [rip + one]
        subsd   xmm1, xmm0
        movsd   xmm0, [rip + volts]
        divsd   xmm0, [rip + ohms]
        mulsd   xmm0, xmm1              # i = V / R (1 - e^(-t/tau))
        movsd   xmm1, [rip + half]
        mulsd   xmm1, [rip + l100m]
        mulsd   xmm1, xmm0
        mulsd   xmm1, xmm0
        mulsd   xmm1, [rip + kilo]      # L i^2 / 2, in mJ
        mov     esi, ebx
        lea     rdi, [rip + fmt_t]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 5
        jle     .Lstep

        xor     ebx, ebx
.Lcase:
        lea     rax, [rbx + rbx*2]
        lea     rcx, [rip + cases]
        lea     rcx, [rcx + rax*8]
        movsd   xmm0, [rcx]             # V_p
        movsd   xmm1, [rcx + 8]         # V_s
        movsd   xmm5, [rcx + 16]        # the load
        movapd  xmm2, xmm0
        divsd   xmm2, xmm1              # n = V_p / V_s, the turns ratio N_p / N_s
        movapd  xmm3, xmm1
        divsd   xmm3, xmm5              # i_s = V_s / load
        movapd  xmm4, xmm3
        divsd   xmm4, xmm2
        mulsd   xmm4, [rip + kilo]      # i_s / n, in mA
        movapd  xmm6, xmm2
        mulsd   xmm6, xmm2
        mulsd   xmm6, xmm5              # n^2 load, seen from the primary
        lea     rdi, [rip + fmt_tr]
        mov     eax, 7
        call    printf@PLT
        inc     ebx
        cmp     ebx, 2
        jne     .Lcase

        movsd   xmm0, [rip + ten]       # n
        movapd  xmm1, xmm0
        mulsd   xmm1, xmm0
        mulsd   xmm1, [rip + eight]
        lea     rdi, [rip + fmt_spk]
        mov     eax, 2
        call    printf@PLT

        xor     eax, eax
        add     rsp, 24
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
