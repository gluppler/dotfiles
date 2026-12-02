/* Thevenin and Norton equivalents, maximum power transfer, and a real source's sag.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
vs:         .double 12.0
r1:         .double 6e3                 # a divider, seen from across the lower resistor
r2:         .double 3e3
loads:      .double 500.0, 1e3, 2e3, 4e3, 8e3
cells:      .double 1.55, 0.15, 1.0     # open-circuit volts, internal ohms, load amps
            .double 3.0, 15.0, 0.03
thousand:   .double 1e3
hundred:    .double 100.0
four:       .double 4.0
v_oc:       .double 1.55
v_meas:     .double 1.40
one:        .double 1.0
aa:         .asciz "AA cell"
coin:       .asciz "coin cell"
fmt_th:     .asciz "12 V on 6k over 3k: V_th %.3f V, R_th %.0f ohm, I_N %.3f mA, V_oc / I_sc %.0f ohm\n"
fmt_load:   .asciz "  load %.0f ohm: %.3f V, %.3f mA, %.3f mW, %.0f%% efficient\n"
fmt_max:    .asciz "  the most power, at R_L = R_th: %.3f mW\n"
fmt_cell:   .asciz "%s: %.2f V open, %.2f ohm inside; at %.0f mA it gives %.3f V\n"
fmt_meas:   .asciz "measured %.2f V open and %.2f V at %.1f A: R_int = %.3f ohm\n"

        .section .data.rel.ro
        .align 8
names:      .quad aa, coin

        .text
# parallel: a in xmm0, b in xmm1.  Returns a b / (a + b).
parallel:
        movapd  xmm2, xmm0
        mulsd   xmm2, xmm1
        addsd   xmm0, xmm1
        divsd   xmm2, xmm0
        movapd  xmm0, xmm2
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 24                 # v_th, r_th

        movsd   xmm0, [rip + vs]
        mulsd   xmm0, [rip + r2]
        movsd   xmm1, [rip + r1]
        addsd   xmm1, [rip + r2]
        divsd   xmm0, xmm1              # the open-circuit voltage
        movsd   [rsp], xmm0
        movsd   xmm0, [rip + r1]
        movsd   xmm1, [rip + r2]
        call    parallel                # with the source zeroed, the battery becomes a wire
        movsd   [rsp + 8], xmm0
        movapd  xmm1, xmm0              # R_th
        movsd   xmm0, [rsp]             # V_th
        movapd  xmm4, xmm0
        divsd   xmm4, xmm1              # I_N, the short-circuit current
        movapd  xmm2, xmm4
        mulsd   xmm2, [rip + thousand]
        movapd  xmm3, xmm0
        divsd   xmm3, xmm4              # V_oc / I_sc
        lea     rdi, [rip + fmt_th]
        mov     eax, 4
        call    printf@PLT

        xor     ebx, ebx
.Lload:
        lea     rax, [rip + loads]
        movsd   xmm0, [rax + rbx*8]     # R_L
        movsd   xmm5, [rsp + 8]
        addsd   xmm5, xmm0              # R_th + R_L
        movsd   xmm6, [rsp]
        divsd   xmm6, xmm5              # i
        movapd  xmm1, xmm6
        mulsd   xmm1, xmm0              # i R_L
        movapd  xmm2, xmm6
        mulsd   xmm2, [rip + thousand]  # i in mA
        movapd  xmm3, xmm6
        mulsd   xmm3, xmm6
        mulsd   xmm3, xmm0
        mulsd   xmm3, [rip + thousand]  # i^2 R_L in mW
        movapd  xmm4, xmm0
        divsd   xmm4, xmm5
        mulsd   xmm4, [rip + hundred]   # efficiency, per cent
        lea     rdi, [rip + fmt_load]
        mov     eax, 5
        call    printf@PLT
        inc     ebx
        cmp     ebx, 5
        jne     .Lload

        movsd   xmm0, [rsp]
        mulsd   xmm0, xmm0
        movsd   xmm1, [rip + four]
        mulsd   xmm1, [rsp + 8]
        divsd   xmm0, xmm1
        mulsd   xmm0, [rip + thousand]  # V_th^2 / (4 R_th)
        lea     rdi, [rip + fmt_max]
        mov     eax, 1
        call    printf@PLT

        xor     ebx, ebx
.Lcell:
        lea     rax, [rbx + rbx*2]
        lea     rcx, [rip + cells]
        lea     rcx, [rcx + rax*8]
        movsd   xmm0, [rcx]             # volts open
        movsd   xmm1, [rcx + 8]         # ohms inside
        movsd   xmm2, [rcx + 16]
        mulsd   xmm2, [rip + thousand]  # load in mA
        movsd   xmm3, [rcx + 16]
        mulsd   xmm3, [rcx + 8]
        movapd  xmm4, xmm0
        subsd   xmm4, xmm3              # V - I R
        movapd  xmm3, xmm4
        lea     rax, [rip + names]
        mov     rsi, [rax + rbx*8]
        lea     rdi, [rip + fmt_cell]
        mov     eax, 4
        call    printf@PLT
        inc     ebx
        cmp     ebx, 2
        jne     .Lcell

        movsd   xmm0, [rip + v_oc]
        movsd   xmm1, [rip + v_meas]
        movsd   xmm2, [rip + one]       # amps
        movapd  xmm3, xmm0
        subsd   xmm3, xmm1
        divsd   xmm3, xmm2
        lea     rdi, [rip + fmt_meas]
        mov     eax, 4
        call    printf@PLT

        xor     eax, eax
        add     rsp, 24
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
