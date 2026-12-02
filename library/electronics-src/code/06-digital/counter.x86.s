/* A binary counter as a frequency divider, timed the way a logic analyser would,
   and a shift register taking in a byte one bit per clock.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
period:     .double 62.5                # ns: a 16 MHz clock
minus_one:  .double -1.0
mega:       .double 1e6
f_clk:      .double 16e6
kilo:       .double 1e3
fmt_q:      .asciz "Q%d: measured %8.3f kHz, f_clk / 2^%d = %8.3f kHz\n"
fmt_clock:  .asciz "clock %d: in %d, outputs %s\n"

        .text
# bits8: x in edi, out at rsi.  Writes x as eight binary digits and a terminating 0.
bits8:
        mov     ecx, 7
1:      mov     eax, edi
        shr     eax, cl
        and     eax, 1
        add     eax, '0'
        mov     [rsi], al
        inc     rsi
        dec     ecx
        jns     1b
        mov     byte ptr [rsi], 0
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        push    r14
        sub     rsp, 144                # first[8], second[8]: when each output first and next rose; text

        movsd   xmm0, [rip + minus_one]
        xor     eax, eax
1:      movsd   [rsp + rax*8], xmm0     # not yet seen
        inc     eax
        cmp     eax, 16
        jne     1b
        xor     r12d, r12d              # count
        mov     ebx, 1                  # k: clock edges at k * period
.Ledge:
        mov     r13d, r12d              # the count before the edge
        inc     r12d
        and     r12d, 255               # (count + 1) mod 256
        cvtsi2sd xmm1, ebx
        mulsd   xmm1, [rip + period]    # the edge's time
        xor     ecx, ecx                # bit
.Lbit:
        mov     eax, r13d
        not     eax
        and     eax, r12d
        shr     eax, cl
        test    eax, 1
        jz      2f                      # this output did not rise
        xorpd   xmm2, xmm2
        comisd  xmm2, [rsp + rcx*8]
        jbe     3f
        movsd   [rsp + rcx*8], xmm1     # its first rise
        jmp     2f
3:      comisd  xmm2, [rsp + rcx*8 + 64]
        jbe     2f
        movsd   [rsp + rcx*8 + 64], xmm1 # its second
2:      inc     ecx
        cmp     ecx, 8
        jne     .Lbit
        inc     ebx
        cmp     ebx, 512
        jle     .Ledge

        xor     ebx, ebx                # bit
.Lfreq:
        movsd   xmm1, [rsp + rbx*8 + 64]
        subsd   xmm1, [rsp + rbx*8]     # one period of this output, ns
        movsd   xmm0, [rip + mega]
        divsd   xmm0, xmm1              # in kHz
        lea     edx, [rbx + 1]
        mov     eax, 1
        mov     ecx, edx
        shl     eax, cl
        cvtsi2sd xmm2, eax
        movsd   xmm1, [rip + f_clk]
        divsd   xmm1, xmm2
        divsd   xmm1, [rip + kilo]      # f_clk / 2^(bit + 1), in kHz
        mov     esi, ebx
        lea     rdi, [rip + fmt_q]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 8
        jne     .Lfreq

        xor     r12d, r12d              # the shift register
        xor     ebx, ebx                # k
.Lshift:
        mov     ecx, 7
        sub     ecx, ebx
        mov     r13d, 0xB2              # 10110010, most significant bit first
        shr     r13d, cl
        and     r13d, 1                 # in
        shl     r12d, 1
        or      r12d, r13d
        and     r12d, 255
        mov     edi, r12d
        lea     rsi, [rsp + 128]
        call    bits8
        lea     rcx, [rsp + 128]
        mov     edx, r13d
        lea     esi, [rbx + 1]
        lea     rdi, [rip + fmt_clock]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 8
        jne     .Lshift

        xor     eax, eax
        add     rsp, 144
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
