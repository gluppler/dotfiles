/* Rotations in three dimensions: roll, pitch and yaw as matrices, the angles read back,
   gimbal lock, and quaternions: rotating a vector, chaining rotations, and slerp.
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
quarter:    .double 0.25
k_10:       .double 10.0
k_20:       .double 20.0
k_30:       .double 30.0
k_50:       .double 50.0
k_90:       .double 90.0
q_one:      .double 1.0, 0.0, 0.0, 0.0  # no rotation
pitches:    .long 80, 89, 90
fmt_r:      .asciz "R = Rz(30) Ry(20) Rx(10):\n"
fmt_mrow:   .asciz "  [%8.4f %8.4f %8.4f]\n"
fmt_angles: .asciz "angles read back from R: roll %.4f, pitch %.4f, yaw %.4f\n"
fmt_gap:    .asciz "pitch %d: roll 30, yaw 10 and roll 50, yaw 30 differ by up to %.4f\n"
fmt_lock:   .asciz "at pitch 90 only roll - yaw matters: a degree of freedom is lost, which is gimbal lock\n"
fmt_qz:     .asciz "q for 90 degrees about z: (%.4f, %.4f, %.4f, %.4f); q v q* turns (1, 0, 0) to (%.4f, %.4f, %.4f)\n"
fmt_chain:  .asciz "90 about z, then 90 about x: qx qz gives (%.4f, %.4f, %.4f), Rx Rz gives (%.4f, %.4f, %.4f)\n"
fmt_both:   .asciz "qx qz = (%.4f, %.4f, %.4f, %.4f), length %.6f\n"
fmt_slerp:  .asciz "slerp to qz, t = %.2f: (%.4f, %.4f, %.4f, %.4f), %7.4f degrees about z\n"

# A matrix is 3 by 3 doubles, row by row; a quaternion is (w, x, y, z).
        .bss
        .align 8
r_mat:      .zero 72
m_a:        .zero 72
m_b:        .zero 72
m_x:        .zero 72
m_z:        .zero 72
m_out:      .zero 72
att_x:      .zero 72                    # attitude's working matrices
att_y:      .zero 72
att_z:      .zero 72
att_t:      .zero 72
qz:         .zero 32
qx:         .zero 32
both:       .zero 32
vq:         .zero 32
qs:         .zero 32
rot_v:      .zero 32                    # rotate's working quaternions
rot_c:      .zero 32
rot_t:      .zero 32

        .text
# tidy: x in xmm0.  Rounding can leave a remainder such as -1e-16 where the answer is zero; show it as zero.
# Changes only xmm0 to xmm2.
tidy:
        movsd   xmm1, xmm0
        andpd   xmm1, [rip + absmask]
        movsd   xmm2, [rip + tiny]
        comisd  xmm2, xmm1
        jbe     1f
        xorpd   xmm0, xmm0
1:      ret

# axis_matrix: out at rdi, the axis 0 (x), 1 (y) or 2 (z) in esi, degrees in xmm0.
# The basic rotation about that axis.
axis_matrix:
        push    rbx
        push    r12
        sub     rsp, 24                 # the angle, cos
        mov     rbx, rdi
        mov     r12d, esi
        mulsd   xmm0, [rip + pi]
        divsd   xmm0, [rip + k_180]
        movsd   [rsp], xmm0
        call    cos@PLT
        movsd   [rsp + 8], xmm0
        movsd   xmm0, [rsp]
        call    sin@PLT                 # s
        movsd   xmm1, [rsp + 8]         # c
        movsd   xmm2, xmm0
        xorpd   xmm2, [rip + signbit]   # -s
        xorpd   xmm3, xmm3
        movsd   xmm4, [rip + one]
        cmp     r12d, 1
        je      .Laxis_y
        jg      .Laxis_z
        movsd   [rbx], xmm4             # [1  0  0]
        movsd   [rbx + 8], xmm3
        movsd   [rbx + 16], xmm3
        movsd   [rbx + 24], xmm3        # [0  c -s]
        movsd   [rbx + 32], xmm1
        movsd   [rbx + 40], xmm2
        movsd   [rbx + 48], xmm3        # [0  s  c]
        movsd   [rbx + 56], xmm0
        movsd   [rbx + 64], xmm1
        jmp     .Laxis_done
.Laxis_y:
        movsd   [rbx], xmm1             # [ c  0  s]
        movsd   [rbx + 8], xmm3
        movsd   [rbx + 16], xmm0
        movsd   [rbx + 24], xmm3        # [ 0  1  0]
        movsd   [rbx + 32], xmm4
        movsd   [rbx + 40], xmm3
        movsd   [rbx + 48], xmm2        # [-s  0  c]
        movsd   [rbx + 56], xmm3
        movsd   [rbx + 64], xmm1
        jmp     .Laxis_done
.Laxis_z:
        movsd   [rbx], xmm1             # [c -s  0]
        movsd   [rbx + 8], xmm2
        movsd   [rbx + 16], xmm3
        movsd   [rbx + 24], xmm0        # [s  c  0]
        movsd   [rbx + 32], xmm1
        movsd   [rbx + 40], xmm3
        movsd   [rbx + 48], xmm3        # [0  0  1]
        movsd   [rbx + 56], xmm3
        movsd   [rbx + 64], xmm4
.Laxis_done:
        add     rsp, 24
        pop     r12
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

# attitude: out at rdi; roll, pitch and yaw in xmm0 to xmm2, degrees.  R = Rz(yaw) Ry(pitch) Rx(roll).
attitude:
        push    rbx
        sub     rsp, 16                 # pitch, yaw
        mov     rbx, rdi
        movsd   [rsp], xmm1
        movsd   [rsp + 8], xmm2
        lea     rdi, [rip + att_x]
        xor     esi, esi
        call    axis_matrix
        lea     rdi, [rip + att_y]
        mov     esi, 1
        movsd   xmm0, [rsp]
        call    axis_matrix
        lea     rdi, [rip + att_z]
        mov     esi, 2
        movsd   xmm0, [rsp + 8]
        call    axis_matrix
        lea     rdi, [rip + att_t]
        lea     rsi, [rip + att_y]
        lea     rdx, [rip + att_x]
        call    multiply
        mov     rdi, rbx
        lea     rsi, [rip + att_z]
        lea     rdx, [rip + att_t]
        call    multiply
        add     rsp, 16
        pop     rbx
        ret

# difference: matrices at rdi and rsi.  The largest difference between their entries, in xmm0.
difference:
        xorpd   xmm0, xmm0
        xor     ecx, ecx
1:      movsd   xmm1, [rdi + rcx*8]
        subsd   xmm1, [rsi + rcx*8]
        andpd   xmm1, [rip + absmask]
        maxsd   xmm0, xmm1
        inc     ecx
        cmp     ecx, 9
        jne     1b
        ret

# quaternion: out at rdi, a unit axis in xmm0 to xmm2, degrees in xmm3.  q = (cos(theta/2), u sin(theta/2)).
quaternion:
        push    rbx
        sub     rsp, 32                 # the axis, half the angle
        mov     rbx, rdi
        movsd   [rsp], xmm0
        movsd   [rsp + 8], xmm1
        movsd   [rsp + 16], xmm2
        mulsd   xmm3, [rip + pi]
        divsd   xmm3, [rip + k_180]
        divsd   xmm3, [rip + two]
        movsd   [rsp + 24], xmm3
        movsd   xmm0, xmm3
        call    cos@PLT
        movsd   [rbx], xmm0
        movsd   xmm0, [rsp + 24]
        call    sin@PLT
        movsd   xmm1, [rsp]
        mulsd   xmm1, xmm0
        movsd   [rbx + 8], xmm1
        movsd   xmm1, [rsp + 8]
        mulsd   xmm1, xmm0
        movsd   [rbx + 16], xmm1
        movsd   xmm1, [rsp + 16]
        mulsd   xmm1, xmm0
        movsd   [rbx + 24], xmm1
        add     rsp, 32
        pop     rbx
        ret

# qmul: out at rdi = a at rsi times b at rdx.  (w1 w2 - v1 . v2, w1 v2 + w2 v1 + v1 x v2).
# The out may be a or b: every part is worked out before any is stored.
qmul:
        movsd   xmm0, [rsi]             # w1 w2 - x1 x2 - y1 y2 - z1 z2
        mulsd   xmm0, [rdx]
        movsd   xmm4, [rsi + 8]
        mulsd   xmm4, [rdx + 8]
        subsd   xmm0, xmm4
        movsd   xmm4, [rsi + 16]
        mulsd   xmm4, [rdx + 16]
        subsd   xmm0, xmm4
        movsd   xmm4, [rsi + 24]
        mulsd   xmm4, [rdx + 24]
        subsd   xmm0, xmm4
        movsd   xmm1, [rsi]             # w1 x2 + x1 w2 + y1 z2 - z1 y2
        mulsd   xmm1, [rdx + 8]
        movsd   xmm4, [rsi + 8]
        mulsd   xmm4, [rdx]
        addsd   xmm1, xmm4
        movsd   xmm4, [rsi + 16]
        mulsd   xmm4, [rdx + 24]
        addsd   xmm1, xmm4
        movsd   xmm4, [rsi + 24]
        mulsd   xmm4, [rdx + 16]
        subsd   xmm1, xmm4
        movsd   xmm2, [rsi]             # w1 y2 - x1 z2 + y1 w2 + z1 x2
        mulsd   xmm2, [rdx + 16]
        movsd   xmm4, [rsi + 8]
        mulsd   xmm4, [rdx + 24]
        subsd   xmm2, xmm4
        movsd   xmm4, [rsi + 16]
        mulsd   xmm4, [rdx]
        addsd   xmm2, xmm4
        movsd   xmm4, [rsi + 24]
        mulsd   xmm4, [rdx + 8]
        addsd   xmm2, xmm4
        movsd   xmm3, [rsi]             # w1 z2 + x1 y2 - y1 x2 + z1 w2
        mulsd   xmm3, [rdx + 24]
        movsd   xmm4, [rsi + 8]
        mulsd   xmm4, [rdx + 16]
        addsd   xmm3, xmm4
        movsd   xmm4, [rsi + 16]
        mulsd   xmm4, [rdx + 8]
        subsd   xmm3, xmm4
        movsd   xmm4, [rsi + 24]
        mulsd   xmm4, [rdx]
        addsd   xmm3, xmm4
        movsd   [rdi], xmm0
        movsd   [rdi + 8], xmm1
        movsd   [rdi + 16], xmm2
        movsd   [rdi + 24], xmm3
        ret

# rotate: out at rdi, q at rsi, a vector in xmm0 to xmm2.  v' = q v q*, with v written as (0, v).
rotate:
        push    rbx
        push    r12
        sub     rsp, 8
        mov     rbx, rdi
        mov     r12, rsi
        lea     rax, [rip + rot_v]
        xorpd   xmm3, xmm3
        movsd   [rax], xmm3
        movsd   [rax + 8], xmm0
        movsd   [rax + 16], xmm1
        movsd   [rax + 24], xmm2
        lea     rax, [rip + rot_c]      # the conjugate, (w, -x, -y, -z)
        movsd   xmm0, [rsi]
        movsd   [rax], xmm0
        movsd   xmm0, [rsi + 8]
        xorpd   xmm0, [rip + signbit]
        movsd   [rax + 8], xmm0
        movsd   xmm0, [rsi + 16]
        xorpd   xmm0, [rip + signbit]
        movsd   [rax + 16], xmm0
        movsd   xmm0, [rsi + 24]
        xorpd   xmm0, [rip + signbit]
        movsd   [rax + 24], xmm0
        lea     rdi, [rip + rot_t]
        mov     rsi, r12
        lea     rdx, [rip + rot_v]
        call    qmul
        mov     rdi, rbx
        lea     rsi, [rip + rot_t]
        lea     rdx, [rip + rot_c]
        call    qmul
        add     rsp, 8
        pop     r12
        pop     rbx
        ret

# slerp: out at rdi, a at rsi, b at rdx, t in xmm0.
# Along the sphere of unit quaternions, from a at t = 0 to b at t = 1.
slerp:
        push    rbx
        push    r12
        push    r13
        sub     rsp, 32                 # t, the angle, its sine, wa
        mov     rbx, rdi
        mov     r12, rsi
        mov     r13, rdx
        movsd   [rsp], xmm0
        movsd   xmm0, [rsi]
        mulsd   xmm0, [rdx]
        movsd   xmm1, [rsi + 8]
        mulsd   xmm1, [rdx + 8]
        addsd   xmm0, xmm1
        movsd   xmm1, [rsi + 16]
        mulsd   xmm1, [rdx + 16]
        addsd   xmm0, xmm1
        movsd   xmm1, [rsi + 24]
        mulsd   xmm1, [rdx + 24]
        addsd   xmm0, xmm1
        call    acos@PLT
        movsd   [rsp + 8], xmm0         # the angle between them
        call    sin@PLT
        movsd   [rsp + 16], xmm0
        movsd   xmm0, [rip + one]
        subsd   xmm0, [rsp]
        mulsd   xmm0, [rsp + 8]
        call    sin@PLT
        divsd   xmm0, [rsp + 16]
        movsd   [rsp + 24], xmm0        # wa = sin((1 - t) angle) / sin(angle)
        movsd   xmm0, [rsp]
        mulsd   xmm0, [rsp + 8]
        call    sin@PLT
        divsd   xmm0, [rsp + 16]        # wb = sin(t angle) / sin(angle)
        movsd   xmm1, [rsp + 24]
        xor     ecx, ecx
1:      movsd   xmm2, xmm1
        mulsd   xmm2, [r12 + rcx*8]
        movsd   xmm3, xmm0
        mulsd   xmm3, [r13 + rcx*8]
        addsd   xmm2, xmm3
        movsd   [rbx + rcx*8], xmm2
        inc     ecx
        cmp     ecx, 4
        jne     1b
        add     rsp, 32
        pop     r13
        pop     r12
        pop     rbx
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        sub     rsp, 48                 # values waiting to be printed

        lea     rdi, [rip + r_mat]
        movsd   xmm0, [rip + k_10]
        movsd   xmm1, [rip + k_20]
        movsd   xmm2, [rip + k_30]
        call    attitude
        lea     rdi, [rip + fmt_r]
        xor     eax, eax
        call    printf@PLT
        lea     rbx, [rip + r_mat]
        lea     r12, [rbx + 72]
.Lrow:
        movsd   xmm0, [rbx]
        call    tidy
        movsd   [rsp], xmm0
        movsd   xmm0, [rbx + 8]
        call    tidy
        movsd   [rsp + 8], xmm0
        movsd   xmm0, [rbx + 16]
        call    tidy
        movsd   xmm2, xmm0
        movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        lea     rdi, [rip + fmt_mrow]
        mov     eax, 3
        call    printf@PLT
        add     rbx, 24
        cmp     rbx, r12
        jne     .Lrow

        lea     rbx, [rip + r_mat]
        movsd   xmm0, [rbx + 56]        # roll = atan2(r21, r22)
        movsd   xmm1, [rbx + 64]
        call    atan2@PLT
        mulsd   xmm0, [rip + k_180]
        divsd   xmm0, [rip + pi]
        movsd   [rsp], xmm0
        movsd   xmm1, [rbx]             # pitch = atan2(-r20, sqrt(r00^2 + r10^2))
        mulsd   xmm1, [rbx]
        movsd   xmm2, [rbx + 24]
        mulsd   xmm2, [rbx + 24]
        addsd   xmm1, xmm2
        sqrtsd  xmm1, xmm1
        movsd   xmm0, [rbx + 48]
        xorpd   xmm0, [rip + signbit]
        call    atan2@PLT
        mulsd   xmm0, [rip + k_180]
        divsd   xmm0, [rip + pi]
        movsd   [rsp + 8], xmm0
        movsd   xmm0, [rbx + 24]        # yaw = atan2(r10, r00)
        movsd   xmm1, [rbx]
        call    atan2@PLT
        mulsd   xmm0, [rip + k_180]
        divsd   xmm0, [rip + pi]
        movsd   xmm2, xmm0
        movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        lea     rdi, [rip + fmt_angles]
        mov     eax, 3
        call    printf@PLT

        xor     r12d, r12d
.Lpitch:
        lea     rax, [rip + pitches]
        mov     ebx, [rax + r12*4]
        lea     rdi, [rip + m_a]
        movsd   xmm0, [rip + k_30]
        cvtsi2sd xmm1, ebx
        movsd   xmm2, [rip + k_10]
        call    attitude
        lea     rdi, [rip + m_b]
        movsd   xmm0, [rip + k_50]
        cvtsi2sd xmm1, ebx
        movsd   xmm2, [rip + k_30]
        call    attitude
        lea     rdi, [rip + m_a]
        lea     rsi, [rip + m_b]
        call    difference
        mov     esi, ebx
        lea     rdi, [rip + fmt_gap]
        mov     eax, 1
        call    printf@PLT
        inc     r12d
        cmp     r12d, 3
        jne     .Lpitch
        lea     rdi, [rip + fmt_lock]
        xor     eax, eax
        call    printf@PLT

        lea     rdi, [rip + qz]
        xorpd   xmm0, xmm0
        xorpd   xmm1, xmm1
        movsd   xmm2, [rip + one]
        movsd   xmm3, [rip + k_90]
        call    quaternion
        lea     rdi, [rip + vq]
        lea     rsi, [rip + qz]
        movsd   xmm0, [rip + one]
        xorpd   xmm1, xmm1
        xorpd   xmm2, xmm2
        call    rotate
        lea     rbx, [rip + vq]
        movsd   xmm0, [rbx + 8]
        call    tidy
        movsd   [rsp], xmm0
        movsd   xmm0, [rbx + 16]
        call    tidy
        movsd   [rsp + 8], xmm0
        movsd   xmm0, [rbx + 24]
        call    tidy
        movsd   xmm6, xmm0
        movsd   xmm4, [rsp]
        movsd   xmm5, [rsp + 8]
        lea     rax, [rip + qz]
        movsd   xmm0, [rax]
        movsd   xmm1, [rax + 8]
        movsd   xmm2, [rax + 16]
        movsd   xmm3, [rax + 24]
        lea     rdi, [rip + fmt_qz]
        mov     eax, 7
        call    printf@PLT

        lea     rdi, [rip + qx]
        movsd   xmm0, [rip + one]
        xorpd   xmm1, xmm1
        xorpd   xmm2, xmm2
        movsd   xmm3, [rip + k_90]
        call    quaternion
        lea     rdi, [rip + both]       # first about z, then about x: the later rotation goes on the left
        lea     rsi, [rip + qx]
        lea     rdx, [rip + qz]
        call    qmul
        lea     rdi, [rip + vq]
        lea     rsi, [rip + both]
        movsd   xmm0, [rip + one]
        xorpd   xmm1, xmm1
        xorpd   xmm2, xmm2
        call    rotate
        lea     rdi, [rip + m_x]
        xor     esi, esi
        movsd   xmm0, [rip + k_90]
        call    axis_matrix
        lea     rdi, [rip + m_z]
        mov     esi, 2
        movsd   xmm0, [rip + k_90]
        call    axis_matrix
        lea     rdi, [rip + m_out]
        lea     rsi, [rip + m_x]
        lea     rdx, [rip + m_z]
        call    multiply
        lea     rbx, [rip + vq]
        lea     r12, [rip + m_out]
        movsd   xmm0, [rbx + 8]
        call    tidy
        movsd   [rsp], xmm0
        movsd   xmm0, [rbx + 16]
        call    tidy
        movsd   [rsp + 8], xmm0
        movsd   xmm0, [rbx + 24]
        call    tidy
        movsd   [rsp + 16], xmm0
        movsd   xmm0, [r12]             # the first column of Rx Rz: where (1, 0, 0) goes
        call    tidy
        movsd   [rsp + 24], xmm0
        movsd   xmm0, [r12 + 24]
        call    tidy
        movsd   [rsp + 32], xmm0
        movsd   xmm0, [r12 + 48]
        call    tidy
        movsd   xmm5, xmm0
        movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        movsd   xmm2, [rsp + 16]
        movsd   xmm3, [rsp + 24]
        movsd   xmm4, [rsp + 32]
        lea     rdi, [rip + fmt_chain]
        mov     eax, 6
        call    printf@PLT

        lea     rbx, [rip + both]
        movsd   xmm4, [rbx]
        mulsd   xmm4, [rbx]
        movsd   xmm5, [rbx + 8]
        mulsd   xmm5, [rbx + 8]
        addsd   xmm4, xmm5
        movsd   xmm5, [rbx + 16]
        mulsd   xmm5, [rbx + 16]
        addsd   xmm4, xmm5
        movsd   xmm5, [rbx + 24]
        mulsd   xmm5, [rbx + 24]
        addsd   xmm4, xmm5
        sqrtsd  xmm4, xmm4              # its length
        movsd   xmm0, [rbx]
        movsd   xmm1, [rbx + 8]
        movsd   xmm2, [rbx + 16]
        movsd   xmm3, [rbx + 24]
        lea     rdi, [rip + fmt_both]
        mov     eax, 5
        call    printf@PLT

        xor     ebx, ebx
.Lslerp:
        cvtsi2sd xmm0, ebx
        mulsd   xmm0, [rip + quarter]
        movsd   [rsp + 40], xmm0        # t
        lea     rdi, [rip + qs]
        lea     rsi, [rip + q_one]
        lea     rdx, [rip + qz]
        call    slerp
        lea     r12, [rip + qs]
        movsd   xmm0, [r12 + 8]
        call    tidy
        movsd   [rsp], xmm0
        movsd   xmm0, [r12 + 16]
        call    tidy
        movsd   [rsp + 8], xmm0
        movsd   xmm0, [r12]
        call    acos@PLT
        mulsd   xmm0, [rip + two]
        mulsd   xmm0, [rip + k_180]
        divsd   xmm0, [rip + pi]        # the angle it turns, 2 acos(w)
        movsd   xmm5, xmm0
        movsd   xmm0, [rsp + 40]
        movsd   xmm1, [r12]
        movsd   xmm2, [rsp]
        movsd   xmm3, [rsp + 8]
        movsd   xmm4, [r12 + 24]
        lea     rdi, [rip + fmt_slerp]
        mov     eax, 6
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jle     .Lslerp

        xor     eax, eax
        add     rsp, 48
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
