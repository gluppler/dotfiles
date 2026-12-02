/* Tilt from an IMU at 100 Hz: an accelerometer alone, a gyro alone, and the two fused by a
   complementary filter, on simulated readings with noise and a gyro bias.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
dt:         .double 0.01                # s
alpha:      .double 0.98                # the filter weight
bias:       .double 1.5                 # the gyro's bias, degrees/s
pi:         .double 3.14159265358979323846
k_180:      .double 180.0
two31:      .double 2147483648.0
zero:       .double 0.0
half:       .double 0.5
one:        .double 1.0
k_15:       .double 1.5
two:        .double 2.0
three:      .double 3.0
k_25:       .double 2.5
five:       .double 5.0
k_65:       .double 6.5
eight:      .double 8.0
k_95:       .double 9.5
ten:        .double 10.0
k_20:       .double 20.0
k_30:       .double 30.0
k_50:       .double 50.0
k_005:      .double 0.05
k_1001:     .double 1001.0
fmt_head:   .asciz "   t  actual  accel   gyro  fused  (degrees)\n"
fmt_row:    .asciz "%4.1f %7.2f %6.2f %6.2f %6.2f\n"
fmt_end:    .asciz "accelerometer alone: %.2f degrees RMS off; gyro alone: drifted %.2f degrees; fused: %.2f degrees RMS off\n"
fmt_tau:    .asciz "tau = alpha dt / (1 - alpha) = %.3f s\n"

        .data
        .align 8
seed:       .quad 11

        .text
# uniform: the next number from the generator, in [0, 1), in xmm0.
uniform:
        mov     rax, [rip + seed]
        imul    rax, rax, 1103515245
        add     rax, 12345
        and     eax, 0x7fffffff         # mod 2^31
        mov     [rip + seed], rax
        cvtsi2sd xmm0, rax
        divsd   xmm0, [rip + two31]
        ret

# noise: roughly normal, with a standard deviation of 1: three uniform numbers added.  In xmm0.
noise:
        sub     rsp, 24
        call    uniform
        movsd   [rsp], xmm0
        call    uniform
        addsd   xmm0, [rsp]
        movsd   [rsp], xmm0
        call    uniform
        addsd   xmm0, [rsp]
        subsd   xmm0, [rip + k_15]
        mulsd   xmm0, [rip + two]
        add     rsp, 24
        ret

# ease: t in xmm0, a in xmm1, b in xmm2.  A smooth step from 0 at t = a to 1 at t = b.
ease:
        subsd   xmm0, xmm1
        subsd   xmm2, xmm1
        divsd   xmm0, xmm2
        maxsd   xmm0, [rip + zero]
        minsd   xmm0, [rip + one]       # u, held between 0 and 1
        movsd   xmm1, xmm0
        mulsd   xmm1, xmm0
        movsd   xmm2, xmm0
        mulsd   xmm2, [rip + two]
        movsd   xmm0, [rip + three]
        subsd   xmm0, xmm2
        mulsd   xmm0, xmm1              # u^2 (3 - 2 u)
        ret

# tilt: t in xmm0.  The true tilt in degrees: up to 30, over to -20 and back to level.
tilt:
        sub     rsp, 24                 # t, the sum so far
        movsd   [rsp], xmm0
        movsd   xmm1, [rip + one]
        movsd   xmm2, [rip + k_25]
        call    ease
        mulsd   xmm0, [rip + k_30]
        movsd   [rsp + 8], xmm0
        movsd   xmm0, [rsp]
        movsd   xmm1, [rip + five]
        movsd   xmm2, [rip + k_65]
        call    ease
        mulsd   xmm0, [rip + k_50]
        movsd   xmm1, [rsp + 8]
        subsd   xmm1, xmm0
        movsd   [rsp + 8], xmm1
        movsd   xmm0, [rsp]
        movsd   xmm1, [rip + eight]
        movsd   xmm2, [rip + k_95]
        call    ease
        mulsd   xmm0, [rip + k_20]
        addsd   xmm0, [rsp + 8]
        add     rsp, 24
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 72                 # gyro, fused, the two squared-error sums, t, actual, rate, ay, accel

        xorpd   xmm0, xmm0
        movsd   [rsp], xmm0
        movsd   [rsp + 8], xmm0
        movsd   [rsp + 16], xmm0
        movsd   [rsp + 24], xmm0
        lea     rdi, [rip + fmt_head]
        xor     eax, eax
        call    printf@PLT
        xor     ebx, ebx                # n
.Ltick:
        cvtsi2sd xmm0, ebx
        mulsd   xmm0, [rip + dt]
        movsd   [rsp + 32], xmm0        # t
        call    tilt
        movsd   [rsp + 40], xmm0        # actual
        movsd   xmm0, [rsp + 32]
        addsd   xmm0, [rip + dt]
        call    tilt
        subsd   xmm0, [rsp + 40]
        divsd   xmm0, [rip + dt]
        addsd   xmm0, [rip + bias]
        movsd   [rsp + 48], xmm0
        call    noise
        mulsd   xmm0, [rip + half]
        addsd   xmm0, [rsp + 48]
        movsd   [rsp + 48], xmm0        # rate, degrees/s
        movsd   xmm0, [rsp + 40]
        mulsd   xmm0, [rip + pi]
        divsd   xmm0, [rip + k_180]
        call    sin@PLT
        movsd   [rsp + 56], xmm0
        call    noise
        mulsd   xmm0, [rip + k_005]
        addsd   xmm0, [rsp + 56]
        movsd   [rsp + 56], xmm0        # ay: gravity, in g, with vibration
        movsd   xmm0, [rsp + 40]
        mulsd   xmm0, [rip + pi]
        divsd   xmm0, [rip + k_180]
        call    cos@PLT
        movsd   [rsp + 64], xmm0
        call    noise
        mulsd   xmm0, [rip + k_005]
        addsd   xmm0, [rsp + 64]        # az
        movsd   xmm1, xmm0
        movsd   xmm0, [rsp + 56]
        call    atan2@PLT
        mulsd   xmm0, [rip + k_180]
        divsd   xmm0, [rip + pi]
        movsd   [rsp + 64], xmm0        # accel, degrees
        movsd   xmm1, [rsp + 48]
        mulsd   xmm1, [rip + dt]        # rate dt
        movsd   xmm0, [rsp]
        addsd   xmm0, xmm1
        movsd   [rsp], xmm0             # gyro += rate dt
        movsd   xmm0, [rsp + 8]
        addsd   xmm0, xmm1
        mulsd   xmm0, [rip + alpha]
        movsd   xmm2, [rip + one]
        subsd   xmm2, [rip + alpha]
        mulsd   xmm2, [rsp + 64]
        addsd   xmm0, xmm2
        movsd   [rsp + 8], xmm0         # fused = alpha (fused + rate dt) + (1 - alpha) accel
        movsd   xmm0, [rsp + 64]
        subsd   xmm0, [rsp + 40]
        mulsd   xmm0, xmm0
        addsd   xmm0, [rsp + 16]
        movsd   [rsp + 16], xmm0
        movsd   xmm0, [rsp + 8]
        subsd   xmm0, [rsp + 40]
        mulsd   xmm0, xmm0
        addsd   xmm0, [rsp + 24]
        movsd   [rsp + 24], xmm0
        mov     eax, ebx
        xor     edx, edx
        mov     ecx, 100
        div     ecx
        test    edx, edx
        jnz     1f                      # every hundredth reading
        movsd   xmm0, [rsp + 32]
        movsd   xmm1, [rsp + 40]
        movsd   xmm2, [rsp + 64]
        movsd   xmm3, [rsp]
        movsd   xmm4, [rsp + 8]
        lea     rdi, [rip + fmt_row]
        mov     eax, 5
        call    printf@PLT
1:      inc     ebx
        cmp     ebx, 1000
        jle     .Ltick

        movsd   xmm0, [rsp + 16]
        divsd   xmm0, [rip + k_1001]
        sqrtsd  xmm0, xmm0
        movsd   [rsp + 32], xmm0
        movsd   xmm0, [rip + ten]
        call    tilt
        movsd   xmm1, [rsp]
        subsd   xmm1, xmm0              # how far the gyro alone drifted
        movsd   xmm2, [rsp + 24]
        divsd   xmm2, [rip + k_1001]
        sqrtsd  xmm2, xmm2
        movsd   xmm0, [rsp + 32]
        lea     rdi, [rip + fmt_end]
        mov     eax, 3
        call    printf@PLT
        movsd   xmm0, [rip + alpha]
        mulsd   xmm0, [rip + dt]
        movsd   xmm1, [rip + one]
        subsd   xmm1, [rip + alpha]
        divsd   xmm0, xmm1              # tau = alpha dt / (1 - alpha)
        lea     rdi, [rip + fmt_tau]
        mov     eax, 1
        call    printf@PLT

        xor     eax, eax
        add     rsp, 72
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
