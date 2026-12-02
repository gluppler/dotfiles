/* Node analysis: stamp every part into G v = i, then solve by Gaussian elimination.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

# A part is 16 bytes: node a (int), node b (int), then its value (double): ohms for a resistor,
# amps for a current source, which takes current out of node a and pushes it into node b.
# The matrix holds MAX = 4 rows of MAX + 1 = 5 doubles: 40 bytes a row.

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff   # clears the sign bit: fabs
# The page's circuit: 1 mA into node 1; R1 1k from node 1 to ground, R2 1k between the nodes,
# R3 2k from node 2 to ground.
resistors:  .long 1, 0
            .double 1e3
            .long 1, 2
            .double 1e3
            .long 2, 0
            .double 2e3
source:     .long 0, 1
            .double 1e-3
# A bridge: 10 mA into node 1, five resistors among three nodes.
bridge:     .long 1, 2
            .double 1e3
            .long 1, 3
            .double 2e3
            .long 2, 3
            .double 3e3
            .long 2, 0
            .double 2e3
            .long 3, 0
            .double 1e3
feed:       .long 0, 1
            .double 10e-3
one:        .double 1.0
thousand:   .double 1e3
fmt_v2:     .asciz "v1 = %.4f V, v2 = %.4f V\n"
fmt_v3:     .asciz "bridge: v1 = %.4f V, v2 = %.4f V, v3 = %.4f V\n"
fmt_r:      .asciz "  R%d carries %.4f mA from node %d to node %d\n"

        .text
# solve: n in edi, the n by n+1 matrix at rsi, the answer to rdx.
# Gaussian elimination with partial pivoting, then back substitution.
solve:
        movapd  xmm7, [rip + absmask]
        xor     ecx, ecx                # c, the column being cleared
.Lcol:
        cmp     ecx, edi
        jge     .Lback
        mov     r8d, ecx                # top: the row with the largest |m[r][c]|
        lea     r9d, [rcx + 1]          # r
.Lpivot:
        cmp     r9d, edi
        jge     .Lswap
        imul    eax, r9d, 40
        add     rax, rsi
        movsd   xmm0, [rax + rcx*8]
        andpd   xmm0, xmm7              # |m[r][c]|
        imul    eax, r8d, 40
        add     rax, rsi
        movsd   xmm1, [rax + rcx*8]
        andpd   xmm1, xmm7              # |m[top][c]|
        comisd  xmm0, xmm1
        jbe     1f
        mov     r8d, r9d
1:      inc     r9d
        jmp     .Lpivot
.Lswap:
        imul    eax, ecx, 40
        add     rax, rsi                # row c
        imul    r10d, r8d, 40
        add     r10, rsi                # row top
        xor     r9d, r9d                # j
2:      movsd   xmm0, [rax + r9*8]
        movsd   xmm1, [r10 + r9*8]
        movsd   [rax + r9*8], xmm1
        movsd   [r10 + r9*8], xmm0
        inc     r9d
        cmp     r9d, edi
        jle     2b                      # j <= n
        lea     r9d, [rcx + 1]          # r
.Lrow:
        cmp     r9d, edi
        jge     .Lnext
        imul    r10d, r9d, 40
        add     r10, rsi                # row r
        movsd   xmm2, [r10 + rcx*8]
        divsd   xmm2, [rax + rcx*8]     # k = m[r][c] / m[c][c]
        mov     r11d, ecx               # j
3:      movsd   xmm0, [rax + r11*8]
        mulsd   xmm0, xmm2
        movsd   xmm1, [r10 + r11*8]
        subsd   xmm1, xmm0              # m[r][j] -= k m[c][j]
        movsd   [r10 + r11*8], xmm1
        inc     r11d
        cmp     r11d, edi
        jle     3b
        inc     r9d
        jmp     .Lrow
.Lnext:
        inc     ecx
        jmp     .Lcol
.Lback:
        lea     ecx, [rdi - 1]          # r, from the last row up
4:      test    ecx, ecx
        js      .Ldone
        imul    eax, ecx, 40
        add     rax, rsi
        movsd   xmm0, [rax + rdi*8]     # s = m[r][n]
        lea     r9d, [rcx + 1]          # j
5:      cmp     r9d, edi
        jge     6f
        movsd   xmm1, [rax + r9*8]
        mulsd   xmm1, [rdx + r9*8]
        subsd   xmm0, xmm1              # s -= m[r][j] x[j]
        inc     r9d
        jmp     5b
6:      divsd   xmm0, [rax + rcx*8]
        movsd   [rdx + rcx*8], xmm0     # x[r] = s / m[r][r]
        dec     ecx
        jmp     4b
.Ldone:
        ret

# nodal: nodes in edi, resistors at rsi (count in edx), sources at rcx (count in r8d),
# node voltages to v[0..nodes] at r9, v[0] being ground.
nodal:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 168                # the matrix, then 8 bytes to keep the stack aligned
        mov     rbx, r9
        xor     eax, eax
        mov     r10d, 20
1:      mov     [rsp + r10*8 - 8], rax  # zero the matrix
        dec     r10d
        jnz     1b
        movsd   xmm3, [rip + one]
# Stamp: the conductance adds to both diagonal entries and subtracts from the two joining them.
# m[a-1][b-1] sits at rsp + 40 a + 8 b - 48.
2:      test    edx, edx
        jz      .Lsources
        mov     eax, [rsi]              # a
        mov     r10d, [rsi + 4]         # b
        movapd  xmm0, xmm3
        divsd   xmm0, [rsi + 8]         # cond = 1 / R
        test    eax, eax
        jz      3f
        imul    r11d, eax, 48
        movsd   xmm1, [rsp + r11 - 48]
        addsd   xmm1, xmm0
        movsd   [rsp + r11 - 48], xmm1  # m[a-1][a-1] += cond
3:      test    r10d, r10d
        jz      4f
        imul    r11d, r10d, 48
        movsd   xmm1, [rsp + r11 - 48]
        addsd   xmm1, xmm0
        movsd   [rsp + r11 - 48], xmm1  # m[b-1][b-1] += cond
        test    eax, eax
        jz      4f
        imul    r11d, eax, 40
        lea     r11, [r11 + r10*8]
        movsd   xmm1, [rsp + r11 - 48]
        subsd   xmm1, xmm0
        movsd   [rsp + r11 - 48], xmm1  # m[a-1][b-1] -= cond
        imul    r11d, r10d, 40
        lea     r11, [r11 + rax*8]
        movsd   xmm1, [rsp + r11 - 48]
        subsd   xmm1, xmm0
        movsd   [rsp + r11 - 48], xmm1  # m[b-1][a-1] -= cond
4:      add     rsi, 16
        dec     edx
        jmp     2b
# The sources fill the last column: m[a-1][n] sits at rsp + 40 a + 8 n - 40.
.Lsources:
        test    r8d, r8d
        jz      .Lsolve
        mov     eax, [rcx]
        mov     r10d, [rcx + 4]
        movsd   xmm0, [rcx + 8]         # amps
        test    eax, eax
        jz      5f
        imul    r11d, eax, 40
        lea     r11, [r11 + rdi*8]
        movsd   xmm1, [rsp + r11 - 40]
        subsd   xmm1, xmm0
        movsd   [rsp + r11 - 40], xmm1  # out of node a
5:      test    r10d, r10d
        jz      6f
        imul    r11d, r10d, 40
        lea     r11, [r11 + rdi*8]
        movsd   xmm1, [rsp + r11 - 40]
        addsd   xmm1, xmm0
        movsd   [rsp + r11 - 40], xmm1  # into node b
6:      add     rcx, 16
        dec     r8d
        jmp     .Lsources
.Lsolve:
        xorpd   xmm0, xmm0
        movsd   [rbx], xmm0             # v[0], ground
        mov     rsi, rsp
        lea     rdx, [rbx + 8]
        call    solve                   # edi still holds nodes
        add     rsp, 168
        pop     rbx
        pop     rbp
        ret

# currents: resistors at rdi (count in esi), node voltages at rdx.
currents:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        push    r14
        mov     rbx, rdi                # the part
        mov     r12d, esi               # how many
        mov     r13, rdx                # v
        xor     r14d, r14d              # k
1:      cmp     r14d, r12d
        jge     2f
        mov     edx, [rbx]              # a
        mov     ecx, [rbx + 4]          # b
        movsd   xmm0, [r13 + rdx*8]
        subsd   xmm0, [r13 + rcx*8]
        divsd   xmm0, [rbx + 8]
        mulsd   xmm0, [rip + thousand]  # (v[a] - v[b]) / R in mA
        lea     esi, [r14 + 1]
        lea     rdi, [rip + fmt_r]
        mov     eax, 1
        call    printf@PLT
        add     rbx, 16
        inc     r14d
        jmp     1b
2:      pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        sub     rsp, 48                 # v[0..MAX], five doubles

        mov     edi, 2
        lea     rsi, [rip + resistors]
        mov     edx, 3
        lea     rcx, [rip + source]
        mov     r8d, 1
        mov     r9, rsp
        call    nodal
        movsd   xmm0, [rsp + 8]
        movsd   xmm1, [rsp + 16]
        lea     rdi, [rip + fmt_v2]
        mov     eax, 2
        call    printf@PLT
        lea     rdi, [rip + resistors]
        mov     esi, 3
        mov     rdx, rsp
        call    currents

        mov     edi, 3
        lea     rsi, [rip + bridge]
        mov     edx, 5
        lea     rcx, [rip + feed]
        mov     r8d, 1
        mov     r9, rsp
        call    nodal
        movsd   xmm0, [rsp + 8]
        movsd   xmm1, [rsp + 16]
        movsd   xmm2, [rsp + 24]
        lea     rdi, [rip + fmt_v3]
        mov     eax, 3
        call    printf@PLT
        lea     rdi, [rip + bridge]
        mov     esi, 5
        mov     rdx, rsp
        call    currents

        xor     eax, eax
        mov     rsp, rbp
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
