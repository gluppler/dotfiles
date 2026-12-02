/* A photodiode's transimpedance amplifier, and an instrumentation amplifier reading a load cell.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
r_f:        .double 1e6
rail:       .double 3.3
one:        .double 1.0
ad620:      .double 49.4e3              # the AD620's gain resistor constant
r_g:        .double 499.0
sensitivity: .double 2e-3               # a 2 mV/V load cell
excitation: .double 5.0
capacity:   .double 10.0                # 10 kg full scale
currents:   .double 10e-9, 100e-9, 1e-6, 5e-6
rgs:        .double 49.4, 499.0, 5490.0
loads:      .double 0.0, 2.5, 10.0
kilo:       .double 1e3
giga:       .double 1e9
fmt_ok:     .asciz "photodiode %5.0f nA through 1M: %.3f V\n"
fmt_clip:   .asciz "photodiode %5.0f nA through 1M: %.3f V asked, clipped at %.1f V\n"
fmt_gain:   .asciz "AD620 with R_G %6.1f ohm: gain %6.1f\n"
fmt_cell:   .asciz "load cell at %4.1f kg: %.3f mV in, %.4f V out at gain %.1f\n"

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 8

        xor     ebx, ebx
.Lphoto:
        lea     rax, [rip + currents]
        movsd   xmm0, [rax + rbx*8]
        movapd  xmm1, xmm0
        mulsd   xmm1, [rip + r_f]       # v = I R_f
        mulsd   xmm0, [rip + giga]
        movsd   xmm2, [rip + rail]
        lea     rdi, [rip + fmt_ok]
        mov     eax, 2
        comisd  xmm1, xmm2
        jbe     1f
        lea     rdi, [rip + fmt_clip]   # beyond the rail it clips
        mov     eax, 3
1:      call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lphoto

        xor     ebx, ebx
.Lrg:
        lea     rax, [rip + rgs]
        movsd   xmm0, [rax + rbx*8]
        movsd   xmm1, [rip + ad620]
        divsd   xmm1, xmm0
        addsd   xmm1, [rip + one]       # G = 1 + 49.4k / R_G
        lea     rdi, [rip + fmt_gain]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lrg

        xor     ebx, ebx
.Lcell:
        lea     rax, [rip + loads]
        movsd   xmm0, [rax + rbx*8]
        movsd   xmm1, [rip + sensitivity]
        mulsd   xmm1, [rip + excitation]
        mulsd   xmm1, xmm0
        divsd   xmm1, [rip + capacity]  # the bridge's output
        movsd   xmm3, [rip + ad620]
        divsd   xmm3, [rip + r_g]
        addsd   xmm3, [rip + one]       # the gain with R_G 499 ohm
        movapd  xmm2, xmm1
        mulsd   xmm2, xmm3
        mulsd   xmm1, [rip + kilo]
        lea     rdi, [rip + fmt_cell]
        mov     eax, 4
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lcell

        xor     eax, eax
        add     rsp, 8
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
