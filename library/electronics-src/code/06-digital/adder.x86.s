/* Four-bit two's complement: a ripple-carry adder built from full adders, negation by
   inverting and adding 1, overflow, and how far each carry ripples.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
values:     .long 0, 1, 5, 7, 8, 15
pairs:      .long 3, 4, 5, 3, 15, 1, 9, 12, 6, 10, 7, 9
fmt_neg:    .asciz "%s: unsigned %2d, signed %2d; negated %s = %2d\n"
fmt_add:    .asciz "%s + %s = %s: unsigned %2d + %2d = %2d carry %d, signed %2d + %2d = %2d overflow %d, carry chain %d\n"
fmt_ps:     .asciz "%2d-bit ripple adder at 200 ps per carry: %5d ps at worst\n"

        .text
# full_adder: a in edi, b in esi, carry in edx.
# Returns S = A xor B xor C_in in eax, and C_out = A B + C_in (A xor B) in edx.
full_adder:
        mov     eax, edi
        xor     eax, esi                # A xor B
        mov     ecx, edi
        and     ecx, esi                # A B
        mov     r8d, edx
        and     r8d, eax                # C_in (A xor B)
        xor     eax, edx                # S
        or      ecx, r8d
        mov     edx, ecx                # C_out
        ret

# ripple: x in edi, y in esi.  Adds two 4-bit numbers one bit at a time.
# Returns the sum in eax and every bit's carry out in edx.
ripple:
        push    rbx
        push    r12
        push    r13
        push    r14
        push    r15
        mov     r12d, edi               # x
        mov     r13d, esi               # y
        xor     r14d, r14d              # the sum
        xor     r15d, r15d              # the carries
        xor     edx, edx                # the carry into bit 0
        xor     ebx, ebx                # i
1:      mov     ecx, ebx
        mov     edi, r12d
        shr     edi, cl
        and     edi, 1
        mov     esi, r13d
        shr     esi, cl
        and     esi, 1
        call    full_adder
        mov     ecx, ebx
        shl     eax, cl
        or      r14d, eax               # total |= S << i
        mov     eax, edx
        shl     eax, cl
        or      r15d, eax               # carries |= C_out << i; edx carries on to the next bit
        inc     ebx
        cmp     ebx, 4
        jne     1b
        mov     eax, r14d
        mov     edx, r15d
        pop     r15
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        ret

# as_signed: x in edi.  The top bit counts as -8.
as_signed:
        lea     eax, [rdi - 16]
        test    edi, 8
        cmovz   eax, edi
        ret

# longest_run: carries in edi.  The most bits in a row that pass a carry on: the delay, in carry delays.
longest_run:
        xor     eax, eax                # best
        xor     edx, edx                # run
        xor     ecx, ecx                # i
1:      mov     r8d, edi
        shr     r8d, cl
        and     r8d, 1
        inc     edx
        test    r8d, r8d
        cmovz   edx, r8d                # run = carry ? run + 1 : 0
        cmp     edx, eax
        cmovg   eax, edx
        inc     ecx
        cmp     ecx, 4
        jne     1b
        ret

# bits4: x in edi, out at rsi.  Writes x as four binary digits and a terminating 0.
bits4:
        mov     ecx, 3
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
        push    r15
        sub     rsp, 88                 # 7 printf arguments on the stack, then the texts a, b, c

        xor     ebx, ebx
.Lneg:
        lea     rax, [rip + values]
        mov     r12d, [rax + rbx*4]     # x
        mov     edi, r12d
        not     edi
        and     edi, 15                 # invert every bit ...
        mov     esi, 1                  # ... then add 1
        call    ripple
        mov     r13d, eax               # -x
        mov     edi, r12d
        lea     rsi, [rsp + 56]
        call    bits4
        mov     edi, r13d
        lea     rsi, [rsp + 64]
        call    bits4
        mov     edi, r13d
        call    as_signed
        mov     r9d, eax
        lea     r8, [rsp + 64]
        mov     edi, r12d
        call    as_signed
        mov     ecx, eax
        mov     edx, r12d
        lea     rsi, [rsp + 56]
        lea     rdi, [rip + fmt_neg]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 6
        jne     .Lneg

        xor     ebx, ebx
.Ladd:
        lea     rax, [rip + pairs]
        mov     r12d, [rax + rbx*8]     # x
        mov     r13d, [rax + rbx*8 + 4] # y
        mov     edi, r12d
        mov     esi, r13d
        call    ripple
        mov     r14d, eax               # s
        mov     r15d, edx               # carries
        mov     edi, r12d
        lea     rsi, [rsp + 56]
        call    bits4
        mov     edi, r13d
        lea     rsi, [rsp + 64]
        call    bits4
        mov     edi, r14d
        lea     rsi, [rsp + 72]
        call    bits4
        mov     edi, r15d
        call    longest_run
        mov     [rsp + 48], rax         # the carry chain
        mov     eax, r15d
        shr     eax, 2
        mov     ecx, r15d
        shr     ecx, 3
        xor     eax, ecx
        and     eax, 1                  # overflow: the carry into the top bit differs from the carry out
        mov     [rsp + 40], rax
        mov     edi, r14d
        call    as_signed
        cdqe
        mov     [rsp + 32], rax
        mov     edi, r13d
        call    as_signed
        cdqe
        mov     [rsp + 24], rax
        mov     edi, r12d
        call    as_signed
        cdqe
        mov     [rsp + 16], rax
        mov     eax, r15d
        shr     eax, 3
        and     eax, 1                  # the carry out
        mov     [rsp + 8], rax
        mov     [rsp], r14
        mov     r9d, r13d
        mov     r8d, r12d
        lea     rcx, [rsp + 72]
        lea     rdx, [rsp + 64]
        lea     rsi, [rsp + 56]
        lea     rdi, [rip + fmt_add]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 6
        jne     .Ladd

        mov     ebx, 4                  # n
.Lwidth:
        imul    edx, ebx, 200
        mov     esi, ebx
        lea     rdi, [rip + fmt_ps]
        xor     eax, eax
        call    printf@PLT
        add     ebx, ebx
        cmp     ebx, 64
        jle     .Lwidth

        xor     eax, eax
        add     rsp, 88
        pop     r15
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
