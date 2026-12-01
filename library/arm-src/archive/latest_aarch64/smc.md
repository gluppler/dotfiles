# SMC — Secure monitor call

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/smc.html)

This instruction causes an exception to EL3.

`SMC` is available only for software executing at EL1 or higher. It is **UNDEFINED** at EL0.

If the values of *HCR_EL2*.TSC and SCR_EL3.SMD are both 0, execution of an `SMC` instruction at EL1 or higher generates a Secure Monitor Call exception, recording it in *ESR_ELx*, using the EC syndrome value 0x17, that is taken to EL3.

If the value of *HCR_EL2*.TSC is 1 and EL2 is enabled in the current Security state, execution of an `SMC` instruction at EL1 generates an exception that is taken to EL2, regardless of the value of SCR_EL3.SMD.

If the value of *HCR_EL2*.TSC is 0 and the value of SCR_EL3.SMD is 1, the SMC instruction is **UNDEFINED**.

| 31..29 | 28..26 | 25..24 | 23..21 | 20..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 00 | 000 (opc) | imm16 | 000 (op2) | 11 (LL) |

#### Encoding

```asm
SMC #<imm>
```

#### Decode

```asl
let imm : bits(16) = imm16;
```

## Assembler Symbols

- **`<imm>`**: Is a 16-bit unsigned immediate, in the range 0 to 65535, encoded in the "imm16" field.

## Operation

```asl
if PSTATE.EL == EL0 then Undefined(); end;
AArch64_CheckForSMCUndefOrTrap(imm);
AArch64_CallSecureMonitor(imm);
```
