/* Noise margins of four logic families, and which family can safely drive which.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
ttl:        .asciz "TTL (74LS), 5 V"
ttl_s:      .asciz "74LS"
hc:         .asciz "CMOS (74HC), 5 V"
hc_s:       .asciz "74HC"
lv33:       .asciz "LVCMOS, 3.3 V"
lv33_s:     .asciz "3.3V"
lv18:       .asciz "LVCMOS, 1.8 V"
lv18_s:     .asciz "1.8V"
over:       .asciz "over"
ok:         .asciz "ok"
no:         .asciz "no"
comma:      .asciz ", "
empty:      .asciz ""
fmt_nm:     .asciz "%-16s: NM_H = V_OH - V_IH = %4d mV, NM_L = V_IL - V_OL = %4d mV\n"
fmt_key:    .asciz "over: a higher supply than the input's; no: the levels do not meet\n"
fmt_drives: .asciz "%s drives: "
fmt_pair:   .asciz "%s%s %s"
fmt_nl:     .asciz "\n"

# A family is 40 bytes: its name, a short name, then in millivolts the supply,
# V_IL, V_IH, V_OL and V_OH, and 4 bytes of padding.
        .equ    NAME, 0
        .equ    ABBREV, 8
        .equ    SUPPLY, 16
        .equ    VIL, 20
        .equ    VIH, 24
        .equ    VOL, 28
        .equ    VOH, 32
        .section .data.rel.ro
        .align 8
families:   .quad ttl, ttl_s
            .long 5000, 800, 2000, 500, 2700, 0
            .quad hc, hc_s
            .long 5000, 1500, 3500, 100, 4400, 0
            .quad lv33, lv33_s
            .long 3300, 800, 2000, 400, 2400, 0
            .quad lv18, lv18_s
            .long 1800, 630, 1170, 450, 1350, 0

        .text
        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        push    r13
        push    r14

        xor     ebx, ebx
.Lmargins:
        imul    eax, ebx, 40
        lea     r12, [rip + families]
        add     r12, rax
        mov     edx, [r12 + VOH]
        sub     edx, [r12 + VIH]        # NM_H = V_OH - V_IH
        mov     ecx, [r12 + VIL]
        sub     ecx, [r12 + VOL]        # NM_L = V_IL - V_OL
        mov     rsi, [r12 + NAME]
        lea     rdi, [rip + fmt_nm]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lmargins
        lea     rdi, [rip + fmt_key]
        xor     eax, eax
        call    printf@PLT

        xor     ebx, ebx                # the driving family
.Lout:
        imul    eax, ebx, 40
        lea     r12, [rip + families]
        add     r12, rax
        mov     rsi, [r12 + ABBREV]
        lea     rdi, [rip + fmt_drives]
        xor     eax, eax
        call    printf@PLT
        xor     r13d, r13d              # the driven family
.Lin:
        imul    eax, r13d, 40
        lea     r14, [rip + families]
        add     r14, rax
        lea     rcx, [rip + over]
        mov     eax, [r12 + SUPPLY]
        cmp     eax, [r14 + SUPPLY]
        jg      1f                      # a higher supply than the input's
        lea     rcx, [rip + no]
        mov     eax, [r12 + VOH]
        cmp     eax, [r14 + VIH]
        jl      1f                      # its high is not high enough
        mov     eax, [r12 + VOL]
        cmp     eax, [r14 + VIL]
        jg      1f                      # its low is not low enough
        lea     rcx, [rip + ok]
1:      mov     rdx, [r14 + ABBREV]
        lea     rsi, [rip + comma]
        lea     rax, [rip + empty]
        test    r13d, r13d
        cmovz   rsi, rax                # no comma before the first
        lea     rdi, [rip + fmt_pair]
        xor     eax, eax
        call    printf@PLT
        inc     r13d
        cmp     r13d, 4
        jne     .Lin
        lea     rdi, [rip + fmt_nl]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, 4
        jne     .Lout

        xor     eax, eax
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
