/* The diode equation, an LED's series resistor, and a rectifier's ripple.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
boltzmann:  .double 1.380649e-23
charge:     .double 1.602176634e-19
zero_c:     .double 273.15              # 0 C in kelvin
c25:        .double 25.0
c85:        .double 85.0
i_s:        .double 2.52e-9             # a small-signal silicon diode
n_ideal:    .double 1.752
one:        .double 1.0
two:        .double 2.0
ten:        .double 10.0
half:       .double 0.5
fifty:      .double 50.0
sixty:      .double 60.0
volts:      .double 0.4, 0.5, 0.6, 0.7
amps:       .double 0.1e-3, 1e-3, 10e-3
leds:       .double 5.0, 2.0, 10e-3     # supply, forward voltage, current
            .double 3.3, 2.0, 5e-3
            .double 3.3, 3.0, 10e-3
caps:       .double 2200e-6, 4700e-6, 10000e-6
kilo:       .double 1e3
mega:       .double 1e6
e12:        .long 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82   # standard values in each decade
fmt_vt:     .asciz "V_T: %.2f mV at 25 C, %.2f mV at 85 C\n"
fmt_fwd:    .asciz "  %.1f V forward: %9.4f mA\n"
fmt_need:   .asciz "  %4.1f mA needs %.4f V\n"
fmt_ln10:   .asciz "  each tenfold current adds n V_T ln 10 = %.1f mV\n"
fmt_led:    .asciz "LED at %.1f V from %.1f V for %.0f mA: %.0f ohm, use %.0f ohm for %.2f mA, %.1f mW in it\n"
fmt_rip:    .asciz "full-wave at 50 Hz, 1 A load, %.0f uF: ripple %.2f V\n"
fmt_cap:    .asciz "for 1 V of ripple at 0.5 A and 60 Hz: C = %.0f uF\n"

        .text
# thermal_voltage: degrees Celsius in xmm0.  V_T = k T / q.
thermal_voltage:
        addsd   xmm0, [rip + zero_c]
        mulsd   xmm0, [rip + boltzmann]
        divsd   xmm0, [rip + charge]
        ret

# diode_current: v in xmm0, I_S in xmm1, n in xmm2, V_T in xmm3.  I = I_S (e^(V / (n V_T)) - 1).
diode_current:
        sub     rsp, 24
        movsd   [rsp], xmm1
        mulsd   xmm2, xmm3
        divsd   xmm0, xmm2
        call    exp@PLT
        subsd   xmm0, [rip + one]
        mulsd   xmm0, [rsp]
        add     rsp, 24
        ret

# diode_voltage: i in xmm0, I_S in xmm1, n in xmm2, V_T in xmm3.  The diode equation solved for V.
diode_voltage:
        sub     rsp, 24
        mulsd   xmm2, xmm3
        movsd   [rsp], xmm2             # n V_T
        divsd   xmm0, xmm1
        addsd   xmm0, [rip + one]
        call    log@PLT
        mulsd   xmm0, [rsp]
        add     rsp, 24
        ret

# standard_above: r in xmm0.  The smallest E12 value at least r, so the current comes out no larger.
standard_above:
        movsd   xmm1, [rip + one]       # the decade
1:      movapd  xmm2, xmm1
        mulsd   xmm2, [rip + ten]
        comisd  xmm2, xmm0
        ja      2f                      # while decade * 10 <= r
        movapd  xmm1, xmm2
        jmp     1b
2:      lea     rax, [rip + e12]
        xor     ecx, ecx
3:      cvtsi2sd xmm2, dword ptr [rax + rcx*4]
        mulsd   xmm2, xmm1
        divsd   xmm2, [rip + ten]       # E12[k] decade / 10
        comisd  xmm2, xmm0
        jae     4f
        inc     ecx
        cmp     ecx, 12
        jne     3b
        movapd  xmm2, xmm1
        mulsd   xmm2, [rip + ten]       # 10 decade
4:      movapd  xmm0, xmm2
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 40                 # V_T, then scratch

        movsd   xmm0, [rip + c25]
        call    thermal_voltage
        movsd   [rsp], xmm0
        movsd   xmm0, [rip + c85]
        call    thermal_voltage
        mulsd   xmm0, [rip + kilo]
        movapd  xmm1, xmm0
        movsd   xmm0, [rsp]
        mulsd   xmm0, [rip + kilo]
        lea     rdi, [rip + fmt_vt]
        mov     eax, 2
        call    printf@PLT

        xor     ebx, ebx
.Lfwd:
        lea     rax, [rip + volts]
        movsd   xmm0, [rax + rbx*8]
        movsd   xmm1, [rip + i_s]
        movsd   xmm2, [rip + n_ideal]
        movsd   xmm3, [rsp]
        call    diode_current
        mulsd   xmm0, [rip + kilo]
        movapd  xmm1, xmm0
        lea     rax, [rip + volts]
        movsd   xmm0, [rax + rbx*8]
        lea     rdi, [rip + fmt_fwd]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lfwd

        xor     ebx, ebx
.Lneed:
        lea     rax, [rip + amps]
        movsd   xmm0, [rax + rbx*8]
        movsd   xmm1, [rip + i_s]
        movsd   xmm2, [rip + n_ideal]
        movsd   xmm3, [rsp]
        call    diode_voltage
        movapd  xmm1, xmm0
        lea     rax, [rip + amps]
        movsd   xmm0, [rax + rbx*8]
        mulsd   xmm0, [rip + kilo]
        lea     rdi, [rip + fmt_need]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lneed

        movsd   xmm0, [rip + ten]
        call    log@PLT
        movsd   xmm1, [rip + n_ideal]
        mulsd   xmm1, [rsp]
        mulsd   xmm1, xmm0
        mulsd   xmm1, [rip + kilo]      # n V_T ln 10, in mV
        movapd  xmm0, xmm1
        lea     rdi, [rip + fmt_ln10]
        mov     eax, 1
        call    printf@PLT

        xor     ebx, ebx
.Lled:
        lea     rax, [rbx + rbx*2]
        lea     rcx, [rip + leds]
        lea     rcx, [rcx + rax*8]
        movsd   xmm0, [rcx]
        subsd   xmm0, [rcx + 8]
        movsd   [rsp + 8], xmm0         # the resistor's voltage, supply - V_F
        divsd   xmm0, [rcx + 16]
        movsd   [rsp + 16], xmm0        # R = (supply - V_F) / I
        call    standard_above
        movsd   [rsp + 24], xmm0        # the E12 value to use
        lea     rax, [rbx + rbx*2]
        lea     rcx, [rip + leds]
        lea     rcx, [rcx + rax*8]
        movsd   xmm5, [rsp + 8]
        divsd   xmm5, xmm0
        mulsd   xmm5, [rip + kilo]      # the current it gives, in mA
        movsd   xmm6, [rsp + 8]
        mulsd   xmm6, [rsp + 8]
        divsd   xmm6, xmm0
        mulsd   xmm6, [rip + kilo]      # the power in the resistor, in mW
        movapd  xmm4, xmm0
        movsd   xmm3, [rsp + 16]
        movsd   xmm2, [rcx + 16]
        mulsd   xmm2, [rip + kilo]
        movsd   xmm1, [rcx]
        movsd   xmm0, [rcx + 8]
        lea     rdi, [rip + fmt_led]
        mov     eax, 7
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lled

        xor     ebx, ebx
.Lripple:
        lea     rax, [rip + caps]
        movsd   xmm2, [rax + rbx*8]
        movsd   xmm1, [rip + two]
        mulsd   xmm1, [rip + fifty]
        mulsd   xmm1, xmm2
        movsd   xmm3, [rip + one]
        divsd   xmm3, xmm1              # ripple = I / (2 f C), with I = 1 A
        movapd  xmm1, xmm3
        movapd  xmm0, xmm2
        mulsd   xmm0, [rip + mega]
        lea     rdi, [rip + fmt_rip]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lripple

        movsd   xmm1, [rip + two]
        mulsd   xmm1, [rip + sixty]
        mulsd   xmm1, [rip + one]
        movsd   xmm0, [rip + half]
        divsd   xmm0, xmm1              # C = I / (2 f ripple)
        mulsd   xmm0, [rip + mega]
        lea     rdi, [rip + fmt_cap]
        mov     eax, 1
        call    printf@PLT

        xor     eax, eax
        add     rsp, 40
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
