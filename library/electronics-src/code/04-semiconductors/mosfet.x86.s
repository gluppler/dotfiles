/* A MOSFET's drain current in its regions, its loss as a switch, and CMOS switching power.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
k_param:    .double 2.0                 # A/V^2
vth:        .double 1.5                 # V
half:       .double 0.5
one:        .double 1.0
gates:      .double 1.0, 2.5, 3.3
drains:     .double 0.2, 1.0, 3.0
switches:   .double 2.0, 0.030          # amps, ohms
            .double 5.0, 0.030
            .double 10.0, 0.025
alpha:      .double 0.1
c_sw:       .double 1e-9
chips:      .double 3.3, 100e6          # volts, hertz
            .double 1.8, 100e6
            .double 1.8, 50e6
            .double 1.0, 1e9
kilo:       .double 1e3
mega:       .double 1e6
off:        .asciz "off"
triode:     .asciz "triode"
saturation: .asciz "saturation"
fmt_i:      .asciz "v_GS %.1f V, v_DS %.1f V: %.3f A, %s\n"
fmt_r:      .asciz "  near v_DS = 0 it is a resistor of 1 / (k (v_GS - V_th)) = %.3f ohm\n"
fmt_sw:     .asciz "%.0f A through %.0f mohm: %.3f W\n"
fmt_cmos:   .asciz "CMOS, alpha %.1f, 1 nF switched, %.1f V at %.0f MHz: %.1f mW\n"

        .section .data.rel.ro
        .align 8
regions:    .quad off, triode, saturation

        .text
# drain_current: k in xmm0, V_th in xmm1, v_GS in xmm2, v_DS in xmm3.  The square-law model.
# Returns the current in xmm0 and the region in eax: 0 off, 1 triode, 2 saturation.
drain_current:
        subsd   xmm2, xmm1              # vov = v_GS - V_th, the overdrive above threshold
        xorpd   xmm4, xmm4
        comisd  xmm2, xmm4
        ja      1f
        xor     eax, eax                # off
        xorpd   xmm0, xmm0
        ret
1:      comisd  xmm3, xmm2
        jae     2f
        mov     eax, 1                  # triode: k (vov v_DS - v_DS^2 / 2)
        mulsd   xmm2, xmm3
        movsd   xmm4, [rip + half]
        mulsd   xmm4, xmm3
        mulsd   xmm4, xmm3
        subsd   xmm2, xmm4
        mulsd   xmm0, xmm2
        ret
2:      mov     eax, 2                  # saturation: k vov^2 / 2
        movsd   xmm4, [rip + half]
        mulsd   xmm4, xmm0
        mulsd   xmm4, xmm2
        mulsd   xmm4, xmm2
        movapd  xmm0, xmm4
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12

        xor     ebx, ebx                # gate
.Lgate:
        xor     r12d, r12d              # drain
.Ldrain:
        lea     rax, [rip + gates]
        movsd   xmm2, [rax + rbx*8]
        lea     rax, [rip + drains]
        movsd   xmm3, [rax + r12*8]
        movsd   xmm0, [rip + k_param]
        movsd   xmm1, [rip + vth]
        call    drain_current
        movapd  xmm2, xmm0
        lea     rcx, [rip + regions]
        mov     rsi, [rcx + rax*8]
        lea     rax, [rip + gates]
        movsd   xmm0, [rax + rbx*8]
        lea     rax, [rip + drains]
        movsd   xmm1, [rax + r12*8]
        lea     rdi, [rip + fmt_i]
        mov     eax, 3
        call    printf@PLT
        inc     r12d
        cmp     r12d, 3
        jne     .Ldrain
        lea     rax, [rip + gates]
        movsd   xmm1, [rax + rbx*8]
        comisd  xmm1, [rip + vth]
        jbe     1f                      # only above threshold
        subsd   xmm1, [rip + vth]
        mulsd   xmm1, [rip + k_param]
        movsd   xmm0, [rip + one]
        divsd   xmm0, xmm1              # 1 / (k (v_GS - V_th))
        lea     rdi, [rip + fmt_r]
        mov     eax, 1
        call    printf@PLT
1:      inc     ebx
        cmp     ebx, 3
        jne     .Lgate

        xor     ebx, ebx
.Lswitch:
        mov     rax, rbx
        shl     rax, 4
        lea     rcx, [rip + switches]
        add     rcx, rax
        movsd   xmm0, [rcx]             # I
        movsd   xmm1, [rcx + 8]         # R_DS(on)
        movapd  xmm2, xmm0
        mulsd   xmm2, xmm0
        mulsd   xmm2, xmm1              # I^2 R
        mulsd   xmm1, [rip + kilo]
        lea     rdi, [rip + fmt_sw]
        mov     eax, 3
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lswitch

        xor     ebx, ebx
.Lchip:
        mov     rax, rbx
        shl     rax, 4
        lea     rcx, [rip + chips]
        add     rcx, rax
        movsd   xmm1, [rcx]             # V
        movsd   xmm2, [rcx + 8]         # f
        movsd   xmm3, [rip + alpha]
        mulsd   xmm3, [rip + c_sw]
        mulsd   xmm3, xmm1
        mulsd   xmm3, xmm1
        mulsd   xmm3, xmm2
        mulsd   xmm3, [rip + kilo]      # alpha C V^2 f, in mW
        divsd   xmm2, [rip + mega]
        movsd   xmm0, [rip + alpha]
        lea     rdi, [rip + fmt_cmos]
        mov     eax, 4
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lchip

        xor     eax, eax
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
