# DRPS — Debug restore PE state

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/drps.html)

This instruction restores *PSTATE* from the SPSR.

The SPSR is checked for the current Exception level for an illegal return event. See *Illegal exception returns from AArch64 state*.

This instruction is **UNDEFINED** in Non-debug state.

This instruction is **UNDEFINED** at EL0.

For more information on the operation of `DRPS`, see *DRPS*.

| 31..29 | 28..26 | 25 | 24..21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 1 | 0101 (opc) | 11111 (op2) | 000000 (op3) | 11111 (Rn) | 00000 (op4) |

#### Encoding

```asm
DRPS
```

#### Decode

```asl
// Empty.
```

## Operation

```asl
if !Halted() || PSTATE.EL == EL0 then Undefined(); end;
DRPSInstruction();
```
