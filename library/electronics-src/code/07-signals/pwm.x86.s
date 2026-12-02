/* PWM from a timer: the counter top for a frequency, the compare value for a duty cycle,
   the average it delivers, and the RC filter that smooths it into a voltage.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
f_clk:      .double 16e6
f_pwm:      .double 20e3
supply:     .double 3.3
mega:       .double 1e6
kilo:       .double 1e3
half:       .double 0.5
quarter:    .double 0.25
one:        .double 1.0
hundred:    .double 100.0
prescaled:  .double 16384.0             # 64 * 256 counts
two_pi:     .double 6.283185307179586476925286766559
r_ohms:     .double 10e3
c_farads:   .double 1e-6
duties:     .double 0.10, 0.25, 0.50, 0.90
freqs:      .double 1e3, 20e3
fmt_head:   .asciz "%.0f MHz clock, %.0f kHz PWM: count 0 to %d, %d counts a period\n"
fmt_duty:   .asciz "  D = %2.0f%%: compare %3d, high for %3d of %d counts, average %.3f V\n"
fmt_slow:   .asciz "an 8-bit timer with a prescaler of 64: %.1f Hz\n"
fmt_rc:     .asciz "RC filter 10k and 1 uF, cutoff %.1f Hz: at %2.0f kHz the ripple is about %7.3f mV\n"

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        push    r14

        movsd   xmm0, [rip + f_clk]
        divsd   xmm0, [rip + f_pwm]
        cvttsd2si r12d, xmm0
        dec     r12d                    # top: the counter runs from 0 to top, then starts again
        movsd   xmm0, [rip + f_clk]
        divsd   xmm0, [rip + mega]
        movsd   xmm1, [rip + f_pwm]
        divsd   xmm1, [rip + kilo]
        mov     esi, r12d
        lea     edx, [r12 + 1]
        lea     rdi, [rip + fmt_head]
        mov     eax, 2
        call    printf@PLT

        xor     ebx, ebx
.Lduty:
        lea     eax, [r12 + 1]
        cvtsi2sd xmm1, eax
        lea     rax, [rip + duties]
        movsd   xmm0, [rax + rbx*8]
        mulsd   xmm0, xmm1
        addsd   xmm0, [rip + half]
        cvttsd2si r13d, xmm0            # compare = D (top + 1), to the nearest count
        xor     r14d, r14d              # high
        xor     ecx, ecx                # count, over one period
1:      xor     eax, eax
        cmp     ecx, r13d
        setl    al                      # the pin is high while count < compare
        add     r14d, eax
        inc     ecx
        cmp     ecx, r12d
        jle     1b
        lea     rax, [rip + duties]
        movsd   xmm0, [rax + rbx*8]
        mulsd   xmm0, [rip + hundred]
        cvtsi2sd xmm1, r14d
        mulsd   xmm1, [rip + supply]
        lea     ecx, [r12 + 1]
        cvtsi2sd xmm2, ecx
        divsd   xmm1, xmm2              # the average: supply high / (top + 1)
        mov     esi, r13d
        mov     edx, r14d
        lea     rdi, [rip + fmt_duty]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lduty

        movsd   xmm0, [rip + f_clk]
        divsd   xmm0, [rip + prescaled]
        lea     rdi, [rip + fmt_slow]
        mov     eax, 1
        call    printf@PLT

# Ripple of the filtered 50% PWM, valid while RC is much longer than a period.
        xor     ebx, ebx
.Lripple:
        lea     rax, [rip + freqs]
        movsd   xmm3, [rax + rbx*8]     # f
        movsd   xmm2, xmm3
        mulsd   xmm2, [rip + r_ohms]
        mulsd   xmm2, [rip + c_farads]  # f R C
        movsd   xmm4, [rip + supply]
        mulsd   xmm4, [rip + quarter]
        divsd   xmm4, xmm2
        mulsd   xmm4, [rip + kilo]
        movsd   xmm2, xmm4              # the ripple, mV
        movsd   xmm1, xmm3
        divsd   xmm1, [rip + kilo]      # f, kHz
        movsd   xmm4, [rip + two_pi]
        mulsd   xmm4, [rip + r_ohms]
        mulsd   xmm4, [rip + c_farads]
        movsd   xmm0, [rip + one]
        divsd   xmm0, xmm4              # the cutoff, 1 / (2 pi R C)
        lea     rdi, [rip + fmt_rc]
        mov     eax, 3
        call    printf@PLT
        inc     ebx
        cmp     ebx, 2
        jne     .Lripple

        xor     eax, eax
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
