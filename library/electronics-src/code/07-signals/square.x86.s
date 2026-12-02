/* A square wave rebuilt from its odd harmonics, and how a fast clock's harmonics fall off.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
pi:         .double 3.14159265358979323846
two_pi:     .double 6.283185307179586476925286766559
four:       .double 4.0
one:        .double 1.0
twenty:     .double 20.0
quarter:    .double 0.25
thousand:   .double 1000.0
counts:     .long 1, 3, 10, 50
harmonics:  .long 1, 3, 5, 7, 9, 21, 99
fmt_count:  .asciz "%2d odd harmonics: %.4f mid-way along the high half, peak %.4f\n"
fmt_gibbs:  .asciz "the peak settles near 1.18, not 1: the Gibbs overshoot never goes away\n"
fmt_clock:  .asciz "a 10 MHz clock's harmonic %2d, at %4d MHz: %6.1f dB\n"

        .text
# partial: t in xmm0, in periods; terms in edi.
# 4/pi times the sum of sin(k w t) / k over the first `terms` odd k.
partial:
        push    rbx
        push    r12
        sub     rsp, 24                 # t, the sum, k
        movsd   [rsp], xmm0
        xorpd   xmm0, xmm0
        movsd   [rsp + 8], xmm0
        mov     r12d, edi
        xor     ebx, ebx                # n
1:      cmp     ebx, r12d
        jge     2f
        lea     eax, [rbx*2 + 1]
        cvtsi2sd xmm1, eax
        movsd   [rsp + 16], xmm1        # k = 2 n + 1
        movsd   xmm0, [rip + two_pi]
        mulsd   xmm0, xmm1
        mulsd   xmm0, [rsp]
        call    sin@PLT                 # sin(2 pi k t)
        divsd   xmm0, [rsp + 16]
        addsd   xmm0, [rsp + 8]
        movsd   [rsp + 8], xmm0
        inc     ebx
        jmp     1b
2:      movsd   xmm0, [rip + four]
        divsd   xmm0, [rip + pi]
        mulsd   xmm0, [rsp + 8]
        add     rsp, 24
        pop     r12
        pop     rbx
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        sub     rsp, 24                 # the peak

        xor     ebx, ebx
.Lcount:
        lea     rax, [rip + counts]
        mov     r12d, [rax + rbx*4]     # how many odd harmonics
        xorpd   xmm0, xmm0
        movsd   [rsp], xmm0             # the peak
        mov     r13d, 1                 # s: the high half of the period, in thousandths
1:      cvtsi2sd xmm0, r13d
        divsd   xmm0, [rip + thousand]
        mov     edi, r12d
        call    partial
        maxsd   xmm0, [rsp]
        movsd   [rsp], xmm0
        inc     r13d
        cmp     r13d, 500
        jne     1b
        movsd   xmm0, [rip + quarter]
        mov     edi, r12d
        call    partial                 # mid-way along the high half
        movsd   xmm1, [rsp]
        mov     esi, r12d
        lea     rdi, [rip + fmt_count]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lcount
        lea     rdi, [rip + fmt_gibbs]
        xor     eax, eax
        call    printf@PLT

        xor     ebx, ebx
.Lharmonic:
        lea     rax, [rip + harmonics]
        mov     r12d, [rax + rbx*4]     # k
        cvtsi2sd xmm1, r12d
        movsd   xmm0, [rip + one]
        divsd   xmm0, xmm1
        call    log10@PLT
        mulsd   xmm0, [rip + twenty]    # 20 log10(1 / k) dB
        imul    edx, r12d, 10
        mov     esi, r12d
        lea     rdi, [rip + fmt_clock]
        mov     eax, 1
        call    printf@PLT
        inc     ebx
        cmp     ebx, 7
        jne     .Lharmonic

        xor     eax, eax
        add     rsp, 24
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
