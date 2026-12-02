/* Every two-input gate's truth table, Boolean identities checked on every input,
   and NOT, AND, OR and XOR built from NAND gates alone.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
fmt_head:   .asciz "A B  AND OR XOR NAND NOR XNOR\n"
fmt_row:    .asciz "%d %d   %d   %d   %d    %d    %d    %d\n"
fmt_holds:  .asciz "holds for %d of 8 inputs: %s\n"
fmt_built:  .asciz "%s: right on %d of 4 inputs\n"
rule0:      .asciz "A + 0 = A"
rule1:      .asciz "A . 1 = A"
rule2:      .asciz "A + not A = 1"
rule3:      .asciz "A . not A = 0"
rule4:      .asciz "A + A = A"
rule5:      .asciz "A + A B = A"
rule6:      .asciz "A + not A B = A + B"
rule7:      .asciz "A (B + C) = A B + A C"
rule8:      .asciz "not (A B) = not A + not B"
rule9:      .asciz "not (A + B) = not A . not B"
built0:     .asciz "NOT from 1 NAND"
built1:     .asciz "AND from 2 NANDs"
built2:     .asciz "OR from 3 NANDs"
built3:     .asciz "XOR from 4 NANDs"
# The switch in rule, as a table of each case's distance from the table.
        .align 4
cases:      .long .Lr0 - cases, .Lr1 - cases, .Lr2 - cases, .Lr3 - cases, .Lr4 - cases
            .long .Lr5 - cases, .Lr6 - cases, .Lr7 - cases, .Lr8 - cases, .Lr9 - cases

        .section .data.rel.ro
        .align 8
names:      .quad rule0, rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9
builts:     .quad built0, built1, built2, built3

        .text
# nand: a in edi, b in esi.  1 - (a b).
nand:
        mov     eax, edi
        and     eax, esi
        neg     eax
        inc     eax
        ret

# rule: identity n in edi, tested at a in esi, b in edx, c in ecx.  Returns 1 if it holds.
# Each case leaves its left side in eax and its right side in r8d.
rule:
        lea     r9, [rip + cases]
        movsxd  rax, dword ptr [r9 + rdi*4]
        add     rax, r9
        jmp     rax
.Lr0:   mov     eax, esi                # A + 0 = A
        or      eax, 0
        mov     r8d, esi
        jmp     .Lcompare
.Lr1:   mov     eax, esi                # A . 1 = A
        and     eax, 1
        mov     r8d, esi
        jmp     .Lcompare
.Lr2:   mov     eax, 1                  # A + not A = 1
        sub     eax, esi
        or      eax, esi
        mov     r8d, 1
        jmp     .Lcompare
.Lr3:   mov     eax, 1                  # A . not A = 0
        sub     eax, esi
        and     eax, esi
        xor     r8d, r8d
        jmp     .Lcompare
.Lr4:   mov     eax, esi                # A + A = A
        or      eax, esi
        mov     r8d, esi
        jmp     .Lcompare
.Lr5:   mov     eax, esi                # A + A B = A
        and     eax, edx
        or      eax, esi
        mov     r8d, esi
        jmp     .Lcompare
.Lr6:   mov     eax, 1                  # A + not A B = A + B
        sub     eax, esi
        and     eax, edx
        or      eax, esi
        mov     r8d, esi
        or      r8d, edx
        jmp     .Lcompare
.Lr7:   mov     eax, edx                # A (B + C) = A B + A C
        or      eax, ecx
        and     eax, esi
        mov     r8d, esi
        and     r8d, edx
        mov     r9d, esi
        and     r9d, ecx
        or      r8d, r9d
        jmp     .Lcompare
.Lr8:   mov     eax, esi                # not (A B) = not A + not B
        and     eax, edx
        neg     eax
        inc     eax
        mov     r8d, 1
        sub     r8d, esi
        mov     r9d, 1
        sub     r9d, edx
        or      r8d, r9d
        jmp     .Lcompare
.Lr9:   mov     eax, esi                # not (A + B) = not A . not B
        or      eax, edx
        neg     eax
        inc     eax
        mov     r8d, 1
        sub     r8d, esi
        mov     r9d, 1
        sub     r9d, edx
        and     r8d, r9d
.Lcompare:
        cmp     eax, r8d
        sete    al
        movzx   eax, al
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
        sub     rsp, 56                 # three printf arguments on the stack; matches[4]

        lea     rdi, [rip + fmt_head]
        xor     eax, eax
        call    printf@PLT
        xor     r12d, r12d              # a
.La:
        xor     r13d, r13d              # b
.Lb:
        mov     eax, r12d
        xor     eax, r13d
        neg     eax
        inc     eax
        mov     [rsp + 16], rax         # XNOR
        mov     eax, r12d
        or      eax, r13d
        neg     eax
        inc     eax
        mov     [rsp + 8], rax          # NOR
        mov     edi, r12d
        mov     esi, r13d
        call    nand
        mov     [rsp], rax              # NAND
        mov     r9d, r12d
        xor     r9d, r13d               # XOR
        mov     r8d, r12d
        or      r8d, r13d               # OR
        mov     ecx, r12d
        and     ecx, r13d               # AND
        mov     edx, r13d
        mov     esi, r12d
        lea     rdi, [rip + fmt_row]
        xor     eax, eax
        call    printf@PLT
        inc     r13d
        cmp     r13d, 1
        jle     .Lb
        inc     r12d
        cmp     r12d, 1
        jle     .La

        xor     ebx, ebx                # n
.Lrule:
        xor     r12d, r12d              # how many inputs it holds for
        xor     r13d, r13d              # k: the inputs a, b, c as its three bits
.Linput:
        mov     edi, ebx
        mov     esi, r13d
        shr     esi, 2
        and     esi, 1
        mov     edx, r13d
        shr     edx, 1
        and     edx, 1
        mov     ecx, r13d
        and     ecx, 1
        call    rule
        add     r12d, eax
        inc     r13d
        cmp     r13d, 8
        jne     .Linput
        lea     rax, [rip + names]
        mov     rdx, [rax + rbx*8]
        mov     esi, r12d
        lea     rdi, [rip + fmt_holds]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 10
        jne     .Lrule

# NAND alone: NOT is a NAND with its inputs joined; the rest follow.
        mov     qword ptr [rsp + 24], 0
        mov     qword ptr [rsp + 32], 0 # matches[4]
        xor     ebx, ebx                # k
.Lnand:
        mov     r12d, ebx
        shr     r12d, 1
        and     r12d, 1                 # a
        mov     r13d, ebx
        and     r13d, 1                 # b
        mov     edi, r12d
        mov     esi, r13d
        call    nand
        mov     r14d, eax               # t = nand(a, b)
        mov     edi, r12d
        mov     esi, r12d
        call    nand
        mov     ecx, 1
        sub     ecx, r12d
        cmp     eax, ecx
        sete    al
        movzx   eax, al
        add     [rsp + 24], eax         # NOT: nand(a, a) == not a
        mov     edi, r14d
        mov     esi, r14d
        call    nand
        mov     ecx, r12d
        and     ecx, r13d
        cmp     eax, ecx
        sete    al
        movzx   eax, al
        add     [rsp + 28], eax         # AND: nand(t, t) == a b
        mov     edi, r12d
        mov     esi, r12d
        call    nand
        mov     r15d, eax
        mov     edi, r13d
        mov     esi, r13d
        call    nand
        mov     edi, r15d
        mov     esi, eax
        call    nand
        mov     ecx, r12d
        or      ecx, r13d
        cmp     eax, ecx
        sete    al
        movzx   eax, al
        add     [rsp + 32], eax         # OR: nand(nand(a, a), nand(b, b)) == a + b
        mov     edi, r12d
        mov     esi, r14d
        call    nand
        mov     r15d, eax
        mov     edi, r13d
        mov     esi, r14d
        call    nand
        mov     edi, r15d
        mov     esi, eax
        call    nand
        mov     ecx, r12d
        xor     ecx, r13d
        cmp     eax, ecx
        sete    al
        movzx   eax, al
        add     [rsp + 36], eax         # XOR: nand(nand(a, t), nand(b, t)) == a xor b
        inc     ebx
        cmp     ebx, 4
        jne     .Lnand

        xor     ebx, ebx
.Lbuilt:
        mov     edx, [rsp + 24 + rbx*4]
        lea     rax, [rip + builts]
        mov     rsi, [rax + rbx*8]
        lea     rdi, [rip + fmt_built]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lbuilt

        xor     eax, eax
        add     rsp, 56
        pop     r15
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
