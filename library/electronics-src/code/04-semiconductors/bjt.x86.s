/* A bipolar transistor's currents, a saturated switch, and the gain of a common-emitter stage.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
signbit:    .quad 0x8000000000000000, 0 # flips the sign: negation
vt:         .double 0.02585             # thermal voltage near 27 C
beta:       .double 150.0
i_b0:       .double 20e-6
v_in:       .double 3.3
v_be:       .double 0.7
r_b:        .double 1e3
r_c:        .double 150.0
supply:     .double 5.0
v_led:      .double 2.0                 # a red LED
v_sat:      .double 0.1                 # a saturated transistor
hundred:    .double 100.0
ten:        .double 10.0
half_v:     .double 2.5                 # half of a 5 V supply
currents:   .double 0.1e-3, 1e-3, 5e-3
kilo:       .double 1e3
mega:       .double 1e6
fmt_beta:   .asciz "beta %.0f and I_B %.0f uA: I_C %.2f mA, I_E %.2f mA, I_C / I_E %.4f\n"
fmt_sw:     .asciz "switch: I_B %.2f mA, I_C %.2f mA, forced gain %.1f; at beta 100 it needs only %.3f mA\n"
fmt_rb:     .asciz "  for a forced gain of 10, R_B at most %.0f ohm\n"
fmt_gm:     .asciz "I_C %.1f mA: g_m %7.2f mS, R_C %6.0f ohm, A_v %.1f\n"
fmt_end:    .asciz "  the gain is the voltage across R_C over V_T, whatever the current\n"

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 24                 # the base resistor's voltage, and I_C

        movsd   xmm0, [rip + beta]
        movsd   xmm5, [rip + i_b0]
        movapd  xmm6, xmm0
        mulsd   xmm6, xmm5              # I_C = beta I_B
        movapd  xmm7, xmm6
        addsd   xmm7, xmm5              # I_E = I_C + I_B
        movapd  xmm1, xmm5
        mulsd   xmm1, [rip + mega]
        movapd  xmm2, xmm6
        mulsd   xmm2, [rip + kilo]
        movapd  xmm3, xmm7
        mulsd   xmm3, [rip + kilo]
        movapd  xmm4, xmm6
        divsd   xmm4, xmm7              # alpha = I_C / I_E
        lea     rdi, [rip + fmt_beta]
        mov     eax, 5
        call    printf@PLT

# The page's switch: a 3.3 V pin through 1k drives the base; the collector feeds a red LED from 5 V.
        movsd   xmm4, [rip + v_in]
        subsd   xmm4, [rip + v_be]
        movsd   [rsp], xmm4             # across R_B
        divsd   xmm4, [rip + r_b]       # I_B
        movsd   xmm5, [rip + supply]
        subsd   xmm5, [rip + v_led]
        subsd   xmm5, [rip + v_sat]
        divsd   xmm5, [rip + r_c]       # I_C
        movsd   [rsp + 8], xmm5
        movapd  xmm0, xmm4
        mulsd   xmm0, [rip + kilo]
        movapd  xmm1, xmm5
        mulsd   xmm1, [rip + kilo]
        movapd  xmm2, xmm5
        divsd   xmm2, xmm4              # the forced gain, I_C / I_B
        movapd  xmm3, xmm5
        divsd   xmm3, [rip + hundred]
        mulsd   xmm3, [rip + kilo]      # the base current at beta 100
        lea     rdi, [rip + fmt_sw]
        mov     eax, 4
        call    printf@PLT
        movsd   xmm1, [rsp + 8]
        divsd   xmm1, [rip + ten]
        movsd   xmm0, [rsp]
        divsd   xmm0, xmm1              # R_B for I_B = I_C / 10
        lea     rdi, [rip + fmt_rb]
        mov     eax, 1
        call    printf@PLT

        xor     ebx, ebx
.Lstage:
        lea     rax, [rip + currents]
        movsd   xmm0, [rax + rbx*8]     # I_C
        movapd  xmm1, xmm0
        divsd   xmm1, [rip + vt]        # g_m = I_C / V_T
        movsd   xmm2, [rip + half_v]
        divsd   xmm2, xmm0              # R_C drops half the supply at the operating point
        movapd  xmm3, xmm1
        xorpd   xmm3, [rip + signbit]
        mulsd   xmm3, xmm2              # A_v = -g_m R_C
        mulsd   xmm1, [rip + kilo]
        mulsd   xmm0, [rip + kilo]
        lea     rdi, [rip + fmt_gm]
        mov     eax, 4
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lstage
        lea     rdi, [rip + fmt_end]
        xor     eax, eax
        call    printf@PLT

        xor     eax, eax
        add     rsp, 24
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
