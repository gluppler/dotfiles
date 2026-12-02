/* Real, reactive and apparent power in a load with a phase angle, and correcting its power factor.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
pi:         .double 3.14159265358979323846
two:        .double 2.0
deg180:     .double 180.0
volts:      .double 230.0
freq:       .double 50.0
z_re:       .double 40.0                # a motor-like load, resistive and inductive
z_im:       .double 30.0
mega:       .double 1e6
angles:     .double 0.0, 90.0, 45.0
name0:      .asciz "a resistor"
name1:      .asciz "an ideal inductor"
name2:      .asciz "equal R and X"
fmt_load:   .asciz "%.0f V RMS across %.0f + %.0fj ohm: %.2f A, current lags by %.2f deg\n"
fmt_pqs:    .asciz "  P %.1f W, Q %.1f var, S %.1f VA, power factor %.3f\n"
fmt_cap:    .asciz "  %.1f uF across it supplies the %.1f var; the line current falls to %.2f A\n"
fmt_pf:     .asciz "  %s: power factor %.3f\n"

        .section .data.rel.ro
        .align 8
names:      .quad name0, name1, name2

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 40                 # i, phi, P, Q, S

        movsd   xmm0, [rip + z_re]
        movsd   xmm1, [rip + z_im]
        call    hypot@PLT               # |Z|
        movsd   xmm1, [rip + volts]
        divsd   xmm1, xmm0
        movsd   [rsp], xmm1             # i = V / |Z|
        movsd   xmm0, [rip + z_im]
        movsd   xmm1, [rip + z_re]
        call    atan2@PLT
        movsd   [rsp + 8], xmm0         # phi
        call    cos@PLT
        movsd   xmm1, [rip + volts]
        mulsd   xmm1, [rsp]
        mulsd   xmm1, xmm0
        movsd   [rsp + 16], xmm1        # P = V I cos phi
        movsd   xmm0, [rsp + 8]
        call    sin@PLT
        movsd   xmm1, [rip + volts]
        mulsd   xmm1, [rsp]
        mulsd   xmm1, xmm0
        movsd   [rsp + 24], xmm1        # Q = V I sin phi
        movsd   xmm1, [rip + volts]
        mulsd   xmm1, [rsp]
        movsd   [rsp + 32], xmm1        # S = V I

        movsd   xmm4, [rsp + 8]
        mulsd   xmm4, [rip + deg180]
        divsd   xmm4, [rip + pi]
        movsd   xmm3, [rsp]
        movsd   xmm2, [rip + z_im]
        movsd   xmm1, [rip + z_re]
        movsd   xmm0, [rip + volts]
        lea     rdi, [rip + fmt_load]
        mov     eax, 5
        call    printf@PLT

        movsd   xmm0, [rsp + 16]
        movsd   xmm1, [rsp + 24]
        movsd   xmm2, [rsp + 32]
        movapd  xmm3, xmm0
        divsd   xmm3, xmm2              # power factor P / S
        lea     rdi, [rip + fmt_pqs]
        mov     eax, 4
        call    printf@PLT

        movsd   xmm0, [rip + two]
        mulsd   xmm0, [rip + pi]
        mulsd   xmm0, [rip + freq]
        mulsd   xmm0, [rip + volts]
        mulsd   xmm0, [rip + volts]
        movsd   xmm1, [rsp + 24]
        divsd   xmm1, xmm0              # a capacitor whose reactive power cancels Q
        movapd  xmm0, xmm1
        mulsd   xmm0, [rip + mega]
        movsd   xmm1, [rsp + 24]
        movsd   xmm2, [rsp + 16]
        divsd   xmm2, [rip + volts]     # the line current once only P is drawn
        lea     rdi, [rip + fmt_cap]
        mov     eax, 3
        call    printf@PLT

        xor     ebx, ebx
.Lpf:
        lea     rax, [rip + angles]
        movsd   xmm0, [rax + rbx*8]
        mulsd   xmm0, [rip + pi]
        divsd   xmm0, [rip + deg180]
        call    cos@PLT
        lea     rax, [rip + names]
        mov     rsi, [rax + rbx*8]
        lea     rdi, [rip + fmt_pf]
        mov     eax, 1
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lpf

        xor     eax, eax
        add     rsp, 40
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
