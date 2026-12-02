/* The fastest clock between two flip-flops, and the hold-time check.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
t_cq:       .double 5.0                 # ns: clock to output
t_su:       .double 2.0                 # ns: setup time
thousand:   .double 1e3
delays:     .double 3.0, 8.0, 20.0, 43.0
cases:      .double 5.0, 0.0, 1.0       # t_cq, t_pd,min, t_h
            .double 0.3, 0.0, 0.5
            .double 0.3, 0.4, 0.5
name0:      .asciz "slow flip-flops"
name1:      .asciz "fast flip-flops, a wire between"
name2:      .asciz "the same with a buffer added"
met:        .asciz "met"
violated:   .asciz "violated"
fmt_delay:  .asciz "logic delay %4.1f ns: period at least %4.1f ns, f_max %6.1f MHz\n"
fmt_hold:   .asciz "%s: t_cq + t_pd,min = %.1f ns against t_h %.1f ns, hold %s\n"

        .section .data.rel.ro
        .align 8
names:      .quad name0, name1, name2

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        sub     rsp, 8                  # keeps the stack aligned at calls

        xor     ebx, ebx
.Ldelay:
        lea     rax, [rip + delays]
        movsd   xmm0, [rax + rbx*8]     # the logic delay
        movsd   xmm1, [rip + t_cq]
        addsd   xmm1, xmm0
        addsd   xmm1, [rip + t_su]      # the period: t_cq + t_pd + t_su
        movsd   xmm2, [rip + thousand]
        divsd   xmm2, xmm1              # f_max, MHz
        lea     rdi, [rip + fmt_delay]
        mov     eax, 3
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Ldelay

        xor     ebx, ebx
.Lhold:
        imul    ecx, ebx, 24
        lea     rax, [rip + cases]
        add     rcx, rax                # this case
        movsd   xmm0, [rcx]
        addsd   xmm0, [rcx + 8]         # t_cq + t_pd,min
        movsd   xmm1, [rcx + 16]        # t_h
        lea     rdx, [rip + violated]
        lea     rax, [rip + met]
        comisd  xmm0, xmm1
        cmovae  rdx, rax                # met when the sum is at least t_h
        lea     rax, [rip + names]
        mov     rsi, [rax + rbx*8]
        lea     rdi, [rip + fmt_hold]
        mov     eax, 2
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lhold

        xor     eax, eax
        add     rsp, 8
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
