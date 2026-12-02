/* Aliasing: where frequencies above half the sampling rate land, and samples that cannot
   tell two sines apart.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff
tiny:       .double 1e-9
half:       .double 0.5
two:        .double 2.0
kilo:       .double 1e3
f_s:        .double 10e3                # the sampling rate, Hz
f_1k:       .double 1e3
f_11k:      .double 11e3
f_20k:      .double 20e3
two_pi:     .double 6.283185307179586476925286766559
freqs:      .double 1e3, 4e3, 6e3, 9e3, 11e3, 21e3, 49e3
fmt_alias:  .asciz "%2.0f kHz sampled at %.0f kHz looks like %.0f kHz\n"
fmt_sample: .asciz "sample %d: 1 kHz gives %7.4f, 11 kHz gives %7.4f\n"
fmt_cd:     .asciz "to keep audio up to 20 kHz, sample faster than %.0f kHz; CDs use 44.1 kHz\n"

        .text
# tidy: x in xmm0.  Rounding can leave a remainder such as -5e-16 where the answer is zero; show it as zero.
tidy:
        movsd   xmm1, xmm0
        andpd   xmm1, [rip + absmask]
        movsd   xmm2, [rip + tiny]
        comisd  xmm2, xmm1
        jbe     1f
        xorpd   xmm0, xmm0
1:      ret

# alias: f in xmm0, fs in xmm1.  |f - k f_s| for the nearest whole k: the frequency the samples show.
alias:
        sub     rsp, 24
        movsd   [rsp], xmm0
        movsd   [rsp + 8], xmm1
        divsd   xmm0, xmm1
        addsd   xmm0, [rip + half]
        call    floor@PLT               # k
        mulsd   xmm0, [rsp + 8]
        movsd   xmm1, [rsp]
        subsd   xmm1, xmm0
        andpd   xmm1, [rip + absmask]
        movsd   xmm0, xmm1
        add     rsp, 24
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 24                 # the 1 kHz sample

        xor     ebx, ebx
.Lfreq:
        lea     rax, [rip + freqs]
        movsd   xmm0, [rax + rbx*8]
        movsd   xmm1, [rip + f_s]
        call    alias
        divsd   xmm0, [rip + kilo]
        movsd   xmm2, xmm0              # what the samples show, kHz
        lea     rax, [rip + freqs]
        movsd   xmm0, [rax + rbx*8]
        divsd   xmm0, [rip + kilo]
        movsd   xmm1, [rip + f_s]
        divsd   xmm1, [rip + kilo]
        lea     rdi, [rip + fmt_alias]
        mov     eax, 3
        call    printf@PLT
        inc     ebx
        cmp     ebx, 7
        jne     .Lfreq

        xor     ebx, ebx                # n
.Lsample:
        movsd   xmm0, [rip + two_pi]
        mulsd   xmm0, [rip + f_1k]
        cvtsi2sd xmm1, ebx
        mulsd   xmm0, xmm1
        divsd   xmm0, [rip + f_s]
        call    sin@PLT                 # sin(2 pi 1 kHz n / f_s)
        call    tidy
        movsd   [rsp], xmm0
        movsd   xmm0, [rip + two_pi]
        mulsd   xmm0, [rip + f_11k]
        cvtsi2sd xmm1, ebx
        mulsd   xmm0, xmm1
        divsd   xmm0, [rip + f_s]
        call    sin@PLT                 # sin(2 pi 11 kHz n / f_s)
        call    tidy
        movsd   xmm1, xmm0
        movsd   xmm0, [rsp]
        mov     esi, ebx
        lea     rdi, [rip + fmt_sample]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 6
        jne     .Lsample

        movsd   xmm0, [rip + two]
        mulsd   xmm0, [rip + f_20k]
        divsd   xmm0, [rip + kilo]      # the Nyquist rate for 20 kHz, kHz
        lea     rdi, [rip + fmt_cd]
        mov     eax, 1
        call    printf@PLT

        xor     eax, eax
        add     rsp, 24
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
