# SVC — Supervisor call

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/svc.html)

This instruction causes an exception to be taken to EL1.

On executing an `SVC` instruction, the PE records the exception as a Supervisor Call exception in *ESR_ELx*, using the EC syndrome value 0x15, and the value of the immediate argument.

| 31..29 | 28..26 | 25..24 | 23..21 | 20..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 00 | 000 (opc) | imm16 | 000 (op2) | 01 (LL) |

#### Encoding

```asm
SVC #<imm>
```

#### Decode

```asl
let imm : bits(16) = imm16;
```

## Assembler Symbols

- **`<imm>`**: Is a 16-bit unsigned immediate, in the range 0 to 65535, encoded in the "imm16" field.

## Operation

```asl
AArch64_CheckForSVCTrap(imm);
AArch64_CallSupervisor(imm);
```
