/* Charge, current, voltage, power and energy, and how long a battery lasts.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
electron:   .double 1.602176634e-19     # charge on one electron, in coulombs
milliamp:   .double 0.001
e15:        .double 1e15
two:        .double 2.0
five:       .double 5.0
fifth:      .double 0.2
hour:       .double 3600.0
thousand:   .double 1000.0
cell_volts: .double 3.7, 3.0
cell_mah:   .long 2000, 220
cell_loads: .long 200, 50, 10, 10, 2, 1
fmt_e:      .asciz "1 mA is %.3f x 10^15 electrons a second\n"
fmt_j:      .asciz "%.0f C lifted through %.0f V gains %.0f J\n"
fmt_w:      .asciz "5 V at 200 mA is %.2f W; for an hour that is %.0f J, or %.2f Wh\n"
fmt_cell:   .asciz "%d mAh at %.1f V holds %.2f Wh\n"
fmt_load:   .asciz "  at %d mA it lasts about %.1f h\n"

        .text
# energy_wh: capacity in mAh in xmm0, volts in xmm1.  E = Q V, with the charge in ampere-hours.
energy_wh:
        divsd   xmm0, [rip + thousand]
        mulsd   xmm0, xmm1
        ret

# runtime_h: capacity in mAh in xmm0, average current in mA in xmm1.  t = Q / I_avg.
runtime_h:
        divsd   xmm0, xmm1
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12

        movsd   xmm0, [rip + milliamp]
        divsd   xmm0, [rip + electron]
        divsd   xmm0, [rip + e15]
        lea     rdi, [rip + fmt_e]
        mov     eax, 1
        call    printf@PLT

        movsd   xmm0, [rip + two]       # coulombs
        movsd   xmm1, [rip + five]      # volts
        movapd  xmm2, xmm0
        mulsd   xmm2, xmm1
        lea     rdi, [rip + fmt_j]
        mov     eax, 3
        call    printf@PLT

        movsd   xmm0, [rip + five]
        mulsd   xmm0, [rip + fifth]     # watts = 5 V times 0.2 A
        movapd  xmm1, xmm0
        mulsd   xmm1, [rip + hour]
        movapd  xmm2, xmm0
        lea     rdi, [rip + fmt_w]
        mov     eax, 3
        call    printf@PLT

        xor     ebx, ebx                # cell
.Lcell:
        lea     rax, [rip + cell_mah]
        cvtsi2sd xmm0, dword ptr [rax + rbx*4]
        lea     rax, [rip + cell_volts]
        movsd   xmm1, [rax + rbx*8]
        call    energy_wh
        movapd  xmm1, xmm0              # watt-hours, the second double
        lea     rax, [rip + cell_volts]
        movsd   xmm0, [rax + rbx*8]
        lea     rax, [rip + cell_mah]
        mov     esi, [rax + rbx*4]
        lea     rdi, [rip + fmt_cell]
        mov     eax, 2
        call    printf@PLT
        xor     r12d, r12d              # load
.Lload:
        lea     rax, [rip + cell_mah]
        cvtsi2sd xmm0, dword ptr [rax + rbx*4]
        lea     rax, [rbx + rbx*2]
        add     rax, r12
        lea     rcx, [rip + cell_loads]
        mov     esi, [rcx + rax*4]
        cvtsi2sd xmm1, esi
        call    runtime_h               # xmm0 hours
        lea     rax, [rbx + rbx*2]
        add     rax, r12
        lea     rcx, [rip + cell_loads]
        mov     esi, [rcx + rax*4]      # the load again, for printing
        lea     rdi, [rip + fmt_load]
        mov     eax, 1
        call    printf@PLT
        inc     r12d
        cmp     r12d, 3
        jne     .Lload
        inc     ebx
        cmp     ebx, 2
        jne     .Lcell

        xor     eax, eax
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
