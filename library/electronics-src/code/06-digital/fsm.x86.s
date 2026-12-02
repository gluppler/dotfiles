/* A traffic light as a state machine, run from a 32-bit millisecond clock that wraps round.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
green:      .asciz "GREEN"
yellow:     .asciz "YELLOW"
red:        .asciz "RED"
fmt_start:  .asciz "clock starts at %u, ten seconds before it wraps\n"
fmt_step:   .asciz "after %6u ms (clock %10u): %s\n"

# The table, one 16-byte step per state (0 GREEN, 1 YELLOW, 2 RED): the next state, how long
# this one lasts in ms, and its name.
        .section .data.rel.ro
        .align 8
table:      .long 1, 30000
            .quad green
            .long 2, 4000
            .quad yellow
            .long 0, 30000
            .quad red

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        push    r14

        mov     r12d, -10000            # UINT32_MAX - 9999: the clock wraps to 0 ten seconds in
        mov     esi, r12d
        lea     rdi, [rip + fmt_start]
        xor     eax, eax
        call    printf@PLT
        xor     r13d, r13d              # now: GREEN
        mov     r14d, r12d              # since
        mov     ebx, 1                  # t
.Ltick:
        mov     eax, r12d
        add     eax, ebx                # ms = start + t, wrapping as a hardware counter does
        mov     ecx, eax
        sub     ecx, r14d               # unsigned: the elapsed time stays right across the wrap
        mov     edx, r13d
        shl     edx, 4
        lea     rsi, [rip + table]
        add     rsi, rdx
        cmp     ecx, [rsi + 4]
        jb      1f
        mov     r13d, [rsi]             # the next state
        mov     r14d, eax               # since = ms
        mov     edx, r13d
        shl     edx, 4
        lea     rsi, [rip + table]
        mov     rcx, [rsi + rdx + 8]    # its name
        mov     edx, eax
        mov     esi, ebx
        lea     rdi, [rip + fmt_step]
        xor     eax, eax
        call    printf@PLT
1:      inc     ebx
        cmp     ebx, 140000
        jbe     .Ltick

        xor     eax, eax
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
