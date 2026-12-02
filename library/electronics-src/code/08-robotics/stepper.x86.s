/* Servo pulses from a timer; stepper step angle and speed; the half-step coil sequence,
   forwards and in full steps backwards; and microstepping currents.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff
tiny:       .double 1e-9
pi:         .double 3.14159265358979323846
k_180:      .double 180.0
k_360:      .double 360.0
thousand:   .double 1000.0
eight:      .double 8.0
runs:       .long 200, 1, 1000, 1, 1000, 16, 6400, 16  # steps a second, and microsteps a step
half:       .asciz "1000", "1100", "0100", "0110", "0010", "0011", "0001", "1001"  # coils A B /A /B, 5 bytes each
one_coil:   .asciz "one coil"
two_coils:  .asciz "two coils"
fmt_servo:  .asciz "servo: a 1 MHz timer counting to 20000 gives the 20 ms period\n"
fmt_compare: .asciz "  compare %d: a %.3f ms pulse, about %5.1f degrees\n"
fmt_stepper: .asciz "stepper: %d steps a revolution, %.1f degrees a step\n"
fmt_rpm:    .asciz "  %4d steps/s, m = %2d microsteps: %6.2f rpm\n"
fmt_half:   .asciz "half step %d: A B /A /B = %s, %s\n"
fmt_back:   .asciz "full steps backwards from 1100:"
fmt_word:   .asciz " %s"
newline:    .asciz "\n"
fmt_micro:  .asciz "  microstep %d: theta_e %5.2f, I_A %.4f A, I_B %.4f A, |I| %.4f A\n"

        .equ    STEPS, 200              # a revolution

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

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        sub     rsp, 32                 # the angle, then I_A tidied, I_A and I_B

        lea     rdi, [rip + fmt_servo]
        xor     eax, eax
        call    printf@PLT
        mov     ebx, 1000               # the pulse width, microseconds
.Lservo:
        cvtsi2sd xmm0, ebx
        divsd   xmm0, [rip + thousand]
        lea     eax, [rbx - 1500]
        imul    eax, eax, 90
        cvtsi2sd xmm1, eax
        divsd   xmm1, [rip + thousand]  # (width - 1500) 90 / 1000 degrees
        mov     esi, ebx
        lea     rdi, [rip + fmt_compare]
        mov     eax, 2
        call    printf@PLT
        add     ebx, 250
        cmp     ebx, 2000
        jle     .Lservo

        mov     eax, STEPS
        cvtsi2sd xmm1, eax
        movsd   xmm0, [rip + k_360]
        divsd   xmm0, xmm1
        mov     esi, STEPS
        lea     rdi, [rip + fmt_stepper]
        mov     eax, 1
        call    printf@PLT
        xor     ebx, ebx
.Lrun:
        lea     rax, [rip + runs]
        mov     esi, [rax + rbx*8]      # f_step
        mov     edx, [rax + rbx*8 + 4]  # m
        imul    ecx, esi, 60
        cvtsi2sd xmm0, ecx
        imul    ecx, edx, STEPS
        cvtsi2sd xmm1, ecx
        divsd   xmm0, xmm1              # 60 f_step / (steps m)
        lea     rdi, [rip + fmt_rpm]
        mov     eax, 1
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lrun

        xor     ebx, ebx
.Lhalf:
        lea     rax, [rip + half]
        lea     rdx, [rbx + rbx*4]
        add     rdx, rax                # HALF[k]
        lea     rcx, [rip + one_coil]
        lea     rax, [rip + two_coils]
        test    ebx, 1
        cmovnz  rcx, rax
        mov     esi, ebx
        lea     rdi, [rip + fmt_half]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 8
        jne     .Lhalf

        lea     rdi, [rip + fmt_back]
        xor     eax, eax
        call    printf@PLT
        mov     ebx, 1                  # the phase, 1100
        xor     r12d, r12d
.Lback:
        add     ebx, 6                  # back two half steps: full steps skip the one-coil states
        and     ebx, 7
        lea     rax, [rip + half]
        lea     rsi, [rbx + rbx*4]
        add     rsi, rax
        lea     rdi, [rip + fmt_word]
        xor     eax, eax
        call    printf@PLT
        inc     r12d
        cmp     r12d, 4
        jne     .Lback
        lea     rdi, [rip + newline]
        xor     eax, eax
        call    printf@PLT

# Eighth steps from one full step to the next: 0 to 90 electrical degrees, at 1 A.
        xor     ebx, ebx
.Lmicro:
        imul    eax, ebx, 90
        cvtsi2sd xmm0, eax
        divsd   xmm0, [rip + eight]
        movsd   [rsp], xmm0             # the electrical angle, degrees
        mulsd   xmm0, [rip + pi]
        divsd   xmm0, [rip + k_180]
        movsd   [rsp + 8], xmm0
        call    cos@PLT
        movsd   [rsp + 16], xmm0        # I_A
        movsd   xmm0, [rsp + 8]
        call    sin@PLT
        movsd   [rsp + 24], xmm0        # I_B
        movsd   xmm0, [rsp + 16]
        call    tidy
        movsd   [rsp + 8], xmm0
        movsd   xmm1, [rsp + 16]
        mulsd   xmm1, xmm1
        movsd   xmm2, [rsp + 24]
        mulsd   xmm2, xmm2
        addsd   xmm1, xmm2
        sqrtsd  xmm3, xmm1              # |I|
        movsd   xmm0, [rsp]
        movsd   xmm1, [rsp + 8]
        movsd   xmm2, [rsp + 24]
        mov     esi, ebx
        lea     rdi, [rip + fmt_micro]
        mov     eax, 4
        call    printf@PLT
        inc     ebx
        cmp     ebx, 8
        jle     .Lmicro

        xor     eax, eax
        add     rsp, 32
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
