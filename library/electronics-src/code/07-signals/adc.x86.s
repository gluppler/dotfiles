/* ADC steps and codes, and the quantisation noise of an ideal converter measured on a sine.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
vref:       .double 3.3
thousand:   .double 1e3
k_602:      .double 6.02
k_176:      .double 1.76
steps12:    .double 4096.0
inputs:     .double 0.0, 1.0, 1.65, 3.2995
half:       .double 0.5
one:        .double 1.0
two:        .double 2.0
ten:        .double 10.0
two_pi:     .double 6.283185307179586476925286766559
f_sig:      .double 0.0123456789        # the sine's frequency, in cycles per sample
widths:     .long 8, 10, 12, 16
tests:      .long 4, 8, 12
fmt_width:  .asciz "%2d bits: %5d steps, LSB %8.4f mV, ideal SNR %5.1f dB\n"
fmt_code:   .asciz "12 bits, %.4f V in: code %4d, reading back %.4f V\n"
fmt_sine:   .asciz "%2d bits on a sine: measured SNR %5.1f dB, 6.02 N + 1.76 = %5.1f dB\n"

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        sub     rsp, 56                 # the 12-bit LSB; top, top / 2, signal, noise, 2 pi f, x

        xor     ebx, ebx
.Lwidth:
        lea     rax, [rip + widths]
        mov     r12d, [rax + rbx*4]     # bits
        mov     edx, 1
        mov     ecx, r12d
        shl     edx, cl                 # 2^bits steps
        cvtsi2sd xmm1, edx
        movsd   xmm0, [rip + vref]
        divsd   xmm0, xmm1              # the LSB
        mulsd   xmm0, [rip + thousand]  # in mV
        cvtsi2sd xmm1, r12d
        mulsd   xmm1, [rip + k_602]
        addsd   xmm1, [rip + k_176]     # the ideal SNR, 6.02 N + 1.76 dB
        mov     esi, r12d
        lea     rdi, [rip + fmt_width]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lwidth

        movsd   xmm0, [rip + vref]
        divsd   xmm0, [rip + steps12]
        movsd   [rsp], xmm0             # the LSB at 12 bits
        xor     ebx, ebx
.Lcode:
        lea     rax, [rip + inputs]
        movsd   xmm0, [rax + rbx*8]
        divsd   xmm0, [rsp]
        addsd   xmm0, [rip + half]
        call    floor@PLT               # to the nearest step
        cvttsd2si r12d, xmm0            # the code
        cvtsi2sd xmm1, r12d
        mulsd   xmm1, [rsp]             # read back
        lea     rax, [rip + inputs]
        movsd   xmm0, [rax + rbx*8]
        mov     esi, r12d
        lea     rdi, [rip + fmt_code]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lcode

# Quantise a full-scale sine, then compare the error's power with the signal's.
        movsd   xmm0, [rip + two_pi]
        mulsd   xmm0, [rip + f_sig]
        movsd   [rsp + 40], xmm0        # 2 pi f, radians per sample
        xor     ebx, ebx
.Ltest:
        lea     rax, [rip + tests]
        mov     r12d, [rax + rbx*4]     # bits
        mov     eax, 1
        mov     ecx, r12d
        shl     eax, cl
        dec     eax                     # top = 2^bits - 1
        cvtsi2sd xmm0, eax
        movsd   [rsp + 8], xmm0
        divsd   xmm0, [rip + two]
        movsd   [rsp + 16], xmm0        # top / 2, the sine's centre
        xorpd   xmm0, xmm0
        movsd   [rsp + 24], xmm0        # signal
        movsd   [rsp + 32], xmm0        # noise
        xor     r13d, r13d              # n
.Lsample:
        cvtsi2sd xmm0, r13d
        mulsd   xmm0, [rsp + 40]
        call    sin@PLT
        addsd   xmm0, [rip + one]
        divsd   xmm0, [rip + two]
        mulsd   xmm0, [rsp + 8]
        movsd   [rsp + 48], xmm0        # x = (sin + 1) / 2 top
        addsd   xmm0, [rip + half]
        call    floor@PLT
        subsd   xmm0, [rsp + 48]        # error = the nearest step - x
        mulsd   xmm0, xmm0
        movsd   xmm1, [rsp + 32]
        addsd   xmm1, xmm0
        movsd   [rsp + 32], xmm1        # noise += error^2
        movsd   xmm0, [rsp + 48]
        subsd   xmm0, [rsp + 16]
        mulsd   xmm0, xmm0
        movsd   xmm1, [rsp + 24]
        addsd   xmm1, xmm0
        movsd   [rsp + 24], xmm1        # signal += (x - top / 2)^2
        inc     r13d
        cmp     r13d, 10000
        jne     .Lsample
        movsd   xmm0, [rsp + 24]
        divsd   xmm0, [rsp + 32]
        call    log10@PLT
        mulsd   xmm0, [rip + ten]       # the measured SNR, dB
        cvtsi2sd xmm1, r12d
        mulsd   xmm1, [rip + k_602]
        addsd   xmm1, [rip + k_176]
        mov     esi, r12d
        lea     rdi, [rip + fmt_sine]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Ltest

        xor     eax, eax
        add     rsp, 56
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
