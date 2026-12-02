/* A brushed DC motor from its constants: no-load speed, stall torque and current, the most
   power; then speed, current, power and efficiency across the load with friction, the
   best-efficiency point, and a gearbox.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
volts:      .double 12.0
ohms:       .double 2.0
k_e:        .double 0.02                # k_e = k_t, in V s/rad or N m/A
i_0:        .double 0.3                 # the no-load current, 5% of stall: friction inside the motor
two_pi:     .double 6.283185307179586476925286766559
sixty:      .double 60.0
four:       .double 4.0
two:        .double 2.0
hundred:    .double 100.0
milli:      .double 0.001
eta:        .double 0.8                 # the gearbox's efficiency
ratio:      .double 30.0                # its gear ratio
fractions:  .double 0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9
fmt_free:   .asciz "no-load speed V/k_e = %.0f rad/s, %.0f rpm\n"
fmt_stall:  .asciz "stall: current V/R = %.1f A, torque k_t V/R = %.3f N m\n"
fmt_power:  .asciz "most power, at half the stall torque: tau_stall omega_0 / 4 = %.2f W\n"
fmt_fric:   .asciz "with friction, 0.3 A of the current turns nothing:\n"
fmt_head:   .asciz "  torque (N m)  speed (rpm)  current (A)  power (W)  efficiency\n"
fmt_row:    .asciz "  %12.4f  %11.0f  %11.3f  %9.3f  %9.1f%%\n"
fmt_best:   .asciz "peak efficiency %.1f%% at %.3f A; sqrt(I_0 I_stall) = %.3f A\n"
fmt_gear:   .asciz "through %d:1 gears at %.0f%%, half stall torque becomes %.3f N m at %.1f rpm\n"

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 8

        movsd   xmm0, [rip + volts]
        divsd   xmm0, [rip + k_e]       # omega_0 = V / k_e
        movsd   xmm1, xmm0
        mulsd   xmm1, [rip + sixty]
        divsd   xmm1, [rip + two_pi]
        lea     rdi, [rip + fmt_free]
        mov     eax, 2
        call    printf@PLT
        movsd   xmm0, [rip + volts]
        divsd   xmm0, [rip + ohms]      # I_stall = V / R
        movsd   xmm1, [rip + k_e]
        mulsd   xmm1, [rip + volts]
        divsd   xmm1, [rip + ohms]      # tau_stall = k_t V / R
        lea     rdi, [rip + fmt_stall]
        mov     eax, 2
        call    printf@PLT
        movsd   xmm0, [rip + k_e]
        mulsd   xmm0, [rip + volts]
        divsd   xmm0, [rip + ohms]
        movsd   xmm1, [rip + volts]
        divsd   xmm1, [rip + k_e]
        mulsd   xmm0, xmm1
        divsd   xmm0, [rip + four]
        lea     rdi, [rip + fmt_power]
        mov     eax, 1
        call    printf@PLT
        lea     rdi, [rip + fmt_fric]
        xor     eax, eax
        call    printf@PLT
        lea     rdi, [rip + fmt_head]
        xor     eax, eax
        call    printf@PLT

        xor     ebx, ebx
.Lload:
        movsd   xmm0, [rip + k_e]
        mulsd   xmm0, [rip + volts]
        divsd   xmm0, [rip + ohms]
        movsd   xmm1, [rip + k_e]
        mulsd   xmm1, [rip + i_0]
        subsd   xmm0, xmm1
        lea     rax, [rip + fractions]
        mulsd   xmm0, [rax + rbx*8]     # tau: a fraction of the torque left at stall
        movsd   xmm2, xmm0
        divsd   xmm2, [rip + k_e]
        addsd   xmm2, [rip + i_0]       # i = tau / k_t + I_0
        movsd   xmm3, xmm2
        mulsd   xmm3, [rip + ohms]
        movsd   xmm4, [rip + volts]
        subsd   xmm4, xmm3
        divsd   xmm4, [rip + k_e]       # omega = (V - i R) / k_e
        movsd   xmm1, xmm4
        mulsd   xmm1, [rip + sixty]
        divsd   xmm1, [rip + two_pi]    # rpm
        movsd   xmm3, xmm0
        mulsd   xmm3, xmm4              # the power out, tau omega
        movsd   xmm5, [rip + volts]
        mulsd   xmm5, xmm2              # the power in, V i
        movsd   xmm4, xmm3
        divsd   xmm4, xmm5
        mulsd   xmm4, [rip + hundred]   # efficiency, %
        lea     rdi, [rip + fmt_row]
        mov     eax, 5
        call    printf@PLT
        inc     ebx
        cmp     ebx, 8
        jne     .Lload

        xorpd   xmm6, xmm6              # the best efficiency
        xorpd   xmm7, xmm7              # and its current
        xor     ecx, ecx                # every milliamp from I_0 to stall
1:      cvtsi2sd xmm0, ecx
        mulsd   xmm0, [rip + milli]
        addsd   xmm0, [rip + i_0]       # i
        movsd   xmm1, [rip + k_e]
        mulsd   xmm1, xmm0
        movsd   xmm2, [rip + k_e]
        mulsd   xmm2, [rip + i_0]
        subsd   xmm1, xmm2
        movsd   xmm2, xmm0
        mulsd   xmm2, [rip + ohms]
        movsd   xmm3, [rip + volts]
        subsd   xmm3, xmm2
        divsd   xmm3, [rip + k_e]
        mulsd   xmm1, xmm3
        movsd   xmm2, [rip + volts]
        mulsd   xmm2, xmm0
        divsd   xmm1, xmm2              # (k i - k I_0) omega / (V i)
        comisd  xmm1, xmm6
        jbe     2f
        movsd   xmm6, xmm1
        movsd   xmm7, xmm0
2:      inc     ecx
        cmp     ecx, 5700
        jle     1b
        movsd   xmm0, xmm6
        mulsd   xmm0, [rip + hundred]
        movsd   xmm1, xmm7
        movsd   xmm3, [rip + volts]
        divsd   xmm3, [rip + ohms]
        movsd   xmm2, [rip + i_0]
        mulsd   xmm2, xmm3
        sqrtsd  xmm2, xmm2
        lea     rdi, [rip + fmt_best]
        mov     eax, 3
        call    printf@PLT

        movsd   xmm0, [rip + eta]
        mulsd   xmm0, [rip + hundred]
        movsd   xmm3, [rip + k_e]
        mulsd   xmm3, [rip + volts]
        divsd   xmm3, [rip + ohms]      # tau_stall
        movsd   xmm1, [rip + eta]
        mulsd   xmm1, [rip + ratio]
        mulsd   xmm1, xmm3
        divsd   xmm1, [rip + two]       # eta n tau_stall / 2
        movsd   xmm2, [rip + volts]
        divsd   xmm2, [rip + k_e]
        divsd   xmm2, [rip + two]
        divsd   xmm2, [rip + ratio]
        mulsd   xmm2, [rip + sixty]
        divsd   xmm2, [rip + two_pi]    # omega_0 / 2 / n, in rpm
        mov     esi, 30
        lea     rdi, [rip + fmt_gear]
        mov     eax, 3
        call    printf@PLT

        xor     eax, eax
        add     rsp, 8
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
