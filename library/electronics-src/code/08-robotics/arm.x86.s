/* A two-link arm: forward kinematics, inverse kinematics with both elbow solutions,
   and each solution run forwards again to check it reaches the target.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff
link1:      .double 1.0                 # link lengths, m
link2:      .double 0.8
one:        .double 1.0
two:        .double 2.0
pi:         .double 3.14159265358979323846
k_35:       .double 35.0
k_70:       .double 70.0
k_180:      .double 180.0
down:       .asciz "down"
up:         .asciz "up  "
fmt_fwd:    .asciz "forward: theta1 35, theta2 70 degrees put the tip at (%.4f, %.4f)\n"
fmt_far:    .asciz "(%.4f, %.4f): out of reach, %.4f m away against l1 + l2 = %.1f m\n"
fmt_ik:     .asciz "(%.4f, %.4f) elbow %s: theta1 %9.4f, theta2 %9.4f degrees; forwards again: (%.4f, %.4f)\n"

        .data
        .align 8
targets:    .double 0.0, 0.0            # filled in with where the forward example puts the tip
            .double 1.2, 0.6
            .double 0.3, -0.4
            .double 2.0, 0.5

        .text
# forward: t1 in xmm0, t2 in xmm1.  Returns the tip's x in xmm0 and y in xmm1.
forward:
        sub     rsp, 40                 # t1, t1 + t2, a partial sum, x
        movsd   [rsp], xmm0
        addsd   xmm1, xmm0
        movsd   [rsp + 8], xmm1
        call    cos@PLT
        mulsd   xmm0, [rip + link1]
        movsd   [rsp + 16], xmm0
        movsd   xmm0, [rsp + 8]
        call    cos@PLT
        mulsd   xmm0, [rip + link2]
        addsd   xmm0, [rsp + 16]
        movsd   [rsp + 24], xmm0        # x = L1 cos t1 + L2 cos(t1 + t2)
        movsd   xmm0, [rsp]
        call    sin@PLT
        mulsd   xmm0, [rip + link1]
        movsd   [rsp + 16], xmm0
        movsd   xmm0, [rsp + 8]
        call    sin@PLT
        mulsd   xmm0, [rip + link2]
        addsd   xmm0, [rsp + 16]
        movsd   xmm1, xmm0              # y = L1 sin t1 + L2 sin(t1 + t2)
        movsd   xmm0, [rsp + 24]
        add     rsp, 40
        ret

# solve: x in xmm0, y in xmm1, elbow in edi.  Joint angles that put the tip at (x, y):
# eax 1 with t1 in xmm0 and t2 in xmm1, or eax 0 if out of reach.
# elbow +1 bends the elbow below the line from base to tip, -1 above it.
solve:
        push    rbx
        sub     rsp, 48                 # x, y, c, t2, atan2(y, x), L1 + L2 cos t2
        mov     ebx, edi
        movsd   [rsp], xmm0
        movsd   [rsp + 8], xmm1
        mulsd   xmm0, xmm0
        mulsd   xmm1, xmm1
        addsd   xmm0, xmm1
        movsd   xmm1, [rip + link1]
        mulsd   xmm1, xmm1
        subsd   xmm0, xmm1
        movsd   xmm1, [rip + link2]
        mulsd   xmm1, xmm1
        subsd   xmm0, xmm1
        movsd   xmm1, [rip + two]
        mulsd   xmm1, [rip + link1]
        mulsd   xmm1, [rip + link2]
        divsd   xmm0, xmm1              # c = (x^2 + y^2 - L1^2 - L2^2) / (2 L1 L2)
        movsd   [rsp + 16], xmm0
        movsd   xmm1, xmm0
        andpd   xmm1, [rip + absmask]
        comisd  xmm1, [rip + one]
        jbe     1f
        xor     eax, eax                # |c| > 1: out of reach
        jmp     2f
1:      movsd   xmm1, xmm0
        mulsd   xmm1, xmm0
        movsd   xmm2, [rip + one]
        subsd   xmm2, xmm1
        sqrtsd  xmm2, xmm2
        cvtsi2sd xmm3, ebx
        mulsd   xmm2, xmm3              # elbow sqrt(1 - c^2)
        movsd   xmm1, xmm0
        movsd   xmm0, xmm2
        call    atan2@PLT
        movsd   [rsp + 24], xmm0        # t2
        movsd   xmm0, [rsp + 8]
        movsd   xmm1, [rsp]
        call    atan2@PLT
        movsd   [rsp + 32], xmm0
        movsd   xmm0, [rsp + 24]
        call    cos@PLT
        mulsd   xmm0, [rip + link2]
        addsd   xmm0, [rip + link1]
        movsd   [rsp + 40], xmm0
        movsd   xmm0, [rsp + 24]
        call    sin@PLT
        mulsd   xmm0, [rip + link2]
        movsd   xmm1, [rsp + 40]
        call    atan2@PLT
        movsd   xmm1, xmm0
        movsd   xmm0, [rsp + 32]
        subsd   xmm0, xmm1              # t1 = atan2(y, x) - atan2(L2 sin t2, L1 + L2 cos t2)
        movsd   xmm1, [rsp + 24]
        mov     eax, 1
2:      add     rsp, 48
        pop     rbx
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        sub     rsp, 32                 # x, y, t1, t2

        movsd   xmm0, [rip + k_35]
        mulsd   xmm0, [rip + pi]
        divsd   xmm0, [rip + k_180]
        movsd   xmm1, [rip + k_70]
        mulsd   xmm1, [rip + pi]
        divsd   xmm1, [rip + k_180]
        call    forward
        lea     rax, [rip + targets]
        movsd   [rax], xmm0
        movsd   [rax + 8], xmm1
        lea     rdi, [rip + fmt_fwd]
        mov     eax, 2
        call    printf@PLT

        xor     ebx, ebx                # k
.Ltarget:
        mov     rax, rbx
        shl     rax, 4
        lea     rcx, [rip + targets]
        movsd   xmm0, [rcx + rax]
        movsd   [rsp], xmm0
        movsd   xmm0, [rcx + rax + 8]
        movsd   [rsp + 8], xmm0
        mov     r12d, 1                 # elbow: +1, then -1
.Lelbow:
        movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        mov     edi, r12d
        call    solve
        test    eax, eax
        jz      .Lfar
        movsd   [rsp + 16], xmm0
        movsd   [rsp + 24], xmm1
        call    forward                 # forwards again
        movsd   xmm4, xmm0
        movsd   xmm5, xmm1
        movsd   xmm2, [rsp + 16]
        mulsd   xmm2, [rip + k_180]
        divsd   xmm2, [rip + pi]
        movsd   xmm3, [rsp + 24]
        mulsd   xmm3, [rip + k_180]
        divsd   xmm3, [rip + pi]
        movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        lea     rsi, [rip + down]
        lea     rax, [rip + up]
        cmp     r12d, 0
        cmovl   rsi, rax
        lea     rdi, [rip + fmt_ik]
        mov     eax, 6
        call    printf@PLT
        sub     r12d, 2
        cmp     r12d, -1
        jge     .Lelbow
        jmp     .Lnext
.Lfar:
        movsd   xmm2, [rsp]
        mulsd   xmm2, xmm2
        movsd   xmm3, [rsp + 8]
        mulsd   xmm3, xmm3
        addsd   xmm2, xmm3
        sqrtsd  xmm2, xmm2              # how far away
        movsd   xmm3, [rip + link1]
        addsd   xmm3, [rip + link2]
        movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        lea     rdi, [rip + fmt_far]
        mov     eax, 4
        call    printf@PLT
.Lnext:
        inc     ebx
        cmp     ebx, 4
        jne     .Ltarget

        xor     eax, eax
        add     rsp, 32
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
