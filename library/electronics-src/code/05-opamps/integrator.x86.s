/* An integrator fed a square wave, stepped through time, and a differentiator that undoes it.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff   # clears the sign bit: fabs
signbit:    .quad 0x8000000000000000, 0                     # flips the sign: negation
res:        .double 10e3
cap:        .double 100e-9
step:       .double 10e-6               # dt
one:        .double 1.0
minus_one:  .double -1.0
tiny:       .double 1e-9
kilo:       .double 1e3
mega:       .double 1e6
fmt_head:   .asciz "RC %.0f ms; input +1 V for 2 ms, then -1 V for 2 ms; steps of %.0f us\n"
fmt_step:   .asciz "  %.1f ms: in %2.0f V, integrator %7.4f V, differentiator of that %7.4f V\n"

        .text
# tidy: x in xmm0.  Rounding can leave a remainder such as -4e-15 where the answer is zero.
tidy:
        movapd  xmm1, xmm0
        andpd   xmm1, [rip + absmask]
        comisd  xmm1, [rip + tiny]
        jae     1f
        xorpd   xmm0, xmm0
1:      ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 40                 # RC, the output, the step before, v_in, the differentiator

        movsd   xmm0, [rip + res]
        mulsd   xmm0, [rip + cap]
        movsd   [rsp], xmm0             # RC
        xorpd   xmm1, xmm1
        movsd   [rsp + 8], xmm1         # the integrator's output starts at 0
        mulsd   xmm0, [rip + kilo]
        movsd   xmm1, [rip + step]
        mulsd   xmm1, [rip + mega]
        lea     rdi, [rip + fmt_head]
        mov     eax, 2
        call    printf@PLT

        mov     ebx, 1                  # k
.Lstep:
        movsd   xmm0, [rip + one]
        cmp     ebx, 200
        jle     1f
        movsd   xmm0, [rip + minus_one]
1:      movsd   [rsp + 24], xmm0        # v_in: +1 V for 2 ms, then -1 V
        movsd   xmm1, [rsp + 8]
        movsd   [rsp + 16], xmm1        # the output before this step
        mulsd   xmm0, [rip + step]
        divsd   xmm0, [rsp]
        subsd   xmm1, xmm0
        movsd   [rsp + 8], xmm1         # v_out -= v_in dt / RC: -(1/RC) times the integral of v_in
        mov     eax, ebx
        xor     edx, edx
        mov     ecx, 50
        div     ecx
        test    edx, edx
        jnz     2f                      # print every 50th step
        movsd   xmm0, [rsp]
        xorpd   xmm0, [rip + signbit]
        subsd   xmm1, [rsp + 16]
        mulsd   xmm0, xmm1
        divsd   xmm0, [rip + step]
        movsd   [rsp + 32], xmm0        # the differentiator: v = -RC dv_in/dt
        movsd   xmm0, [rsp + 8]
        call    tidy
        movapd  xmm2, xmm0
        movsd   xmm3, [rsp + 32]
        movsd   xmm1, [rsp + 24]
        cvtsi2sd xmm0, ebx
        mulsd   xmm0, [rip + step]
        mulsd   xmm0, [rip + kilo]      # the time, in ms
        lea     rdi, [rip + fmt_step]
        mov     eax, 4
        call    printf@PLT
2:      inc     ebx
        cmp     ebx, 400
        jle     .Lstep

        xor     eax, eax
        add     rsp, 40
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
