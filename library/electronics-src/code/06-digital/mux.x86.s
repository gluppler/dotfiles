/* A 2:1 multiplexer from gates, a 4:1 multiplexer from three of them, and a 2-to-4 decoder.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
fmt_head:   .asciz "S D0 D1  Y\n"
fmt_row:    .asciz "%d  %d  %d  %d\n"
fmt_mux4:   .asciz "4:1 with D3..D0 = %s, select %s: Y = %d\n"
fmt_dec:    .asciz "decoder input %s: Y3..Y0 = %s\n"

        .text
# mux2: s in edi, d0 in esi, d1 in edx.  Y = not S . D0 + S . D1
mux2:
        mov     eax, 1
        sub     eax, edi
        and     eax, esi                # not S . D0
        and     edx, edi                # S . D1
        or      eax, edx
        ret

# mux4: s1 in edi, s0 in esi, d in edx.  Two 2:1 multiplexers pick within each pair; a third picks the pair.
mux4:
        push    rbx
        push    r12
        push    r13
        push    r14
        sub     rsp, 8                  # keeps the stack aligned at calls
        mov     ebx, edi                # s1
        mov     r12d, esi               # s0
        mov     r13d, edx               # d
        mov     edi, r12d
        mov     esi, r13d
        and     esi, 1
        mov     edx, r13d
        shr     edx, 1
        and     edx, 1
        call    mux2
        mov     r14d, eax               # low: D1 or D0
        mov     edi, r12d
        mov     esi, r13d
        shr     esi, 2
        and     esi, 1
        mov     edx, r13d
        shr     edx, 3
        and     edx, 1
        call    mux2                    # high: D3 or D2
        mov     edx, eax
        mov     esi, r14d
        mov     edi, ebx
        call    mux2
        add     rsp, 8
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        ret

# decoder: a1 in edi, a0 in esi.  Exactly one output high: Y3 Y2 Y1 Y0 as a 4-bit number.
decoder:
        mov     eax, edi
        and     eax, esi
        shl     eax, 3                  # Y3 = A1 A0
        mov     ecx, 1
        sub     ecx, esi                # not A0
        mov     edx, edi
        and     edx, ecx
        shl     edx, 2
        or      eax, edx                # Y2 = A1 not A0
        mov     r8d, 1
        sub     r8d, edi                # not A1
        mov     edx, r8d
        and     edx, esi
        shl     edx, 1
        or      eax, edx                # Y1 = not A1 A0
        and     r8d, ecx
        or      eax, r8d                # Y0 = not A1 not A0
        ret

# bits: x in edi, n in esi, out at rdx.  Writes x as n binary digits and a terminating 0.
bits:
        mov     ecx, esi
1:      dec     ecx
        js      2f
        mov     eax, edi
        shr     eax, cl
        and     eax, 1
        add     eax, '0'
        mov     [rdx], al
        inc     rdx
        jmp     1b
2:      mov     byte ptr [rdx], 0
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        push    r14
        sub     rsp, 16                 # the texts a and b

        lea     rdi, [rip + fmt_head]
        xor     eax, eax
        call    printf@PLT
        xor     ebx, ebx                # k
.Ltable:
        mov     r12d, ebx
        shr     r12d, 2
        and     r12d, 1                 # s
        mov     r13d, ebx
        shr     r13d, 1
        and     r13d, 1                 # d0
        mov     r14d, ebx
        and     r14d, 1                 # d1
        mov     edi, r12d
        mov     esi, r13d
        mov     edx, r14d
        call    mux2
        mov     r8d, eax
        mov     ecx, r14d
        mov     edx, r13d
        mov     esi, r12d
        lea     rdi, [rip + fmt_row]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 8
        jne     .Ltable

        mov     edi, 11                 # D3..D0 = 1011
        mov     esi, 4
        mov     rdx, rsp
        call    bits
        xor     ebx, ebx                # the select lines S1 S0
.Lselect:
        mov     edi, ebx
        mov     esi, 2
        lea     rdx, [rsp + 8]
        call    bits
        mov     edi, ebx
        shr     edi, 1
        mov     esi, ebx
        and     esi, 1
        mov     edx, 11
        call    mux4
        mov     ecx, eax
        lea     rdx, [rsp + 8]
        mov     rsi, rsp
        lea     rdi, [rip + fmt_mux4]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lselect

        xor     ebx, ebx                # the decoder's input A1 A0
.Ldecode:
        mov     edi, ebx
        mov     esi, 2
        mov     rdx, rsp
        call    bits
        mov     edi, ebx
        shr     edi, 1
        mov     esi, ebx
        and     esi, 1
        call    decoder
        mov     edi, eax
        mov     esi, 4
        lea     rdx, [rsp + 8]
        call    bits
        lea     rdx, [rsp + 8]
        mov     rsi, rsp
        lea     rdi, [rip + fmt_dec]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Ldecode

        xor     eax, eax
        add     rsp, 16
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
