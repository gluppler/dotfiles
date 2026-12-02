/* Differential drive: wheel speeds to speed, turn rate and turning radius; then odometry
   from encoder counts against the exact path, and the drift from a track width 2% wrong.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
track:      .double 0.15                # m between the wheels
wheel:      .double 0.065               # m, the wheel's diameter
k_360:      .double 360.0               # counts a turn
pi:         .double 3.14159265358979323846
k_180:      .double 180.0
one:        .double 1.0
two:        .double 2.0
four:       .double 4.0
k_20:       .double 20.0
k_400:      .double 400.0
k_500:      .double 500.0
thousand:   .double 1000.0
wide:       .double 1.02
speeds:     .double 0.2, 0.2, 0.1, 0.2, 0.15, 0.25, -0.1, 0.1   # (v_l, v_r), m/s
segments:   .long 10, 10, 50, 8, 12, 100    # counts a period on each wheel, and how many periods
fmt_speed:  .asciz "v_l %5.2f, v_r %5.2f m/s: v = %.3f m/s, omega = %.3f rad/s"
fmt_straight: .asciz ", straight on\n"
fmt_radius: .asciz ", R = %.3f m\n"
fmt_odo:    .asciz "odometry:  x %.4f m, y %.4f m, heading %.3f degrees\n"
fmt_arc:    .asciz "exact arc: x %.4f m, y %.4f m, heading %.3f degrees\n"
fmt_off:    .asciz "odometry is off by %.4f mm\n"
fmt_wide:   .asciz "with the track width taken 2%% too wide: heading %.3f degrees, off by %.1f mm\n"

        .bss
        .align 8
per_count:  .zero 8                     # m per encoder count: a 65 mm wheel, 360 counts a turn

        .text
# odometry: the track width in xmm0.  Ten counts a period on each wheel for 50 periods, then
# 8 left and 12 right for 100.  Returns x, y and the heading in xmm0, xmm1 and xmm2.
odometry:
        push    rbx
        push    r12
        push    r13
        sub     rsp, 64                 # track, x, y, theta, ds, dtheta, the average heading
        movsd   [rsp], xmm0
        xorpd   xmm0, xmm0
        movsd   [rsp + 8], xmm0
        movsd   [rsp + 16], xmm0
        movsd   [rsp + 24], xmm0
        xor     ebx, ebx                # segment
.Lsegment:
        lea     rax, [rip + segments]
        imul    ecx, ebx, 12
        mov     r12d, [rax + rcx + 8]   # periods
        xor     r13d, r13d
.Lperiod:
        lea     rax, [rip + segments]
        imul    ecx, ebx, 12
        cvtsi2sd xmm0, dword ptr [rax + rcx]
        mulsd   xmm0, [rip + per_count] # dl
        cvtsi2sd xmm1, dword ptr [rax + rcx + 4]
        mulsd   xmm1, [rip + per_count] # dr
        movsd   xmm2, xmm1
        addsd   xmm2, xmm0
        divsd   xmm2, [rip + two]
        movsd   [rsp + 32], xmm2        # ds = (dr + dl) / 2
        subsd   xmm1, xmm0
        divsd   xmm1, [rsp]
        movsd   [rsp + 40], xmm1        # dtheta = (dr - dl) / track
        divsd   xmm1, [rip + two]
        addsd   xmm1, [rsp + 24]
        movsd   [rsp + 48], xmm1        # along the average heading
        movsd   xmm0, xmm1
        call    cos@PLT
        mulsd   xmm0, [rsp + 32]
        addsd   xmm0, [rsp + 8]
        movsd   [rsp + 8], xmm0
        movsd   xmm0, [rsp + 48]
        call    sin@PLT
        mulsd   xmm0, [rsp + 32]
        addsd   xmm0, [rsp + 16]
        movsd   [rsp + 16], xmm0
        movsd   xmm0, [rsp + 24]
        addsd   xmm0, [rsp + 40]
        movsd   [rsp + 24], xmm0
        inc     r13d
        cmp     r13d, r12d
        jne     .Lperiod
        inc     ebx
        cmp     ebx, 2
        jne     .Lsegment
        movsd   xmm0, [rsp + 8]
        movsd   xmm1, [rsp + 16]
        movsd   xmm2, [rsp + 24]
        add     rsp, 64
        pop     r13
        pop     r12
        pop     rbx
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 72                 # x, y, theta, the exact x and y, the angle turned, start, radius

        movsd   xmm0, [rip + pi]
        mulsd   xmm0, [rip + wheel]
        divsd   xmm0, [rip + k_360]
        movsd   [rip + per_count], xmm0

        xor     ebx, ebx
.Lspeed:
        mov     rcx, rbx
        shl     rcx, 4
        lea     rax, [rip + speeds]
        movsd   xmm0, [rax + rcx]       # v_l
        movsd   xmm1, [rax + rcx + 8]   # v_r
        movsd   xmm2, xmm1
        addsd   xmm2, xmm0
        divsd   xmm2, [rip + two]       # v
        movsd   xmm3, xmm1
        subsd   xmm3, xmm0
        divsd   xmm3, [rip + track]     # omega
        lea     rdi, [rip + fmt_speed]
        mov     eax, 4
        call    printf@PLT
        mov     rcx, rbx
        shl     rcx, 4
        lea     rax, [rip + speeds]
        movsd   xmm0, [rax + rcx]
        movsd   xmm1, [rax + rcx + 8]
        ucomisd xmm1, xmm0
        jne     1f
        jp      1f
        lea     rdi, [rip + fmt_straight]
        xor     eax, eax
        call    printf@PLT
        jmp     2f
1:      movsd   xmm2, [rip + track]
        divsd   xmm2, [rip + two]
        movsd   xmm3, xmm1
        addsd   xmm3, xmm0
        mulsd   xmm2, xmm3
        movsd   xmm3, xmm1
        subsd   xmm3, xmm0
        divsd   xmm2, xmm3              # R = track / 2 (v_r + v_l) / (v_r - v_l)
        movsd   xmm0, xmm2
        lea     rdi, [rip + fmt_radius]
        mov     eax, 1
        call    printf@PLT
2:      inc     ebx
        cmp     ebx, 4
        jne     .Lspeed

        movsd   xmm0, [rip + track]
        call    odometry
        movsd   [rsp], xmm0
        movsd   [rsp + 8], xmm1
        movsd   [rsp + 16], xmm2
        mulsd   xmm2, [rip + k_180]
        divsd   xmm2, [rip + pi]
        lea     rdi, [rip + fmt_odo]
        mov     eax, 3
        call    printf@PLT
# The exact path: 500 counts straight, then an arc of radius R through 400 counts' difference.
        movsd   xmm0, [rip + k_500]
        mulsd   xmm0, [rip + per_count]
        movsd   [rsp + 48], xmm0        # start
        movsd   xmm0, [rip + track]
        divsd   xmm0, [rip + two]
        mulsd   xmm0, [rip + k_20]
        divsd   xmm0, [rip + four]
        movsd   [rsp + 56], xmm0        # radius = track / 2 (12 + 8) / (12 - 8)
        movsd   xmm0, [rip + k_400]
        mulsd   xmm0, [rip + per_count]
        divsd   xmm0, [rip + track]
        movsd   [rsp + 40], xmm0        # turned = 100 (12 - 8) per count / track
        call    sin@PLT
        mulsd   xmm0, [rsp + 56]
        addsd   xmm0, [rsp + 48]
        movsd   [rsp + 24], xmm0        # the exact x
        movsd   xmm0, [rsp + 40]
        call    cos@PLT
        movsd   xmm1, [rip + one]
        subsd   xmm1, xmm0
        mulsd   xmm1, [rsp + 56]
        movsd   [rsp + 32], xmm1        # the exact y
        movsd   xmm0, [rsp + 24]
        movsd   xmm2, [rsp + 40]
        mulsd   xmm2, [rip + k_180]
        divsd   xmm2, [rip + pi]
        lea     rdi, [rip + fmt_arc]
        mov     eax, 3
        call    printf@PLT
        movsd   xmm0, [rsp]
        subsd   xmm0, [rsp + 24]
        mulsd   xmm0, xmm0
        movsd   xmm1, [rsp + 8]
        subsd   xmm1, [rsp + 32]
        mulsd   xmm1, xmm1
        addsd   xmm0, xmm1
        sqrtsd  xmm0, xmm0
        mulsd   xmm0, [rip + thousand]
        lea     rdi, [rip + fmt_off]
        mov     eax, 1
        call    printf@PLT
        movsd   xmm0, [rip + track]
        mulsd   xmm0, [rip + wide]
        call    odometry
        subsd   xmm0, [rsp + 24]
        mulsd   xmm0, xmm0
        subsd   xmm1, [rsp + 32]
        mulsd   xmm1, xmm1
        addsd   xmm0, xmm1
        sqrtsd  xmm1, xmm0
        mulsd   xmm1, [rip + thousand]
        movsd   xmm0, xmm2
        mulsd   xmm0, [rip + k_180]
        divsd   xmm0, [rip + pi]
        lea     rdi, [rip + fmt_wide]
        mov     eax, 2
        call    printf@PLT

        xor     eax, eax
        add     rsp, 72
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
