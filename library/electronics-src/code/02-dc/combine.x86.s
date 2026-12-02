/* Series and parallel resistors, and voltage and current dividers, with and without a load.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
rs:         .double 1000.0, 2200.0, 4700.0
ra:         .double 10e3, 1e3
rb:         .double 10e3, 10e3
loads:      .double 0.0, 1e6, 220e3, 100e3
one:        .double 1.0
thousand:   .double 1e3
five:       .double 5.0
r10k:       .double 10e3
r4k7:       .double 4.7e3
r100k:      .double 100e3
v4_2:       .double 4.2
i3m:        .double 3e-3
r2k:        .double 2e3
fmt_sp:     .asciz "1k, 2.2k and 4.7k: %.0f ohm in series, %.1f ohm in parallel\n"
fmt_pp:     .asciz "10k in parallel with 1k: %.1f ohm; two 10k: %.1f ohm\n"
fmt_div:    .asciz "5 V on 10k over 4.7k: %.3f V\n"
fmt_none:   .asciz "4.2 V on 100k over 100k with no load: %.3f V\n"
fmt_load:   .asciz "4.2 V on 100k over 100k with a %.0fk load: %.3f V\n"
fmt_cur:    .asciz "%.0f mA into 1k and 2k in parallel: %.3f mA through 1k, %.3f mA through 2k\n"

        .text
# series: n resistances at rdi, count in esi.  Returns their sum in xmm0.
series:
        xorpd   xmm0, xmm0
1:      addsd   xmm0, [rdi]
        add     rdi, 8
        dec     esi
        jnz     1b
        ret

# parallel: n resistances at rdi, count in esi.  In parallel the conductances add.
parallel:
        xorpd   xmm1, xmm1              # g
1:      movsd   xmm0, [rip + one]
        divsd   xmm0, [rdi]
        addsd   xmm1, xmm0
        add     rdi, 8
        dec     esi
        jnz     1b
        movsd   xmm0, [rip + one]
        divsd   xmm0, xmm1
        ret

# divider: vin in xmm0, r1 in xmm1, r2 in xmm2.  V_out = V_in R2 / (R1 + R2), unloaded.
divider:
        mulsd   xmm0, xmm2
        addsd   xmm1, xmm2
        divsd   xmm0, xmm1
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 24                 # a pair of resistances and one saved result

        lea     rdi, [rip + rs]
        mov     esi, 3
        call    series
        movsd   [rsp + 16], xmm0
        lea     rdi, [rip + rs]
        mov     esi, 3
        call    parallel
        movapd  xmm1, xmm0
        movsd   xmm0, [rsp + 16]
        lea     rdi, [rip + fmt_sp]
        mov     eax, 2
        call    printf@PLT

        lea     rdi, [rip + ra]
        mov     esi, 2
        call    parallel
        movsd   [rsp + 16], xmm0
        lea     rdi, [rip + rb]
        mov     esi, 2
        call    parallel
        movapd  xmm1, xmm0
        movsd   xmm0, [rsp + 16]
        lea     rdi, [rip + fmt_pp]
        mov     eax, 2
        call    printf@PLT

        movsd   xmm0, [rip + five]
        movsd   xmm1, [rip + r10k]
        movsd   xmm2, [rip + r4k7]
        call    divider
        lea     rdi, [rip + fmt_div]
        mov     eax, 1
        call    printf@PLT

        xor     ebx, ebx
.Lload:
        lea     rax, [rip + loads]
        movsd   xmm0, [rax + rbx*8]
        xorpd   xmm1, xmm1
        ucomisd xmm0, xmm1
        jne     1f
        movsd   xmm0, [rip + v4_2]      # no load: the lower resistor alone
        movsd   xmm1, [rip + r100k]
        movsd   xmm2, [rip + r100k]
        call    divider
        lea     rdi, [rip + fmt_none]
        mov     eax, 1
        call    printf@PLT
        jmp     2f
1:      movsd   xmm1, [rip + r100k]     # a load sits in parallel with the lower resistor
        movsd   [rsp], xmm1
        movsd   [rsp + 8], xmm0
        mov     rdi, rsp
        mov     esi, 2
        call    parallel
        movapd  xmm2, xmm0              # bottom
        movsd   xmm0, [rip + v4_2]
        movsd   xmm1, [rip + r100k]
        call    divider
        movapd  xmm1, xmm0
        lea     rax, [rip + loads]
        movsd   xmm0, [rax + rbx*8]
        divsd   xmm0, [rip + thousand]
        lea     rdi, [rip + fmt_load]
        mov     eax, 2
        call    printf@PLT
2:      inc     ebx
        cmp     ebx, 4
        jne     .Lload

        movsd   xmm3, [rip + i3m]       # i
        movsd   xmm4, [rip + thousand]  # r1
        movsd   xmm5, [rip + r2k]       # r2
        movapd  xmm6, xmm4
        addsd   xmm6, xmm5              # r1 + r2
        movapd  xmm0, xmm3
        mulsd   xmm0, [rip + thousand]  # i in mA
        movapd  xmm1, xmm3
        mulsd   xmm1, xmm5
        divsd   xmm1, xmm6
        mulsd   xmm1, [rip + thousand]  # i r2 / (r1 + r2), through 1k
        movapd  xmm2, xmm3
        mulsd   xmm2, xmm4
        divsd   xmm2, xmm6
        mulsd   xmm2, [rip + thousand]  # i r1 / (r1 + r2), through 2k
        lea     rdi, [rip + fmt_cur]
        mov     eax, 3
        call    printf@PLT

        xor     eax, eax
        add     rsp, 24
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
