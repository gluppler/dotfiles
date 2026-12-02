/* Schmitt trigger thresholds, and a noisy signal through a plain comparator and a Schmitt trigger.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
signbit:    .quad 0x8000000000000000, 0 # flips the sign: negation
r1:         .double 10e3
r2:         .double 100e3
vsat:       .double 12.0
minus_vsat: .double -12.0
two:        .double 2.0
minus_two:  .double -2.0
six:        .double 6.0
slope:      .double 0.02                # volts a sample
two31:      .double 2147483648.0
half:       .double 0.5
one:        .double 1.0
fmt_th:     .asciz "R1 10k, R2 100k, output +-%.0f V: thresholds +-%.2f V, hysteresis %.2f V\n"
fmt_plain:  .asciz "plain comparator: %d switches\n"
fmt_sch:    .asciz "Schmitt trigger: %d switches, at samples "
fmt_first:  .asciz "%d"
fmt_next:   .asciz ", %d"
fmt_nl:     .asciz "\n"

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        push    r14
        sub     rsp, 80                 # when[16], the samples where the Schmitt trigger switched; V_t

        movsd   xmm1, [rip + r1]
        divsd   xmm1, [rip + r2]
        mulsd   xmm1, [rip + vsat]
        movsd   [rsp + 64], xmm1        # V_t = R1 / R2 V_sat
        movsd   xmm2, [rip + two]
        mulsd   xmm2, xmm1
        movsd   xmm0, [rip + vsat]
        lea     rdi, [rip + fmt_th]
        mov     eax, 3
        call    printf@PLT

        mov     r12d, 1                 # the generator's seed
        movsd   xmm4, [rip + minus_vsat] # the plain comparator's output
        movsd   xmm5, [rip + minus_vsat] # the Schmitt trigger's
        movsd   xmm6, [rsp + 64]        # V_t
        movapd  xmm7, xmm6
        xorpd   xmm7, [rip + signbit]   # -V_t
        xor     r13d, r13d              # the plain comparator's switches
        xor     r14d, r14d              # the Schmitt trigger's
        xor     ebx, ebx                # k
.Lsample:
        # Two periods of a triangle from -2 V to +2 V ...
        mov     eax, ebx
        xor     edx, edx
        mov     ecx, 400
        div     ecx                     # edx: the phase, k mod 400
        cvtsi2sd xmm0, edx
        mulsd   xmm0, [rip + slope]
        cmp     edx, 200
        jge     1f
        movsd   xmm1, [rip + minus_two]
        addsd   xmm1, xmm0              # rising: -2 + 0.02 phase
        jmp     2f
1:      movsd   xmm1, [rip + six]
        subsd   xmm1, xmm0              # falling: 6 - 0.02 phase
        # ... plus repeatable noise of up to 0.5 V each way, from a linear congruential generator.
2:      imul    r12, r12, 1103515245
        add     r12, 12345
        and     r12d, 0x7fffffff        # mod 2^31
        cvtsi2sd xmm0, r12
        divsd   xmm0, [rip + two31]
        subsd   xmm0, [rip + half]
        mulsd   xmm0, [rip + one]
        addsd   xmm1, xmm0              # v
        xorpd   xmm2, xmm2
        movsd   xmm3, [rip + vsat]
        comisd  xmm1, xmm2
        ja      3f
        movsd   xmm3, [rip + minus_vsat]
3:      ucomisd xmm3, xmm4              # the plain comparator follows the sign of v
        je      4f
        movapd  xmm4, xmm3
        inc     r13d
4:      comisd  xmm5, xmm2              # the Schmitt trigger: low and above V_t, or high and below -V_t
        jae     5f
        comisd  xmm1, xmm6
        ja      6f
        jmp     7f
5:      jbe     7f
        comisd  xmm1, xmm7
        jae     7f
6:      xorpd   xmm5, [rip + signbit]   # it switches
        cmp     r14d, 16
        jge     8f
        mov     [rsp + r14*4], ebx
8:      inc     r14d
7:      inc     ebx
        cmp     ebx, 800
        jne     .Lsample

        mov     esi, r13d
        lea     rdi, [rip + fmt_plain]
        xor     eax, eax
        call    printf@PLT
        mov     esi, r14d
        lea     rdi, [rip + fmt_sch]
        xor     eax, eax
        call    printf@PLT
        cmp     r14d, 16
        mov     r13d, 16
        cmovl   r13d, r14d              # how many were kept
        xor     ebx, ebx
.Lwhen:
        cmp     ebx, r13d
        jge     9f
        mov     esi, [rsp + rbx*4]
        lea     rdi, [rip + fmt_next]
        lea     rax, [rip + fmt_first]
        test    ebx, ebx
        cmovz   rdi, rax                # no comma before the first
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        jmp     .Lwhen
9:      lea     rdi, [rip + fmt_nl]
        xor     eax, eax
        call    printf@PLT

        xor     eax, eax
        add     rsp, 80
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
