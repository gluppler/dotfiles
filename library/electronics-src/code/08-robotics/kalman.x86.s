/* A one-variable Kalman filter on noisy readings of a slowly drifting value, as in the
   figure: the estimate, its variance and gain, the gain it settles to, and a larger Q.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .equ    READINGS, 120

        .section .rodata
        .align 8
two31:      .double 2147483648.0
k_15:       .double 1.5
one:        .double 1.0
two:        .double 2.0
four:       .double 4.0
twenty:     .double 20.0
drift:      .double 0.02                # how far the true value moves a reading
p_start:    .double 1000.0
sixty:      .double 60.0
q_values:   .double 0.01, 0.1
rows:       .long 0, 1, 2, 4, 9, 19, 39, 79, 119
fmt_head1:  .asciz "                     Q = 0.01                   Q = 0.1\n"
fmt_head2:  .asciz "  n  truth reading   estimate  sqrt P       K   estimate  sqrt P       K\n"
fmt_row:    .asciz "%3d %6.2f %7.2f   %8.3f %7.3f %7.4f   %8.3f %7.3f %7.4f\n"
fmt_raw:    .asciz "readings: %.3f RMS off over the last 60\n"
fmt_q:      .asciz "Q = %.2f: K settles to %.4f, and (Q + sqrt(Q^2 + 4 Q R)) / 2 = P^- gives %.4f; %.3f RMS off over the last 60\n"

        .data
        .align 8
seed:       .quad 5

        .bss
        .align 8
truth:      .zero 8 * READINGS
readings:   .zero 8 * READINGS
slow:       .zero 24 * READINGS         # (estimate, P, K) after each reading, Q = 0.01
fast:       .zero 24 * READINGS         # and Q = 0.1

        .text
# uniform: the next number from the generator, in [0, 1), in xmm0.
uniform:
        mov     rax, [rip + seed]
        imul    rax, rax, 1103515245
        add     rax, 12345
        and     eax, 0x7fffffff         # mod 2^31
        mov     [rip + seed], rax
        cvtsi2sd xmm0, rax
        divsd   xmm0, [rip + two31]
        ret

# noise: roughly normal, with a standard deviation of 1: three uniform numbers added.  In xmm0.
noise:
        sub     rsp, 24
        call    uniform
        movsd   [rsp], xmm0
        call    uniform
        addsd   xmm0, [rsp]
        movsd   [rsp], xmm0
        call    uniform
        addsd   xmm0, [rsp]
        subsd   xmm0, [rip + k_15]
        mulsd   xmm0, [rip + two]
        add     rsp, 24
        ret

# kalman: out at rdi, Q in xmm0, R in xmm1.  The estimate, its variance and the gain after each reading.
kalman:
        xorpd   xmm2, xmm2              # x
        movsd   xmm3, [rip + p_start]   # P
        lea     rsi, [rip + readings]
        xor     ecx, ecx
1:      addsd   xmm3, xmm0              # predict: the value may have drifted
        movsd   xmm4, xmm3
        addsd   xmm4, xmm1
        movsd   xmm5, xmm3
        divsd   xmm5, xmm4              # gain: how far to trust the new reading
        movsd   xmm6, [rsi + rcx*8]
        subsd   xmm6, xmm2
        mulsd   xmm6, xmm5
        addsd   xmm2, xmm6              # update: move towards it
        movsd   xmm6, [rip + one]
        subsd   xmm6, xmm5
        mulsd   xmm3, xmm6              # and become more certain
        imul    eax, ecx, 24
        movsd   [rdi + rax], xmm2
        movsd   [rdi + rax + 8], xmm3
        movsd   [rdi + rax + 16], xmm5
        inc     ecx
        cmp     ecx, READINGS
        jne     1b
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        sub     rsp, 16                 # Q, and the gain it settles to

        xor     ebx, ebx
.Lgen:
        cvtsi2sd xmm0, ebx
        mulsd   xmm0, [rip + drift]
        addsd   xmm0, [rip + twenty]
        lea     rax, [rip + truth]
        movsd   [rax + rbx*8], xmm0     # 20 + 0.02 n
        call    noise
        lea     rax, [rip + truth]
        addsd   xmm0, [rax + rbx*8]
        lea     rax, [rip + readings]
        movsd   [rax + rbx*8], xmm0
        inc     ebx
        cmp     ebx, READINGS
        jne     .Lgen
        lea     rdi, [rip + slow]
        movsd   xmm0, [rip + q_values]
        movsd   xmm1, [rip + one]
        call    kalman
        lea     rdi, [rip + fast]
        movsd   xmm0, [rip + q_values + 8]
        movsd   xmm1, [rip + one]
        call    kalman

# With R = 1, P after each update equals K, so the table shows the spread sqrt(P) instead.
        lea     rdi, [rip + fmt_head1]
        xor     eax, eax
        call    printf@PLT
        lea     rdi, [rip + fmt_head2]
        xor     eax, eax
        call    printf@PLT
        xor     r12d, r12d
.Lrow:
        lea     rax, [rip + rows]
        mov     ebx, [rax + r12*4]      # n
        imul    ecx, ebx, 24
        lea     rax, [rip + slow]
        lea     rdx, [rip + fast]
        movsd   xmm2, [rax + rcx]
        movsd   xmm3, [rax + rcx + 8]
        sqrtsd  xmm3, xmm3
        movsd   xmm4, [rax + rcx + 16]
        movsd   xmm5, [rdx + rcx]
        movsd   xmm6, [rdx + rcx + 8]
        sqrtsd  xmm6, xmm6
        movsd   xmm7, [rdx + rcx + 16]
        lea     rax, [rip + truth]
        movsd   xmm0, [rax + rbx*8]
        lea     rax, [rip + readings]
        movsd   xmm1, [rax + rbx*8]
        mov     esi, ebx
        lea     rdi, [rip + fmt_row]
        mov     eax, 8
        call    printf@PLT
        inc     r12d
        cmp     r12d, 9
        jne     .Lrow

        xorpd   xmm0, xmm0
        lea     rax, [rip + readings]
        lea     rdx, [rip + truth]
        mov     ecx, 60
1:      movsd   xmm1, [rax + rcx*8]
        subsd   xmm1, [rdx + rcx*8]
        mulsd   xmm1, xmm1
        addsd   xmm0, xmm1
        inc     ecx
        cmp     ecx, READINGS
        jne     1b
        divsd   xmm0, [rip + sixty]
        sqrtsd  xmm0, xmm0
        lea     rdi, [rip + fmt_raw]
        mov     eax, 1
        call    printf@PLT

        xor     r12d, r12d
.Lq:
        lea     rax, [rip + q_values]
        movsd   xmm0, [rax + r12*8]
        movsd   [rsp], xmm0             # Q
        movsd   xmm1, xmm0
        mulsd   xmm1, xmm0
        movsd   xmm2, [rip + four]
        mulsd   xmm2, xmm0
        mulsd   xmm2, [rip + one]
        addsd   xmm1, xmm2
        sqrtsd  xmm1, xmm1
        addsd   xmm1, xmm0
        divsd   xmm1, [rip + two]       # P^- once settled, from P^- = P^- R / (P^- + R) + Q
        movsd   xmm2, xmm1
        addsd   xmm2, [rip + one]
        divsd   xmm1, xmm2
        movsd   [rsp + 8], xmm1         # the gain that gives
        lea     rdx, [rip + slow]
        lea     rax, [rip + fast]
        test    r12d, r12d
        cmovnz  rdx, rax
        xorpd   xmm3, xmm3
        lea     r8, [rip + truth]
        mov     ecx, 60
2:      imul    eax, ecx, 24
        movsd   xmm4, [rdx + rax]
        subsd   xmm4, [r8 + rcx*8]
        mulsd   xmm4, xmm4
        addsd   xmm3, xmm4
        inc     ecx
        cmp     ecx, READINGS
        jne     2b
        divsd   xmm3, [rip + sixty]
        sqrtsd  xmm3, xmm3
        movsd   xmm1, [rdx + 24 * (READINGS - 1) + 16]   # the last gain
        movsd   xmm2, [rsp + 8]
        movsd   xmm0, [rsp]
        lea     rdi, [rip + fmt_q]
        mov     eax, 4
        call    printf@PLT
        inc     r12d
        cmp     r12d, 2
        jne     .Lq

        xor     eax, eax
        add     rsp, 16
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
