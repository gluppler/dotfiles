/* PID control of three lags in a row, the plant 1/(s + 1)^3, as the graph on this page:
   P, PI and PID gains, and the Ziegler-Nichols rule.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .equ    STEPS, 2000

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff
t_step:     .double 0.01                # DT, s
u_min:      .double -10.0               # the controller's output limits
u_max:      .double 10.0
one:        .double 1.0
two:        .double 2.0
three:      .double 3.0
eight:      .double 8.0
k_09:       .double 0.9
k_002:      .double 0.02
k_06:       .double 0.6
two_pi:     .double 6.283185307179586476925286766559
pi_kp:      .double 1.2                 # gains of the PI, PID and Ziegler-Nichols runs
pi_ki:      .double 0.5
pid_kp:     .double 3.0
pid_ki:     .double 0.7
pid_kd:     .double 2.5
zn_kp:      .double 4.8
zn_ki:      .double 2.65
zn_kd:      .double 2.18
name_p:     .asciz "P"
name_pi:    .asciz "PI"
name_pid:   .asciz "PID"
name_zn:    .asciz "Z-N"
fmt_run:    .asciz "%-3s K_p %.2f, K_i %.2f, K_d %.2f: final %.3f, peak %.3f, 90%% at %5.2f s, within 2%% after %5.2f s\n"
fmt_ess:    .asciz "    e_ss = 1 / (1 + K_p P(0)) = %.3f, and 1 - final = %.3f\n"
fmt_zn:     .asciz "Ziegler-Nichols from K_u %.0f, T_u %.3f s: K_p %.2f, K_i %.3f, K_d %.3f\n"

        .bss
        .align 8
ys:         .zero   8 * (STEPS + 1)     # the step response, at t = 0, DT, 2 DT and so on

        .text
# simulate: kp in xmm0, ki in xmm1, kd in xmm2.  Fills ys; calls nothing, so every value stays in a register.
simulate:
        xorpd   xmm3, xmm3              # integral
        xorpd   xmm4, xmm4              # the last measurement
        xorpd   xmm5, xmm5              # x[0], x[1], x[2]: the three lags
        xorpd   xmm6, xmm6
        xorpd   xmm7, xmm7
        movsd   xmm8, [rip + t_step]
        movsd   xmm9, [rip + u_min]
        movsd   xmm10, [rip + u_max]
        lea     rdx, [rip + ys]
        mov     qword ptr [rdx], 0      # ys[0] = 0
        xor     ecx, ecx                # n
.Lstep:
        movsd   xmm11, [rip + one]
        subsd   xmm11, xmm7             # error = 1 - x[2]
        xorpd   xmm12, xmm12            # rate: 0 on the first step
        test    ecx, ecx
        jz      1f
# Differentiate the measurement, not the error: no kick when the setpoint jumps.
        movsd   xmm12, xmm7
        subsd   xmm12, xmm4
        divsd   xmm12, xmm8             # rate = (x[2] - last) / DT
1:      movsd   xmm4, xmm7              # last = x[2]
        movsd   xmm13, xmm1
        mulsd   xmm13, xmm11
        mulsd   xmm13, xmm8
        addsd   xmm13, xmm3             # trial = integral + ki error DT
        movsd   xmm14, xmm0
        mulsd   xmm14, xmm11
        addsd   xmm14, xmm13
        movsd   xmm15, xmm2
        mulsd   xmm15, xmm12
        subsd   xmm14, xmm15            # u = kp error + trial - kd rate
        comisd  xmm14, xmm9
        jbe     2f
        comisd  xmm10, xmm14
        jbe     2f
        movsd   xmm3, xmm13             # anti-windup: integrate only while the output is not pinned
2:      maxsd   xmm14, xmm9
        minsd   xmm14, xmm10            # u, held between the limits
        movsd   xmm15, xmm14
        subsd   xmm15, xmm5
        mulsd   xmm15, xmm8
        addsd   xmm5, xmm15             # x[0] += (u - x[0]) DT
        movsd   xmm15, xmm5
        subsd   xmm15, xmm6
        mulsd   xmm15, xmm8
        addsd   xmm6, xmm15             # x[1] += (x[0] - x[1]) DT
        movsd   xmm15, xmm6
        subsd   xmm15, xmm7
        mulsd   xmm15, xmm8
        addsd   xmm7, xmm15             # x[2] += (x[1] - x[2]) DT
        movsd   [rdx + rcx*8 + 8], xmm7 # ys[n + 1]
        inc     ecx
        cmp     ecx, STEPS
        jne     .Lstep
        ret

# summary: name at rdi, kp in xmm0, ki in xmm1, kd in xmm2.  Runs the loop, prints what the
# response did, and returns its final value in xmm0.
summary:
        push    rbx
        sub     rsp, 32                 # kp, ki, kd, the final value
        mov     rbx, rdi
        movsd   [rsp], xmm0
        movsd   [rsp + 8], xmm1
        movsd   [rsp + 16], xmm2
        call    simulate
        lea     rax, [rip + ys]
        movsd   xmm3, [rax + STEPS*8]   # the final value
        movsd   [rsp + 24], xmm3
        movsd   xmm4, [rax]             # the peak
        xor     ecx, ecx
1:      maxsd   xmm4, [rax + rcx*8]
        inc     ecx
        cmp     ecx, STEPS
        jle     1b
        movsd   xmm7, [rip + k_09]
        mulsd   xmm7, xmm3              # 90% of the final value
        xorpd   xmm5, xmm5              # the rise time
        xor     ecx, ecx
2:      comisd  xmm7, [rax + rcx*8]
        jbe     3f                      # the first sample at 90% or more
        inc     ecx
        cmp     ecx, STEPS
        jle     2b
        jmp     4f
3:      cvtsi2sd xmm5, ecx
        mulsd   xmm5, [rip + t_step]
4:      movsd   xmm7, [rip + k_002]
        mulsd   xmm7, xmm3              # 2% of the final value
        xorpd   xmm6, xmm6              # the settling time
        mov     ecx, STEPS
5:      movsd   xmm8, [rax + rcx*8]
        subsd   xmm8, xmm3
        andpd   xmm8, [rip + absmask]
        comisd  xmm8, xmm7
        ja      6f                      # the last sample more than 2% away
        dec     ecx
        jns     5b
        jmp     7f
6:      cvtsi2sd xmm6, ecx
        mulsd   xmm6, [rip + t_step]
7:      movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        movsd   xmm2, [rsp + 16]
        mov     rsi, rbx
        lea     rdi, [rip + fmt_run]
        mov     eax, 7
        call    printf@PLT
        movsd   xmm0, [rsp + 24]
        add     rsp, 32
        pop     rbx
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        sub     rsp, 16

        lea     rdi, [rip + name_p]
        movsd   xmm0, [rip + two]
        xorpd   xmm1, xmm1
        xorpd   xmm2, xmm2
        call    summary
        movsd   xmm1, [rip + one]
        subsd   xmm1, xmm0              # 1 - final
        movsd   xmm2, [rip + one]
        addsd   xmm2, [rip + two]       # 1 + K_p P(0)
        movsd   xmm0, [rip + one]
        divsd   xmm0, xmm2
        lea     rdi, [rip + fmt_ess]
        mov     eax, 2
        call    printf@PLT
        lea     rdi, [rip + name_pi]
        movsd   xmm0, [rip + pi_kp]
        movsd   xmm1, [rip + pi_ki]
        xorpd   xmm2, xmm2
        call    summary
        lea     rdi, [rip + name_pid]
        movsd   xmm0, [rip + pid_kp]
        movsd   xmm1, [rip + pid_ki]
        movsd   xmm2, [rip + pid_kd]
        call    summary

        movsd   xmm0, [rip + three]
        sqrtsd  xmm0, xmm0
        movsd   xmm1, [rip + two_pi]
        divsd   xmm1, xmm0              # T_u = 2 pi / sqrt 3
        movsd   xmm2, [rip + k_06]
        mulsd   xmm2, [rip + eight]     # K_p = 0.6 K_u
        movsd   xmm3, xmm1
        divsd   xmm3, [rip + two]       # T_i = T_u / 2
        movsd   xmm0, xmm2
        divsd   xmm0, xmm3
        movsd   xmm3, xmm0              # K_i = K_p / T_i
        movsd   xmm4, xmm1
        divsd   xmm4, [rip + eight]     # T_d = T_u / 8
        mulsd   xmm4, xmm2              # K_d = K_p T_d
        movsd   xmm0, [rip + eight]     # K_u
        lea     rdi, [rip + fmt_zn]
        mov     eax, 5
        call    printf@PLT
        lea     rdi, [rip + name_zn]
        movsd   xmm0, [rip + zn_kp]
        movsd   xmm1, [rip + zn_ki]
        movsd   xmm2, [rip + zn_kd]
        call    summary

        xor     eax, eax
        add     rsp, 16
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
