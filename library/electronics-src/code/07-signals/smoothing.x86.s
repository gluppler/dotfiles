/* Smoothing noisy readings: an 8-sample moving average and an exponential moving average
   with alpha = 1/8, both in integers as firmware does them.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
sixteen:    .double 16.0
seven:      .double 7.0
dt:         .double 1e-3                # s: sampling at 1 kHz
kilo:       .double 1e3
one:        .double 1.0
two_pi:     .double 6.283185307179586476925286766559
fmt_head:   .asciz " n   raw  mean8   ema8\n"
fmt_row:    .asciz "%2d  %4d   %4d   %4d\n"
fmt_rms:    .asciz "RMS error over the last 16 readings: raw %.1f, moving average %.1f, exponential %.1f\n"
fmt_rc:     .asciz "alpha = dt / (RC + dt) = 1/8 is RC = 7 dt: at 1 kHz sampling, %.0f ms, a cutoff of %.1f Hz\n"

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        push    r14
        push    r15
        sub     rsp, 56                 # ring[8], then the three squared-error sums

        xor     ecx, ecx
1:      mov     dword ptr [rsp + rcx*4], 1000   # settled at the resting level
        inc     ecx
        cmp     ecx, 8
        jne     1b
        mov     qword ptr [rsp + 32], 0
        mov     qword ptr [rsp + 40], 0
        mov     qword ptr [rsp + 48], 0
        mov     r12d, 1                 # seed
        mov     r13d, 8000              # total: the sum of the ring
        mov     r14d, 8000              # avg8: eight times the exponential average
        lea     rdi, [rip + fmt_head]
        xor     eax, eax
        call    printf@PLT

        xor     ebx, ebx                # n
.Lreading:
        imul    r12, r12, 1103515245
        add     r12, 12345
        and     r12d, 0x7fffffff        # seed = (seed 1103515245 + 12345) mod 2^31
        mov     rax, r12
        shr     rax, 16
        xor     edx, edx
        mov     ecx, 129
        div     rcx
        lea     r15d, [rdx - 64]        # noise of up to 64 each way
        mov     eax, 1000
        mov     ecx, 2000
        cmp     ebx, 16
        cmovge  eax, ecx                # a step at reading 16
        add     r15d, eax               # x
        mov     eax, ebx
        and     eax, 7                  # n mod 8
        mov     ecx, r15d
        sub     ecx, [rsp + rax*4]
        add     r13d, ecx               # a running sum: add the newest, drop the oldest
        mov     [rsp + rax*4], r15d
        mov     eax, r14d
        sar     eax, 3
        mov     ecx, r15d
        sub     ecx, eax
        add     r14d, ecx               # y += (x - y) / 8, kept scaled up by 8 so no step is lost
        mov     eax, ebx
        and     eax, 3
        cmp     eax, 3
        jne     2f
        mov     r8d, r14d
        sar     r8d, 3                  # the exponential average
        mov     ecx, r13d
        sar     ecx, 3                  # the mean of eight
        mov     edx, r15d
        mov     esi, ebx
        lea     rdi, [rip + fmt_row]
        xor     eax, eax
        call    printf@PLT
2:      cmp     ebx, 32
        jl      3f
        lea     eax, [r15 - 2000]
        movsxd  rax, eax
        imul    rax, rax
        add     [rsp + 32], rax         # the raw reading's error, squared
        mov     eax, r13d
        sar     eax, 3
        sub     eax, 2000
        movsxd  rax, eax
        imul    rax, rax
        add     [rsp + 40], rax         # the moving average's
        mov     eax, r14d
        sar     eax, 3
        sub     eax, 2000
        movsxd  rax, eax
        imul    rax, rax
        add     [rsp + 48], rax         # the exponential average's
3:      inc     ebx
        cmp     ebx, 48
        jne     .Lreading

        cvtsi2sd xmm0, qword ptr [rsp + 32]
        divsd   xmm0, [rip + sixteen]
        sqrtsd  xmm0, xmm0
        cvtsi2sd xmm1, qword ptr [rsp + 40]
        divsd   xmm1, [rip + sixteen]
        sqrtsd  xmm1, xmm1
        cvtsi2sd xmm2, qword ptr [rsp + 48]
        divsd   xmm2, [rip + sixteen]
        sqrtsd  xmm2, xmm2
        lea     rdi, [rip + fmt_rms]
        mov     eax, 3
        call    printf@PLT
        movsd   xmm0, [rip + seven]
        mulsd   xmm0, [rip + dt]
        mulsd   xmm0, [rip + kilo]      # RC = 7 dt, ms
        movsd   xmm2, [rip + two_pi]
        mulsd   xmm2, [rip + seven]
        mulsd   xmm2, [rip + dt]
        movsd   xmm1, [rip + one]
        divsd   xmm1, xmm2              # the cutoff, 1 / (2 pi 7 dt)
        lea     rdi, [rip + fmt_rc]
        mov     eax, 2
        call    printf@PLT

        xor     eax, eax
        add     rsp, 56
        pop     r15
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
