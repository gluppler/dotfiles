/* Charge, current and energy in a capacitor, parallel plates, and capacitors combined.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
eps0:       .double 8.854187817e-12     # permittivity of free space, farads per metre
cap:        .double 100e-9
volts:      .double 5.0
half:       .double 0.5
one:        .double 1.0
super_v:    .double 2.7
slews:      .double 1e3, 1e6, 1e9
cases:      .double 1.0, 1e-4, 1e-3     # relative permittivity, area in m^2, gap in m
            .double 4.5, 1e-4, 1.6e-3
            .double 4.3, 1e-2, 0.1e-3
c10u:       .double 10e-6
c1u:        .double 1e-6
c10n:       .double 10e-9
kilo:       .double 1e3
mega:       .double 1e6
giga:       .double 1e9
tera:       .double 1e12
rate0:      .asciz "1 V/ms"
rate1:      .asciz "1 V/us"
rate2:      .asciz "1 V/ns"
name0:      .asciz "1 cm^2 in air, 1 mm apart"
name1:      .asciz "1 cm^2 pad over 1.6 mm FR-4"
name2:      .asciz "100 cm^2 of planes 0.1 mm apart"
fmt_q:      .asciz "100 nF at %.0f V: q = %.3f uC, W = %.3f uJ\n"
fmt_i:      .asciz "  changing at %s takes i = C dv/dt = %.1f mA\n"
fmt_super:  .asciz "a 1 F supercapacitor at 2.7 V holds %.3f J\n"
fmt_plate:  .asciz "%s: %.2f pF\n"
fmt_par:    .asciz "10 uF in parallel with 100 nF: %.2f uF\n"
fmt_ser:    .asciz "1 uF in series with 1 uF: %.2f uF; 100 nF in series with 10 nF: %.2f nF\n"

        .section .data.rel.ro
        .align 8
rates:      .quad rate0, rate1, rate2
names:      .quad name0, name1, name2

        .text
# plates: relative permittivity in xmm0, area in xmm1, gap in xmm2.  C = eps0 eps_r A / d.
plates:
        movsd   xmm3, [rip + eps0]
        mulsd   xmm3, xmm0
        mulsd   xmm3, xmm1
        divsd   xmm3, xmm2
        movapd  xmm0, xmm3
        ret

# series: a in xmm0, b in xmm1.  In series capacitors combine like resistors in parallel.
series:
        movsd   xmm2, [rip + one]
        divsd   xmm2, xmm0              # 1 / a
        movsd   xmm3, [rip + one]
        divsd   xmm3, xmm1              # 1 / b
        addsd   xmm2, xmm3
        movsd   xmm0, [rip + one]
        divsd   xmm0, xmm2
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 24                 # one saved result

        movsd   xmm0, [rip + volts]
        movsd   xmm1, [rip + cap]
        mulsd   xmm1, xmm0
        mulsd   xmm1, [rip + mega]      # q = C V, in uC
        movsd   xmm2, [rip + half]
        mulsd   xmm2, [rip + cap]
        mulsd   xmm2, xmm0
        mulsd   xmm2, xmm0
        mulsd   xmm2, [rip + mega]      # W = C V^2 / 2, in uJ
        lea     rdi, [rip + fmt_q]
        mov     eax, 3
        call    printf@PLT

        xor     ebx, ebx
.Lrate:
        lea     rax, [rip + slews]
        movsd   xmm0, [rip + cap]
        mulsd   xmm0, [rax + rbx*8]
        mulsd   xmm0, [rip + kilo]      # i = C dv/dt, in mA
        lea     rax, [rip + rates]
        mov     rsi, [rax + rbx*8]
        lea     rdi, [rip + fmt_i]
        mov     eax, 1
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lrate

        movsd   xmm0, [rip + half]
        mulsd   xmm0, [rip + one]
        mulsd   xmm0, [rip + super_v]
        mulsd   xmm0, [rip + super_v]   # C V^2 / 2 with C = 1 F
        lea     rdi, [rip + fmt_super]
        mov     eax, 1
        call    printf@PLT

        xor     ebx, ebx
.Lplate:
        lea     rax, [rbx + rbx*2]
        lea     rcx, [rip + cases]
        lea     rcx, [rcx + rax*8]
        movsd   xmm0, [rcx]
        movsd   xmm1, [rcx + 8]
        movsd   xmm2, [rcx + 16]
        call    plates
        mulsd   xmm0, [rip + tera]      # in pF
        lea     rax, [rip + names]
        mov     rsi, [rax + rbx*8]
        lea     rdi, [rip + fmt_plate]
        mov     eax, 1
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lplate

        movsd   xmm0, [rip + c10u]
        addsd   xmm0, [rip + cap]       # in parallel capacitors add
        mulsd   xmm0, [rip + mega]
        lea     rdi, [rip + fmt_par]
        mov     eax, 1
        call    printf@PLT

        movsd   xmm0, [rip + c1u]
        movsd   xmm1, [rip + c1u]
        call    series
        mulsd   xmm0, [rip + mega]
        movsd   [rsp], xmm0
        movsd   xmm0, [rip + cap]
        movsd   xmm1, [rip + c10n]
        call    series
        mulsd   xmm0, [rip + giga]
        movapd  xmm1, xmm0
        movsd   xmm0, [rsp]
        lea     rdi, [rip + fmt_ser]
        mov     eax, 2
        call    printf@PLT

        xor     eax, eax
        add     rsp, 24
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
