# ERET — Exception return

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/eret.html)

This instruction restores *PSTATE* from the SPSR, and branches to the address held in the ELR.

The SPSR is checked for the current Exception level for an illegal return event. See *Illegal exception returns from AArch64 state*.

`ERET` is **UNDEFINED** at EL0.

| 31..29 | 28..26 | 25 | 24..21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 1 | 0100 (opc) | 11111 (op2) | 0000 | 0 (A) | 0 (M) | 11111 (Rn) | 00000 (op4) |

#### Encoding

```asm
ERET
```

#### Decode

```asl
let pac : boolean = FALSE;
let use_key_a : boolean = TRUE;
```

## Operation

```asl
if PSTATE.EL == EL0 then Undefined(); end;
AArch64_CheckForERetTrap(pac, use_key_a);
let target : bits(64) = ELR_ELx();

AArch64_ExceptionReturn(target, SPSR_ELx());
```
