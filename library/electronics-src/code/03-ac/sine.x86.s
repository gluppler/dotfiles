/* A sine wave's numbers, and RMS found by averaging the square over one period.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
pi:         .double 3.14159265358979323846
one:        .double 1.0
minus_one:  .double -1.0
two:        .double 2.0
three:      .double 3.0
four:       .double 4.0
half:       .double 0.5
deg180:     .double 180.0
v_rms:      .double 230.0
freq:       .double 50.0
phase:      .double 30.0
kilo:       .double 1e3
times:      .double 0.0, 2.5e-3, 5e-3, 10e-3
name0:      .asciz "sine"
name1:      .asciz "square"
name2:      .asciz "triangle"
fmt_mains:  .asciz "mains, %.0f V RMS at %.0f Hz: V_p %.1f V, V_pp %.1f V, omega %.2f rad/s, T %.0f ms\n"
fmt_t:      .asciz "  with a %.0f deg phase, at %.1f ms: %.1f V\n"
fmt_rms:    .asciz "RMS of a %s of peak 1: %.6f from 1000 samples, exactly %.6f\n"

        .section .data.rel.ro
        .align 8
names:      .quad name0, name1, name2

        .data
        .align 8
exact:      .double 0.0, 1.0, 0.0       # 1 / sqrt(2) and 1 / sqrt(3) are filled in

        .text
# wave: kind in edi (0 sine, 1 square, 2 triangle), x from 0 to 1 in xmm0.
# One period of a wave of peak 1; returns its value in xmm0.
wave:
        test    edi, edi
        jnz     1f
        movsd   xmm1, [rip + two]
        mulsd   xmm1, [rip + pi]
        mulsd   xmm1, xmm0
        movapd  xmm0, xmm1
        jmp     sin@PLT                 # sin(2 pi x), as a tail call
1:      movapd  xmm1, xmm0
        cmp     edi, 1
        jne     2f
        movsd   xmm0, [rip + one]
        comisd  xmm1, [rip + half]
        jb      3f                      # x < 0.5: 1, else -1
        movsd   xmm0, [rip + minus_one]
3:      ret
2:      mulsd   xmm1, [rip + four]      # 4 x
        comisd  xmm0, [rip + half]
        jae     4f
        subsd   xmm1, [rip + one]       # x < 0.5: 4 x - 1
        movapd  xmm0, xmm1
        ret
4:      movsd   xmm0, [rip + three]     # else 3 - 4 x
        subsd   xmm0, xmm1
        ret

# rms: kind in edi, samples in esi.  The square root of the mean of v^2, by the midpoint rule.
rms:
        push    rbx
        push    r12
        push    r13
        sub     rsp, 16                 # the running total
        mov     r12d, edi
        mov     r13d, esi
        xorpd   xmm0, xmm0
        movsd   [rsp], xmm0
        xor     ebx, ebx                # k
1:      cmp     ebx, r13d
        jge     2f
        cvtsi2sd xmm0, ebx
        addsd   xmm0, [rip + half]
        cvtsi2sd xmm1, r13d
        divsd   xmm0, xmm1              # the middle of sample k, (k + 0.5) / samples
        mov     edi, r12d
        call    wave
        mulsd   xmm0, xmm0
        movsd   xmm1, [rsp]
        addsd   xmm1, xmm0
        movsd   [rsp], xmm1             # total += v^2
        inc     ebx
        jmp     1b
2:      movsd   xmm0, [rsp]
        cvtsi2sd xmm1, r13d
        divsd   xmm0, xmm1
        sqrtsd  xmm0, xmm0
        add     rsp, 16
        pop     r13
        pop     r12
        pop     rbx
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 24                 # V_p, and one time

        movsd   xmm2, [rip + two]
        sqrtsd  xmm2, xmm2
        mulsd   xmm2, [rip + v_rms]
        movsd   [rsp], xmm2             # V_p = V_RMS sqrt(2)
        movsd   xmm3, [rip + two]
        mulsd   xmm3, xmm2              # V_pp
        movsd   xmm4, [rip + two]
        mulsd   xmm4, [rip + pi]
        mulsd   xmm4, [rip + freq]      # omega = 2 pi f
        movsd   xmm5, [rip + one]
        divsd   xmm5, [rip + freq]
        mulsd   xmm5, [rip + kilo]      # T = 1 / f, in ms
        movsd   xmm0, [rip + v_rms]
        movsd   xmm1, [rip + freq]
        lea     rdi, [rip + fmt_mains]
        mov     eax, 6
        call    printf@PLT

        xor     ebx, ebx
.Ltime:
        lea     rax, [rip + times]
        movsd   xmm1, [rax + rbx*8]
        movsd   [rsp + 8], xmm1
        movsd   xmm0, [rip + two]
        mulsd   xmm0, [rip + pi]
        mulsd   xmm0, [rip + freq]
        mulsd   xmm0, xmm1
        movsd   xmm1, [rip + phase]
        mulsd   xmm1, [rip + pi]
        divsd   xmm1, [rip + deg180]
        addsd   xmm0, xmm1              # 2 pi f t + phase in radians
        call    sin@PLT
        movapd  xmm2, xmm0
        mulsd   xmm2, [rsp]             # V_p sin(...)
        movsd   xmm1, [rsp + 8]
        mulsd   xmm1, [rip + kilo]
        movsd   xmm0, [rip + phase]
        lea     rdi, [rip + fmt_t]
        mov     eax, 3
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Ltime

        movsd   xmm0, [rip + two]
        sqrtsd  xmm0, xmm0
        movsd   xmm1, [rip + one]
        divsd   xmm1, xmm0
        movsd   [rip + exact], xmm1     # 1 / sqrt(2)
        movsd   xmm0, [rip + three]
        sqrtsd  xmm0, xmm0
        movsd   xmm1, [rip + one]
        divsd   xmm1, xmm0
        movsd   [rip + exact + 16], xmm1 # 1 / sqrt(3)
        xor     ebx, ebx                # kind
.Lkind:
        mov     edi, ebx
        mov     esi, 1000
        call    rms
        lea     rax, [rip + exact]
        movsd   xmm1, [rax + rbx*8]
        lea     rax, [rip + names]
        mov     rsi, [rax + rbx*8]
        lea     rdi, [rip + fmt_rms]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lkind

        xor     eax, eax
        add     rsp, 24
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
