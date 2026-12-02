/* Ohm's law, the power a resistor turns into heat, and the resistance of a conductor.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .section .rodata
        .align 8
cases:  .double 5.0, 220.0, 0.25            # volts, ohms, power rating of the part in watts
        .double 3.3, 1000.0, 0.125
        .double 12.0, 4.7, 0.25
one:        .double 1.0
thousand:   .double 1e3
half:       .double 0.5
ten:        .double 10.0
pi:         .double 3.14159265358979323846
rho_copper: .double 1.68e-8                 # resistivity of copper, ohm metres
radius:     .double 0.1e-3
area0:      .double 0.5e-6
width:      .double 0.25e-3
thick:      .double 35e-6
length01:   .double 0.1
fine:       .asciz "fine"
too_much:   .asciz "too much"
fmt_case:   .asciz "%.1f V across %.1f ohm: %.2f mA, G %.3f mS, %.1f mW, %s for a %.3f W part\n"
fmt_power:  .asciz "%.1f A in %.0f ohm: V I %.3f W, I^2 R %.3f W, V^2 / R %.3f W\n"
fmt_wire:   .asciz "%s: %.1f mohm\n"
name0:      .asciz "1 m of 0.5 mm^2 wire"
name1:      .asciz "1 m of 0.2 mm diameter wire"
name2:      .asciz "10 cm trace, 0.25 mm wide and 35 um thick"

        .section .data.rel.ro
        .align 8
names:  .quad name0, name1, name2

        .text
# ohm: volts in xmm0, ohms in xmm1.
# Returns the current in xmm0, the conductance in xmm1 and the power in xmm2.
ohm:
        movapd  xmm2, xmm0              # volts
        divsd   xmm0, xmm1              # amps = volts / ohms
        movsd   xmm3, [rip + one]
        divsd   xmm3, xmm1              # siemens = 1 / ohms
        movapd  xmm1, xmm3
        mulsd   xmm2, xmm0              # watts = volts * amps
        ret

# conductor: rho in xmm0, length in xmm1, area in xmm2.  R = rho L / A, returned in xmm0.
conductor:
        mulsd   xmm0, xmm1
        divsd   xmm0, xmm2
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12
        sub     rsp, 32                 # three areas; keeps rsp on a 16-byte boundary for calls

        lea     rbx, [rip + cases]
        mov     r12d, 3
.Lcase:
        movsd   xmm0, [rbx]             # volts
        movsd   xmm1, [rbx + 8]         # ohms
        call    ohm                     # xmm0 amps, xmm1 siemens, xmm2 watts
        movsd   xmm7, [rip + thousand]
        movsd   xmm5, [rbx + 16]        # rating
        lea     rsi, [rip + fine]
        lea     rax, [rip + too_much]
        comisd  xmm2, xmm5              # watts < rating: fine, else too much
        cmovae  rsi, rax
        movapd  xmm4, xmm2
        mulsd   xmm4, xmm7              # watts * 1e3
        movapd  xmm3, xmm1
        mulsd   xmm3, xmm7              # siemens * 1e3
        movapd  xmm2, xmm0
        mulsd   xmm2, xmm7              # amps * 1e3
        movsd   xmm0, [rbx]
        movsd   xmm1, [rbx + 8]
        lea     rdi, [rip + fmt_case]
        mov     eax, 6                  # six doubles in vector registers
        call    printf@PLT
        add     rbx, 24
        dec     r12d
        jnz     .Lcase

        movsd   xmm0, [rip + half]      # amps
        movsd   xmm1, [rip + ten]       # ohms
        movapd  xmm5, xmm0
        mulsd   xmm5, xmm1              # volts = amps * ohms
        movapd  xmm2, xmm5
        mulsd   xmm2, xmm0              # V I
        movapd  xmm3, xmm0
        mulsd   xmm3, xmm0
        mulsd   xmm3, xmm1              # I^2 R
        movapd  xmm4, xmm5
        mulsd   xmm4, xmm5
        divsd   xmm4, xmm1              # V^2 / R
        lea     rdi, [rip + fmt_power]
        mov     eax, 5
        call    printf@PLT

        movsd   xmm0, [rip + area0]
        movsd   [rsp], xmm0             # 0.5 mm^2
        movsd   xmm0, [rip + pi]
        mulsd   xmm0, [rip + radius]
        mulsd   xmm0, [rip + radius]
        movsd   [rsp + 8], xmm0         # pi r^2
        movsd   xmm0, [rip + width]
        mulsd   xmm0, [rip + thick]
        movsd   [rsp + 16], xmm0        # width times thickness

        xor     ebx, ebx
.Lwire:
        movsd   xmm0, [rip + rho_copper]
        movsd   xmm1, [rip + one]       # 1 m for the wires
        cmp     ebx, 2
        jne     1f
        movsd   xmm1, [rip + length01]  # 10 cm for the trace
1:      movsd   xmm2, [rsp + rbx*8]
        call    conductor
        mulsd   xmm0, [rip + thousand]
        lea     rax, [rip + names]
        mov     rsi, [rax + rbx*8]
        lea     rdi, [rip + fmt_wire]
        mov     eax, 1
        call    printf@PLT
        inc     ebx
        cmp     ebx, 3
        jne     .Lwire

        xor     eax, eax
        add     rsp, 32
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
