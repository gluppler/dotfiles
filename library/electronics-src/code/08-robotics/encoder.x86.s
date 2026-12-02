/* A quadrature decoder: the lookup table generated from the state sequence, a shaft turning
   forwards then backwards with one missed edge, and speed from the count.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
two_pi:     .double 6.283185307179586476925286766559
counts_rev: .double 1440.0              # counts a revolution: 360 lines, four edges each
dt:         .double 0.01                # the sampling period, s
k_96:       .double 96.0
k_60:       .double 60.0
three:      .double 3.0
k_0032:     .double 0.0032
sequence:   .long 0, 0, 1, 0, 1, 1, 0, 1   # A and B turning forwards: A leads B by a quarter cycle
ab00:       .asciz "00"
ab01:       .asciz "01"
ab10:       .asciz "10"
ab11:       .asciz "11"
comma:      .asciz ", "
empty:      .asciz ""
missed_txt: .asciz ", an edge missed"
fmt_open:   .asciz "step[16] = {"
fmt_item:   .asciz "%s%d"
fmt_close:  .asciz "}\n"
fmt_edge:   .asciz "%s -> %s: step %2d, count %2d%s\n"
fmt_errors: .asciz "errors: %d\n"
fmt_fast:   .asciz "96 counts in 10 ms: omega = 2 pi dn / (N dt) = %.3f rad/s, %.0f rpm\n"
fmt_slow:   .asciz "slowly, 3 counts in 10 ms reads %.3f rad/s; timing 3.2 ms between edges reads %.3f rad/s\n"

        .section .data.rel.ro
        .align 8
ab_text:    .quad ab00, ab01, ab10, ab11

        .bss
        .align 4
step:       .zero 64                    # previous AB in bits 3 and 2, new AB in bits 1 and 0

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        push    r14
        push    r15
        sub     rsp, 8                  # keeps the stack aligned at calls

# +1 forwards, -1 backwards, 0 otherwise.
        lea     r8, [rip + sequence]
        lea     r9, [rip + step]
        xor     ecx, ecx                # k
1:      mov     eax, [r8 + rcx*8]       # a
        mov     edx, [r8 + rcx*8 + 4]   # b
        lea     r10d, [rcx + 1]
        and     r10d, 3
        mov     r11d, [r8 + r10*8]      # the next a
        mov     r10d, [r8 + r10*8 + 4]  # the next b
        mov     esi, eax
        shl     esi, 3
        mov     edi, edx
        shl     edi, 2
        or      esi, edi
        mov     edi, r11d
        shl     edi, 1
        or      esi, edi
        or      esi, r10d
        mov     dword ptr [r9 + rsi*4], 1
        mov     esi, r11d
        shl     esi, 3
        mov     edi, r10d
        shl     edi, 2
        or      esi, edi
        mov     edi, eax
        shl     edi, 1
        or      esi, edi
        or      esi, edx
        mov     dword ptr [r9 + rsi*4], -1
        inc     ecx
        cmp     ecx, 4
        jne     1b
        lea     rdi, [rip + fmt_open]
        xor     eax, eax
        call    printf@PLT
        xor     ebx, ebx
2:      lea     rsi, [rip + comma]
        lea     rax, [rip + empty]
        test    ebx, ebx
        cmovz   rsi, rax
        lea     rax, [rip + step]
        mov     edx, [rax + rbx*4]
        lea     rdi, [rip + fmt_item]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 16
        jne     2b
        lea     rdi, [rip + fmt_close]
        xor     eax, eax
        call    printf@PLT

# Ten edges forwards, six back, a jump of two places (an edge missed), and two more forwards.
        xor     ebx, ebx                # k
        xor     r12d, r12d              # place
        xor     r13d, r13d              # count
        xor     r14d, r14d              # errors
        xor     r15d, r15d              # last AB
.Ledge:
        mov     eax, 1
        cmp     ebx, 10
        jl      3f
        mov     eax, -1
        cmp     ebx, 16
        jl      3f
        mov     eax, 2
        je      3f
        mov     eax, 1
3:      add     eax, r12d
        add     eax, 4
        and     eax, 3
        mov     r12d, eax               # place = (place + move + 4) mod 4
        lea     rcx, [rip + sequence]
        mov     edx, [rcx + rax*8]
        shl     edx, 1
        or      edx, [rcx + rax*8 + 4]  # now AB
        mov     eax, r15d
        shl     eax, 2
        or      eax, edx
        lea     rcx, [rip + step]
        mov     ecx, [rcx + rax*4]      # the step
        add     r13d, ecx
        mov     eax, r15d
        xor     eax, edx
        cmp     eax, 3                  # both lines changed at once: the table cannot say which way
        sete    al
        movzx   eax, al
        add     r14d, eax
        lea     r9, [rip + missed_txt]
        lea     r10, [rip + empty]
        test    eax, eax
        cmovz   r9, r10
        mov     r8d, r13d
        mov     r11d, edx
        lea     r10, [rip + ab_text]
        mov     rdx, [r10 + r11*8]
        mov     rsi, [r10 + r15*8]
        mov     r15d, r11d              # last = now
        lea     rdi, [rip + fmt_edge]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 19
        jne     .Ledge
        mov     esi, r14d
        lea     rdi, [rip + fmt_errors]
        xor     eax, eax
        call    printf@PLT

        movsd   xmm1, [rip + counts_rev]
        mulsd   xmm1, [rip + dt]        # N dt
        movsd   xmm0, [rip + two_pi]
        mulsd   xmm0, [rip + k_96]
        divsd   xmm0, xmm1              # omega = 2 pi dn / (N dt)
        movsd   xmm2, [rip + k_96]
        divsd   xmm2, xmm1
        mulsd   xmm2, [rip + k_60]
        movsd   xmm1, xmm2              # rpm
        lea     rdi, [rip + fmt_fast]
        mov     eax, 2
        call    printf@PLT
        movsd   xmm2, [rip + counts_rev]
        mulsd   xmm2, [rip + dt]
        movsd   xmm0, [rip + two_pi]
        mulsd   xmm0, [rip + three]
        divsd   xmm0, xmm2
        movsd   xmm1, [rip + counts_rev]
        mulsd   xmm1, [rip + k_0032]
        movsd   xmm2, [rip + two_pi]
        divsd   xmm2, xmm1
        movsd   xmm1, xmm2
        lea     rdi, [rip + fmt_slow]
        mov     eax, 2
        call    printf@PLT

        xor     eax, eax
        add     rsp, 8
        pop     r15
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
