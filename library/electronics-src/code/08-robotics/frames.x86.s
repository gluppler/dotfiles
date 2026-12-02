/* Points between frames in two dimensions: rotation, homogeneous transforms, chains of them,
   the inverse as a transpose, and why the order of transforms matters.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff
signbit:    .quad 0x8000000000000000, 0
tiny:       .double 1e-9
pi:         .double 3.14159265358979323846
k_180:      .double 180.0
one:        .double 1.0
two:        .double 2.0
three:      .double 3.0
four:       .double 4.0
six:        .double 6.0
k_90:       .double 90.0
k_m45:      .double -45.0
name_t02:   .asciz "0T2 = 0T1 1T2:"
name_id:    .asciz "T T^-1:"
fmt_name:   .asciz "%s\n"
fmt_mrow:   .asciz "  [%8.4f %8.4f %8.4f]\n"
fmt_body:   .asciz "body frame at (6, 2) turned %2d degrees: body point (3, 1) is world (%.4f, %.4f)\n"
fmt_world:  .asciz "frame 2's point (1, 0) in the world: (%.4f, %.4f)\n"
fmt_back:   .asciz "and back through the inverse: (%.4f, %.4f)\n"
fmt_tm:     .asciz "(1, 0) turned 90 degrees, then moved 2 along x: (%.4f, %.4f)\n"
fmt_mt:     .asciz "(1, 0) moved 2 along x, then turned 90 degrees: (%.4f, %.4f)\n"

# Each transform is 3 by 3 doubles, row by row.
        .bss
        .align 8
body:       .zero 72
t01:        .zero 72                    # frame 1 in the world
t12:        .zero 72                    # frame 2 in frame 1
t02:        .zero 72
t_inv:      .zero 72
product:    .zero 72
turn:       .zero 72
move:       .zero 72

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

# transform: out at rdi, degrees in xmm0, (tx, ty) in xmm1 and xmm2.
# The homogeneous transform of a frame turned by `degrees` and moved by (tx, ty).
transform:
        push    rbx
        sub     rsp, 32                 # the angle, tx, ty, cos
        mov     rbx, rdi
        movsd   [rsp + 8], xmm1
        movsd   [rsp + 16], xmm2
        mulsd   xmm0, [rip + pi]
        divsd   xmm0, [rip + k_180]
        movsd   [rsp], xmm0
        call    cos@PLT
        movsd   [rsp + 24], xmm0
        movsd   xmm0, [rsp]
        call    sin@PLT
        movsd   xmm1, [rsp + 24]
        movsd   [rbx], xmm1             # [c  -s  tx]
        movsd   xmm2, xmm0
        xorpd   xmm2, [rip + signbit]
        movsd   [rbx + 8], xmm2
        movsd   xmm2, [rsp + 8]
        movsd   [rbx + 16], xmm2
        movsd   [rbx + 24], xmm0        # [s   c  ty]
        movsd   [rbx + 32], xmm1
        movsd   xmm2, [rsp + 16]
        movsd   [rbx + 40], xmm2
        xorpd   xmm2, xmm2              # [0   0   1]
        movsd   [rbx + 48], xmm2
        movsd   [rbx + 56], xmm2
        movsd   xmm2, [rip + one]
        movsd   [rbx + 64], xmm2
        add     rsp, 32
        pop     rbx
        ret

# multiply: out at rdi = a at rsi times b at rdx.
multiply:
        xor     ecx, ecx                # i
1:      xor     r8d, r8d                # j
2:      xorpd   xmm0, xmm0
        xor     r9d, r9d                # k
3:      imul    eax, ecx, 3
        add     eax, r9d
        movsd   xmm1, [rsi + rax*8]
        imul    eax, r9d, 3
        add     eax, r8d
        mulsd   xmm1, [rdx + rax*8]
        addsd   xmm0, xmm1              # total += a[i][k] b[k][j]
        inc     r9d
        cmp     r9d, 3
        jne     3b
        imul    eax, ecx, 3
        add     eax, r8d
        movsd   [rdi + rax*8], xmm0
        inc     r8d
        cmp     r8d, 3
        jne     2b
        inc     ecx
        cmp     ecx, 3
        jne     1b
        ret

# apply: T at rdi, (x, y) in xmm0 and xmm1.  [x0, y0, 1] = T [x1, y1, 1], returned in xmm0 and xmm1.
apply:
        movsd   xmm2, [rdi]
        mulsd   xmm2, xmm0
        movsd   xmm3, [rdi + 8]
        mulsd   xmm3, xmm1
        addsd   xmm2, xmm3
        addsd   xmm2, [rdi + 16]
        movsd   xmm3, [rdi + 24]
        mulsd   xmm3, xmm0
        movsd   xmm4, [rdi + 32]
        mulsd   xmm4, xmm1
        addsd   xmm3, xmm4
        addsd   xmm3, [rdi + 40]
        movsd   xmm0, xmm2
        movsd   xmm1, xmm3
        ret

# inverse: out at rdi, T at rsi.  R^-1 = R^T, and the move undone in the turned frame: -R^T t.
inverse:
        movsd   xmm0, [rsi + 16]        # tx
        movsd   xmm1, [rsi + 40]        # ty
        movsd   xmm2, [rsi]
        movsd   [rdi], xmm2
        movsd   xmm2, [rsi + 24]
        movsd   [rdi + 8], xmm2
        movsd   xmm2, [rsi]
        mulsd   xmm2, xmm0
        movsd   xmm3, [rsi + 24]
        mulsd   xmm3, xmm1
        addsd   xmm2, xmm3
        xorpd   xmm2, [rip + signbit]
        movsd   [rdi + 16], xmm2
        movsd   xmm2, [rsi + 8]
        movsd   [rdi + 24], xmm2
        movsd   xmm2, [rsi + 32]
        movsd   [rdi + 32], xmm2
        movsd   xmm2, [rsi + 8]
        mulsd   xmm2, xmm0
        movsd   xmm3, [rsi + 32]
        mulsd   xmm3, xmm1
        addsd   xmm2, xmm3
        xorpd   xmm2, [rip + signbit]
        movsd   [rdi + 40], xmm2
        xorpd   xmm2, xmm2
        movsd   [rdi + 48], xmm2
        movsd   [rdi + 56], xmm2
        movsd   xmm2, [rip + one]
        movsd   [rdi + 64], xmm2
        ret

# show: a name at rdi, T at rsi.  Prints the name, then the matrix.
show:
        push    rbx
        push    r12
        sub     rsp, 24
        mov     r12, rsi                # the row
        lea     rbx, [rsi + 72]         # the end
        mov     rsi, rdi
        lea     rdi, [rip + fmt_name]
        xor     eax, eax
        call    printf@PLT
1:      movsd   xmm0, [r12]
        call    tidy
        movsd   [rsp], xmm0
        movsd   xmm0, [r12 + 8]
        call    tidy
        movsd   [rsp + 8], xmm0
        movsd   xmm0, [r12 + 16]
        call    tidy
        movsd   xmm2, xmm0
        movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        lea     rdi, [rip + fmt_mrow]
        mov     eax, 3
        call    printf@PLT
        add     r12, 24
        cmp     r12, rbx
        jne     1b
        add     rsp, 24
        pop     r12
        pop     rbx
        ret

# print2: a format at rdi, an int in esi, a point in xmm0 and xmm1.  Prints them, the point tidied.
print2:
        push    rbx
        push    r12
        sub     rsp, 24
        mov     rbx, rdi
        mov     r12d, esi
        movsd   [rsp + 8], xmm1
        call    tidy
        movsd   [rsp], xmm0
        movsd   xmm0, [rsp + 8]
        call    tidy
        movsd   xmm1, xmm0
        movsd   xmm0, [rsp]
        mov     esi, r12d
        mov     rdi, rbx
        mov     eax, 2
        call    printf@PLT
        add     rsp, 24
        pop     r12
        pop     rbx
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 40                 # a point, then a second

        xor     ebx, ebx                # degrees
.Ldeg:
        lea     rdi, [rip + body]
        cvtsi2sd xmm0, ebx
        movsd   xmm1, [rip + six]
        movsd   xmm2, [rip + two]
        call    transform
        lea     rdi, [rip + body]
        movsd   xmm0, [rip + three]
        movsd   xmm1, [rip + one]
        call    apply
        mov     esi, ebx
        lea     rdi, [rip + fmt_body]
        call    print2
        add     ebx, 30
        cmp     ebx, 90
        jle     .Ldeg

        lea     rdi, [rip + t01]        # turned 90 degrees, at (4, 0)
        movsd   xmm0, [rip + k_90]
        movsd   xmm1, [rip + four]
        xorpd   xmm2, xmm2
        call    transform
        lea     rdi, [rip + t12]        # turned -45 degrees, 2 along frame 1's x axis
        movsd   xmm0, [rip + k_m45]
        movsd   xmm1, [rip + two]
        xorpd   xmm2, xmm2
        call    transform
        lea     rdi, [rip + t02]
        lea     rsi, [rip + t01]
        lea     rdx, [rip + t12]
        call    multiply
        lea     rdi, [rip + name_t02]
        lea     rsi, [rip + t02]
        call    show
        lea     rdi, [rip + t02]
        movsd   xmm0, [rip + one]
        xorpd   xmm1, xmm1
        call    apply
        movsd   [rsp], xmm0
        movsd   [rsp + 8], xmm1
        lea     rdi, [rip + fmt_world]
        call    print2
        lea     rdi, [rip + t_inv]
        lea     rsi, [rip + t02]
        call    inverse
        lea     rdi, [rip + t_inv]
        movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        call    apply
        lea     rdi, [rip + fmt_back]
        call    print2
        lea     rdi, [rip + product]
        lea     rsi, [rip + t02]
        lea     rdx, [rip + t_inv]
        call    multiply
        lea     rdi, [rip + name_id]
        lea     rsi, [rip + product]
        call    show

        lea     rdi, [rip + turn]
        movsd   xmm0, [rip + k_90]
        xorpd   xmm1, xmm1
        xorpd   xmm2, xmm2
        call    transform
        lea     rdi, [rip + move]
        xorpd   xmm0, xmm0
        movsd   xmm1, [rip + two]
        xorpd   xmm2, xmm2
        call    transform
        lea     rdi, [rip + product]
        lea     rsi, [rip + move]
        lea     rdx, [rip + turn]
        call    multiply
        lea     rdi, [rip + product]
        movsd   xmm0, [rip + one]
        xorpd   xmm1, xmm1
        call    apply
        movsd   [rsp], xmm0
        movsd   [rsp + 8], xmm1
        lea     rdi, [rip + product]
        lea     rsi, [rip + turn]
        lea     rdx, [rip + move]
        call    multiply
        lea     rdi, [rip + product]
        movsd   xmm0, [rip + one]
        xorpd   xmm1, xmm1
        call    apply
        movsd   [rsp + 16], xmm0
        movsd   [rsp + 24], xmm1
        movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        lea     rdi, [rip + fmt_tm]
        call    print2
        movsd   xmm0, [rsp + 16]
        movsd   xmm1, [rsp + 24]
        lea     rdi, [rip + fmt_mt]
        call    print2

        xor     eax, eax
        add     rsp, 40
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
