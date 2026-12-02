/* Inverting, non-inverting, summing and difference amplifiers, with ideal op-amps.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff   # clears the sign bit: fabs
signbit:    .quad 0x8000000000000000, 0                     # flips the sign: negation
one:        .double 1.0
quarter:    .double 0.25
zero:       .double 0.0
tiny:       .double 1e-9
r100k:      .double 100e3
r90k:       .double 90e3
r10k:       .double 10e3
r5k:        .double 5e3
high:       .double 3.3                 # a logic 1
tenth:      .double 0.1                 # the shunt, in ohms
twelve:     .double 12.0
v12_1:      .double 12.1
amps:       .double 0.5, 1.0, 2.0
codes:      .long 0, 1, 2, 3, 8, 15
fmt_inv:    .asciz "inverting, 100k over 10k: gain %.1f, 0.25 V in gives %.2f V, input impedance 10k\n"
fmt_non:    .asciz "non-inverting, 90k over 10k: gain %.1f; the follower: gain %.1f\n"
fmt_dac:    .asciz "DAC code %2d (%s): %7.4f V\n"
fmt_shunt:  .asciz "%.1f A through 0.1 ohm, gain 100k / 10k: %.3f V\n"
fmt_rail:   .asciz "the same shunt on a 12 V rail, inputs 12.000 and 12.100 V: %.3f V\n"

        .text
# tidy: x in xmm0.  Rounding can leave a remainder such as -2e-15 where the answer is zero.
tidy:
        movapd  xmm1, xmm0
        andpd   xmm1, [rip + absmask]
        comisd  xmm1, [rip + tiny]
        jae     1f
        xorpd   xmm0, xmm0
1:      ret

# inverting: v in xmm0, R_f in xmm1, R_in in xmm2.  v_out = -R_f / R_in v.
inverting:
        xorpd   xmm1, [rip + signbit]
        divsd   xmm1, xmm2
        mulsd   xmm1, xmm0
        movapd  xmm0, xmm1
        ret

# noninverting: v in xmm0, R_f in xmm1, R_g in xmm2.  v_out = (1 + R_f / R_g) v.
noninverting:
        divsd   xmm1, xmm2
        addsd   xmm1, [rip + one]
        mulsd   xmm1, xmm0
        movapd  xmm0, xmm1
        ret

# difference: v1 in xmm0, v2 in xmm1, R1 in xmm2, R2 in xmm3.  v_out = R2 / R1 (v2 - v1).
difference:
        divsd   xmm3, xmm2
        subsd   xmm1, xmm0
        mulsd   xmm3, xmm1
        movapd  xmm0, xmm3
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        sub     rsp, 24                 # one saved result; the code's bits as text

        movsd   xmm0, [rip + one]
        movsd   xmm1, [rip + r100k]
        movsd   xmm2, [rip + r10k]
        call    inverting
        movsd   [rsp], xmm0
        movsd   xmm0, [rip + quarter]
        movsd   xmm1, [rip + r100k]
        movsd   xmm2, [rip + r10k]
        call    inverting
        movapd  xmm1, xmm0
        movsd   xmm0, [rsp]
        lea     rdi, [rip + fmt_inv]
        mov     eax, 2
        call    printf@PLT

        movsd   xmm0, [rip + one]
        movsd   xmm1, [rip + r90k]
        movsd   xmm2, [rip + r10k]
        call    noninverting
        movsd   [rsp], xmm0
        movsd   xmm0, [rip + one]
        movsd   xmm1, [rip + zero]      # the follower: no R_f
        movsd   xmm2, [rip + r10k]
        call    noninverting
        movapd  xmm1, xmm0
        movsd   xmm0, [rsp]
        lea     rdi, [rip + fmt_non]
        mov     eax, 2
        call    printf@PLT

# A 4-bit DAC: bit 3 through R, bit 2 through 2R, bit 1 through 4R, bit 0 through 8R, summed into R_f.
        mov     byte ptr [rsp + 12], 0  # ends the text of the bits
        xor     ebx, ebx                # which code
.Lcode:
        lea     rax, [rip + codes]
        mov     r12d, [rax + rbx*4]     # the code
        xorpd   xmm2, xmm2              # the total current into the sum
        xor     r13d, r13d              # bit
.Lbit:
        mov     eax, r12d
        mov     ecx, r13d
        shr     eax, cl
        and     eax, 1
        jz      1f
        mov     edx, 8
        shr     edx, cl                 # 1 << (3 - bit)
        cvtsi2sd xmm1, edx
        mulsd   xmm1, [rip + r10k]
        movsd   xmm0, [rip + high]
        divsd   xmm0, xmm1
        addsd   xmm2, xmm0              # total += high / (R 2^(3 - bit))
1:      add     al, '0'
        mov     edx, 3
        sub     edx, r13d
        mov     [rsp + 8 + rdx], al     # the bit's digit, most significant first
        inc     r13d
        cmp     r13d, 4
        jne     .Lbit
        movsd   xmm0, [rip + r5k]
        xorpd   xmm0, [rip + signbit]
        mulsd   xmm0, xmm2              # v_out = -R_f total
        call    tidy
        lea     rdx, [rsp + 8]
        mov     esi, r12d
        lea     rdi, [rip + fmt_dac]
        mov     eax, 1
        call    printf@PLT
        inc     ebx
        cmp     ebx, 6
        jne     .Lcode

        xor     ebx, ebx
.Lshunt:
        lea     rax, [rip + amps]
        movsd   xmm1, [rax + rbx*8]
        mulsd   xmm1, [rip + tenth]     # across a 0.1 ohm shunt to ground
        movsd   xmm0, [rip + zero]
        movsd   xmm2, [rip + r10k]
        movsd   xmm3, [rip + r100k]
        call    difference
        movapd  xmm1, xmm0
        lea     rax, [rip + amps]
        movsd   xmm0, [rax + rbx*8]
        lea     rdi, [rip + fmt_shunt]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lshunt

        movsd   xmm0, [rip + twelve]
        movsd   xmm1, [rip + v12_1]
        movsd   xmm2, [rip + r10k]
        movsd   xmm3, [rip + r100k]
        call    difference
        lea     rdi, [rip + fmt_rail]
        mov     eax, 1
        call    printf@PLT

        xor     eax, eax
        add     rsp, 24
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
