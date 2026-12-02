/* Kirchhoff's laws checked: the currents at a node, and the voltages round a loop.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 16
absmask:    .quad 0x7fffffffffffffff, 0x7fffffffffffffff   # clears the sign bit: fabs
node:       .double 3.0, -1.0, -2.0     # currents into one node, mA: positive in, negative out
resistors:  .double 1000.0, 2000.0, 3000.0
tiny:       .double 1e-9
battery:    .double 9.0
thousand:   .double 1e3
fmt_node:   .asciz "node: %.1f mA in, %.1f mA and %.1f mA out, signed sum %.3f mA\n"
fmt_loop:   .asciz "loop: %.3f mA through %.0fk\n"
fmt_lift:   .asciz "  the battery lifts the walk to %.3f V\n"
fmt_drop:   .asciz "  R%d, %.0fk, drops %.3f V, leaving %.3f V\n"
fmt_back:   .asciz "  back at the start at %.3f V: the rises and drops sum to zero\n"

        .text
# tidy: x in xmm0.  Rounding can leave a remainder such as -4e-16 where the answer is zero;
# return zero for anything smaller than 1e-9 either way.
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
        sub     rsp, 24                 # current, total resistance, potential

        xorpd   xmm0, xmm0              # the signed sum, in order
        addsd   xmm0, [rip + node]
        addsd   xmm0, [rip + node + 8]
        addsd   xmm0, [rip + node + 16]
        call    tidy
        movapd  xmm3, xmm0
        movsd   xmm0, [rip + node]
        xorpd   xmm4, xmm4
        movapd  xmm1, xmm4
        subsd   xmm1, [rip + node + 8]  # -node[1]
        movapd  xmm2, xmm4
        subsd   xmm2, [rip + node + 16] # -node[2]
        lea     rdi, [rip + fmt_node]
        mov     eax, 4
        call    printf@PLT

        xorpd   xmm1, xmm1              # total resistance of the loop
        addsd   xmm1, [rip + resistors]
        addsd   xmm1, [rip + resistors + 8]
        addsd   xmm1, [rip + resistors + 16]
        movsd   [rsp + 8], xmm1
        movsd   xmm0, [rip + battery]
        divsd   xmm0, xmm1              # one loop, one current
        movsd   [rsp], xmm0
        mulsd   xmm0, [rip + thousand]
        divsd   xmm1, [rip + thousand]
        lea     rdi, [rip + fmt_loop]
        mov     eax, 2
        call    printf@PLT

        movsd   xmm0, [rip + battery]
        movsd   [rsp + 16], xmm0        # the walk starts at the battery's top
        lea     rdi, [rip + fmt_lift]
        mov     eax, 1
        call    printf@PLT

        xor     ebx, ebx
.Lwalk:
        lea     rax, [rip + resistors]
        movsd   xmm2, [rsp]
        mulsd   xmm2, [rax + rbx*8]     # drop = current R
        movsd   xmm0, [rsp + 16]
        subsd   xmm0, xmm2
        movsd   [rsp + 16], xmm0        # potential -= drop
        movsd   [rsp + 8], xmm2         # keep the drop across tidy
        call    tidy
        movapd  xmm3, xmm0
        movsd   xmm2, [rsp + 8]
        lea     rax, [rip + resistors]
        movsd   xmm1, [rax + rbx*8]
        divsd   xmm1, [rip + thousand]
        lea     esi, [rbx + 1]
        lea     rdi, [rip + fmt_drop]
        mov     eax, 3
        movapd  xmm0, xmm1
        movapd  xmm1, xmm2
        movapd  xmm2, xmm3
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lwalk

        movsd   xmm0, [rsp + 16]
        call    tidy
        lea     rdi, [rip + fmt_back]
        mov     eax, 1
        call    printf@PLT

        xor     eax, eax
        add     rsp, 24
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
