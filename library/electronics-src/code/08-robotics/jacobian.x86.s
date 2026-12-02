/* The Jacobian of a two-link arm: tip velocity from joint speeds, checked by moving the
   joints a little; joint torques from a force at the tip; the determinant near a singularity;
   and the same arm built from Denavit-Hartenberg transforms.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff
signbit:    .quad 0x8000000000000000, 0
tiny:       .double 1e-9
pi:         .double 3.14159265358979323846
k_180:      .double 180.0
k_30:       .double 30.0
k_60:       .double 60.0
link1:      .double 1.0                 # link lengths, m
link2:      .double 0.8
minus_l1:   .double -1.0
minus_l2:   .double -0.8
one:        .double 1.0
two:        .double 2.0
w1:         .double 0.5                 # joint speeds, rad/s
w2:         .double -0.2
h_step:     .double 0.0001              # s: move the joints this long either way
f_x:        .double 0.0                 # a load pulling the tip down, N
f_y:        .double -10.0
tenth:      .double 0.1
angles:     .long 60, 10, 1, 0
fmt_j:      .asciz "theta1 30, theta2 60 degrees: J = [[%.4f, %.4f], [%.4f, %.4f]]\n"
fmt_v:      .asciz "joints at 0.5 and -0.2 rad/s: J w = (%.4f, %.4f) m/s; moving the joints: (%.4f, %.4f) m/s\n"
fmt_f:      .asciz "10 N pulling the tip down: J^T F = (%.4f, %.4f) N m at the joints\n"
fmt_sing:   .asciz "theta2 %2d: det J = %.6f, l1 l2 sin(theta2) = %.6f: a singularity, the arm straight out\n"
fmt_det:    .asciz "theta2 %2d: det J = %.6f, l1 l2 sin(theta2) = %.6f; 0.1 m/s along x takes %8.4f and %8.4f rad/s\n"
fmt_dh:     .asciz "A1 A2 times the origin: (%.4f, %.4f, %.4f); forward kinematics: (%.4f, %.4f)\n"

        .bss
        .align 8
jm:         .zero 32                    # J, 2 by 2, row by row
a1:         .zero 128                   # the Denavit-Hartenberg transforms, 4 by 4, row by row
a2:         .zero 128
tip:        .zero 128

        .text
# tidy: x in xmm0.  Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
tidy:
        movsd   xmm1, xmm0
        andpd   xmm1, [rip + absmask]
        movsd   xmm2, [rip + tiny]
        comisd  xmm2, xmm1
        jbe     1f
        xorpd   xmm0, xmm0
1:      ret

# forward: t1 in xmm0, t2 in xmm1.  Returns the tip's x in xmm0 and y in xmm1.
forward:
        sub     rsp, 40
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

# jacobian: t1 in xmm0, t2 in xmm1, J at rdi.
jacobian:
        push    rbx
        sub     rsp, 32                 # t1, t1 + t2, sin t1, cos t1
        mov     rbx, rdi
        movsd   [rsp], xmm0
        addsd   xmm1, xmm0
        movsd   [rsp + 8], xmm1
        call    sin@PLT
        movsd   [rsp + 16], xmm0        # s1
        movsd   xmm0, [rsp]
        call    cos@PLT
        movsd   [rsp + 24], xmm0        # c1
        movsd   xmm0, [rsp + 8]
        call    sin@PLT
        movsd   [rsp], xmm0             # s12
        movsd   xmm0, [rsp + 8]
        call    cos@PLT                 # c12
        movsd   xmm1, [rip + minus_l1]
        mulsd   xmm1, [rsp + 16]
        movsd   xmm2, [rip + link2]
        mulsd   xmm2, [rsp]
        subsd   xmm1, xmm2
        movsd   [rbx], xmm1             # -L1 s1 - L2 s12
        movsd   xmm1, [rip + minus_l2]
        mulsd   xmm1, [rsp]
        movsd   [rbx + 8], xmm1         # -L2 s12
        movsd   xmm1, [rip + link1]
        mulsd   xmm1, [rsp + 24]
        movsd   xmm2, [rip + link2]
        mulsd   xmm2, xmm0
        addsd   xmm1, xmm2
        movsd   [rbx + 16], xmm1        # L1 c1 + L2 c12
        movsd   xmm1, [rip + link2]
        mulsd   xmm1, xmm0
        movsd   [rbx + 24], xmm1        # L2 c12
        add     rsp, 32
        pop     rbx
        ret

# dh_link: out at rdi, theta in xmm0, d in xmm1, a in xmm2, alpha in xmm3.
# One link's Denavit-Hartenberg transform.
dh_link:
        push    rbx
        sub     rsp, 48                 # theta, d, a, alpha, cos theta, sin theta
        mov     rbx, rdi
        movsd   [rsp], xmm0
        movsd   [rsp + 8], xmm1
        movsd   [rsp + 16], xmm2
        movsd   [rsp + 24], xmm3
        call    cos@PLT
        movsd   [rsp + 32], xmm0        # ct
        movsd   xmm0, [rsp]
        call    sin@PLT
        movsd   [rsp + 40], xmm0        # st
        movsd   xmm0, [rsp + 24]
        call    cos@PLT
        movsd   [rsp], xmm0             # ca
        movsd   xmm0, [rsp + 24]
        call    sin@PLT                 # sa
        movsd   xmm1, [rsp + 32]        # [ct  -st ca   st sa   a ct]
        movsd   [rbx], xmm1
        movsd   xmm1, [rsp + 40]
        xorpd   xmm1, [rip + signbit]
        mulsd   xmm1, [rsp]
        movsd   [rbx + 8], xmm1
        movsd   xmm1, [rsp + 40]
        mulsd   xmm1, xmm0
        movsd   [rbx + 16], xmm1
        movsd   xmm1, [rsp + 16]
        mulsd   xmm1, [rsp + 32]
        movsd   [rbx + 24], xmm1
        movsd   xmm1, [rsp + 40]        # [st   ct ca  -ct sa   a st]
        movsd   [rbx + 32], xmm1
        movsd   xmm1, [rsp + 32]
        mulsd   xmm1, [rsp]
        movsd   [rbx + 40], xmm1
        movsd   xmm1, [rsp + 32]
        xorpd   xmm1, [rip + signbit]
        mulsd   xmm1, xmm0
        movsd   [rbx + 48], xmm1
        movsd   xmm1, [rsp + 16]
        mulsd   xmm1, [rsp + 40]
        movsd   [rbx + 56], xmm1
        xorpd   xmm1, xmm1              # [0    sa      ca      d]
        movsd   [rbx + 64], xmm1
        movsd   [rbx + 72], xmm0
        movsd   xmm2, [rsp]
        movsd   [rbx + 80], xmm2
        movsd   xmm2, [rsp + 8]
        movsd   [rbx + 88], xmm2
        movsd   [rbx + 96], xmm1        # [0    0       0       1]
        movsd   [rbx + 104], xmm1
        movsd   [rbx + 112], xmm1
        movsd   xmm1, [rip + one]
        movsd   [rbx + 120], xmm1
        add     rsp, 48
        pop     rbx
        ret

# multiply: out at rdi = a at rsi times b at rdx, all 4 by 4.
multiply:
        xor     ecx, ecx                # i
1:      xor     r8d, r8d                # j
2:      xorpd   xmm0, xmm0
        xor     r9d, r9d                # k
3:      lea     eax, [rcx*4 + r9]
        movsd   xmm1, [rsi + rax*8]
        lea     eax, [r9*4 + r8]
        mulsd   xmm1, [rdx + rax*8]
        addsd   xmm0, xmm1              # total += a[i][k] b[k][j]
        inc     r9d
        cmp     r9d, 4
        jne     3b
        lea     eax, [rcx*4 + r8]
        movsd   [rdi + rax*8], xmm0
        inc     r8d
        cmp     r8d, 4
        jne     2b
        inc     ecx
        cmp     ecx, 4
        jne     1b
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        sub     rsp, 64                 # t1, t2, then working values

        movsd   xmm0, [rip + k_30]
        mulsd   xmm0, [rip + pi]
        divsd   xmm0, [rip + k_180]
        movsd   [rsp], xmm0             # t1
        movsd   xmm1, [rip + k_60]
        mulsd   xmm1, [rip + pi]
        divsd   xmm1, [rip + k_180]
        movsd   [rsp + 8], xmm1         # t2
        lea     rdi, [rip + jm]
        call    jacobian
        lea     rbx, [rip + jm]
        movsd   xmm0, [rbx]
        call    tidy
        movsd   [rsp + 16], xmm0
        movsd   xmm0, [rbx + 8]
        call    tidy
        movsd   [rsp + 24], xmm0
        movsd   xmm0, [rbx + 16]
        call    tidy
        movsd   [rsp + 32], xmm0
        movsd   xmm0, [rbx + 24]
        call    tidy
        movsd   xmm3, xmm0
        movsd   xmm0, [rsp + 16]
        movsd   xmm1, [rsp + 24]
        movsd   xmm2, [rsp + 32]
        lea     rdi, [rip + fmt_j]
        mov     eax, 4
        call    printf@PLT

        movsd   xmm0, [rbx]
        mulsd   xmm0, [rip + w1]
        movsd   xmm1, [rbx + 8]
        mulsd   xmm1, [rip + w2]
        addsd   xmm0, xmm1
        movsd   [rsp + 16], xmm0        # vx = J w
        movsd   xmm0, [rbx + 16]
        mulsd   xmm0, [rip + w1]
        movsd   xmm1, [rbx + 24]
        mulsd   xmm1, [rip + w2]
        addsd   xmm0, xmm1
        movsd   [rsp + 24], xmm0        # vy
        movsd   xmm2, [rip + w1]
        mulsd   xmm2, [rip + h_step]
        movsd   xmm0, [rsp]
        subsd   xmm0, xmm2
        movsd   xmm2, [rip + w2]
        mulsd   xmm2, [rip + h_step]
        movsd   xmm1, [rsp + 8]
        subsd   xmm1, xmm2
        call    forward                 # the joints a moment before
        movsd   [rsp + 32], xmm0
        movsd   [rsp + 40], xmm1
        movsd   xmm2, [rip + w1]
        mulsd   xmm2, [rip + h_step]
        movsd   xmm0, [rsp]
        addsd   xmm0, xmm2
        movsd   xmm2, [rip + w2]
        mulsd   xmm2, [rip + h_step]
        movsd   xmm1, [rsp + 8]
        addsd   xmm1, xmm2
        call    forward                 # and a moment after
        movsd   xmm4, [rip + two]
        mulsd   xmm4, [rip + h_step]
        movsd   xmm2, xmm0
        subsd   xmm2, [rsp + 32]
        divsd   xmm2, xmm4
        movsd   xmm3, xmm1
        subsd   xmm3, [rsp + 40]
        divsd   xmm3, xmm4
        movsd   xmm0, [rsp + 16]
        movsd   xmm1, [rsp + 24]
        lea     rdi, [rip + fmt_v]
        mov     eax, 4
        call    printf@PLT

        movsd   xmm0, [rbx]
        mulsd   xmm0, [rip + f_x]
        movsd   xmm1, [rbx + 16]
        mulsd   xmm1, [rip + f_y]
        addsd   xmm0, xmm1
        call    tidy
        movsd   [rsp + 16], xmm0        # J^T F
        movsd   xmm0, [rbx + 8]
        mulsd   xmm0, [rip + f_x]
        movsd   xmm1, [rbx + 24]
        mulsd   xmm1, [rip + f_y]
        addsd   xmm0, xmm1
        call    tidy
        movsd   xmm1, xmm0
        movsd   xmm0, [rsp + 16]
        lea     rdi, [rip + fmt_f]
        mov     eax, 2
        call    printf@PLT

        xor     r12d, r12d
.Langle:
        lea     rax, [rip + angles]
        mov     ebx, [rax + r12*4]      # theta2, degrees
        cvtsi2sd xmm1, ebx
        mulsd   xmm1, [rip + pi]
        divsd   xmm1, [rip + k_180]
        movsd   [rsp + 48], xmm1
        movsd   xmm0, [rsp]
        lea     rdi, [rip + jm]
        call    jacobian
        lea     rax, [rip + jm]
        movsd   xmm0, [rax]
        mulsd   xmm0, [rax + 24]
        movsd   xmm1, [rax + 8]
        mulsd   xmm1, [rax + 16]
        subsd   xmm0, xmm1
        movsd   [rsp + 16], xmm0        # det J
        movsd   xmm0, [rsp + 48]
        call    sin@PLT
        movsd   xmm1, [rip + link1]
        mulsd   xmm1, [rip + link2]
        mulsd   xmm0, xmm1
        movsd   [rsp + 24], xmm0        # l1 l2 sin(theta2)
        movsd   xmm0, [rsp + 16]
        andpd   xmm0, [rip + absmask]
        movsd   xmm1, [rip + tiny]
        comisd  xmm1, xmm0
        jbe     .Lsolve
        movsd   xmm0, [rsp + 16]
        call    tidy
        movsd   [rsp + 32], xmm0
        movsd   xmm0, [rsp + 24]
        call    tidy
        movsd   xmm1, xmm0
        movsd   xmm0, [rsp + 32]
        mov     esi, ebx
        lea     rdi, [rip + fmt_sing]
        mov     eax, 2
        call    printf@PLT
        jmp     .Lnext
# Joint speeds for the tip to move at 0.1 m/s along x: w = J^-1 v.
.Lsolve:
        lea     rax, [rip + jm]
        movsd   xmm0, [rax + 24]
        mulsd   xmm0, [rip + tenth]
        divsd   xmm0, [rsp + 16]
        call    tidy
        movsd   [rsp + 32], xmm0
        lea     rax, [rip + jm]
        movsd   xmm0, [rax + 16]
        xorpd   xmm0, [rip + signbit]
        mulsd   xmm0, [rip + tenth]
        divsd   xmm0, [rsp + 16]
        call    tidy
        movsd   xmm3, xmm0
        movsd   xmm2, [rsp + 32]
        movsd   xmm0, [rsp + 16]
        movsd   xmm1, [rsp + 24]
        mov     esi, ebx
        lea     rdi, [rip + fmt_det]
        mov     eax, 4
        call    printf@PLT
.Lnext:
        inc     r12d
        cmp     r12d, 4
        jne     .Langle

        lea     rdi, [rip + a1]
        movsd   xmm0, [rsp]
        xorpd   xmm1, xmm1
        movsd   xmm2, [rip + link1]
        xorpd   xmm3, xmm3
        call    dh_link
        lea     rdi, [rip + a2]
        movsd   xmm0, [rsp + 8]
        xorpd   xmm1, xmm1
        movsd   xmm2, [rip + link2]
        xorpd   xmm3, xmm3
        call    dh_link
        lea     rdi, [rip + tip]
        lea     rsi, [rip + a1]
        lea     rdx, [rip + a2]
        call    multiply
        movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        call    forward
        movsd   [rsp + 32], xmm0
        movsd   [rsp + 40], xmm1
        lea     rax, [rip + tip]
        movsd   xmm0, [rax + 88]        # the z of A1 A2 times the origin
        call    tidy
        movsd   xmm2, xmm0
        lea     rax, [rip + tip]
        movsd   xmm0, [rax + 24]
        movsd   xmm1, [rax + 56]
        movsd   xmm3, [rsp + 32]
        movsd   xmm4, [rsp + 40]
        lea     rdi, [rip + fmt_dh]
        mov     eax, 5
        call    printf@PLT

        xor     eax, eax
        add     rsp, 64
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
