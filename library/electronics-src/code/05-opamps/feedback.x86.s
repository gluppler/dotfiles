/* Open-loop gain, what negative feedback makes of it, and the limits set by bandwidth and slew rate.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
pi:         .double 3.14159265358979323846
two:        .double 2.0
one:        .double 1.0
hundred:    .double 100.0
open_a:     .double 100000.0
rail:       .double 12.0
beta:       .double 0.01
gbw:        .double 1e6
v_p:        .double 5.0
diffs:      .double 1e-6, 10e-6, 100e-6, 1e-3
gains:      .double 1e3, 1e4, 1e5, 1e6
closed:     .double 1.0, 10.0, 100.0, 1000.0
slews:      .double 0.3e6, 0.6e6, 9e6, 13e6
kilo:       .double 1e3
mega:       .double 1e6
name0:      .asciz "LM358"
name1:      .asciz "MCP6002"
name2:      .asciz "NE5532"
name3:      .asciz "TL072"
fmt_open:   .asciz "open loop, inputs %4.0f uV apart: A (v+ - v-) = %5.1f V, the output reaches %4.1f V\n"
fmt_closed: .asciz "A %7.0f with beta %.2f: closed-loop gain %.3f, %.3f%% short of 1 / beta\n"
fmt_gbw:    .asciz "GBW 1 MHz at a gain of %4.0f: bandwidth %7.1f kHz\n"
fmt_slew:   .asciz "%-8s at %4.1f V/us: a %.0f V peak sine is full size up to %6.1f kHz\n"

        .section .data.rel.ro
        .align 8
names:      .quad name0, name1, name2, name3

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 8

        xor     ebx, ebx
.Lopen:
        lea     rax, [rip + diffs]
        movsd   xmm0, [rax + rbx*8]
        movsd   xmm1, [rip + open_a]
        mulsd   xmm1, xmm0              # A (v+ - v-)
        movapd  xmm2, xmm1
        minsd   xmm2, [rip + rail]      # but no further than the rail
        mulsd   xmm0, [rip + mega]
        lea     rdi, [rip + fmt_open]
        mov     eax, 3
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lopen

        xor     ebx, ebx
.Lclosed:
        lea     rax, [rip + gains]
        movsd   xmm0, [rax + rbx*8]     # A
        movapd  xmm2, xmm0
        mulsd   xmm2, [rip + beta]
        movsd   xmm3, [rip + one]
        addsd   xmm3, xmm2
        movapd  xmm2, xmm0
        divsd   xmm2, xmm3              # A / (1 + A beta)
        movsd   xmm3, [rip + one]
        divsd   xmm3, [rip + beta]
        subsd   xmm3, xmm2
        mulsd   xmm3, [rip + beta]
        mulsd   xmm3, [rip + hundred]   # how far short of 1 / beta, per cent
        movsd   xmm1, [rip + beta]
        lea     rdi, [rip + fmt_closed]
        mov     eax, 4
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lclosed

        xor     ebx, ebx
.Lgbw:
        lea     rax, [rip + closed]
        movsd   xmm0, [rax + rbx*8]
        movsd   xmm1, [rip + gbw]
        divsd   xmm1, xmm0
        divsd   xmm1, [rip + kilo]      # GBW / gain, in kHz
        lea     rdi, [rip + fmt_gbw]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lgbw

        xor     ebx, ebx
.Lslew:
        lea     rax, [rip + slews]
        movsd   xmm3, [rax + rbx*8]
        movsd   xmm0, xmm3
        divsd   xmm0, [rip + mega]      # in V/us
        movsd   xmm1, [rip + v_p]
        movsd   xmm4, [rip + two]
        mulsd   xmm4, [rip + pi]
        mulsd   xmm4, xmm1
        movapd  xmm2, xmm3
        divsd   xmm2, xmm4
        divsd   xmm2, [rip + kilo]      # f = SR / (2 pi V_p), in kHz
        lea     rax, [rip + names]
        mov     rsi, [rax + rbx*8]
        lea     rdi, [rip + fmt_slew]
        mov     eax, 3
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lslew

        xor     eax, eax
        add     rsp, 8
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
