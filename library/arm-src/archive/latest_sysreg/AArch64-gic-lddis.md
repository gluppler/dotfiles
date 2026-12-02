# GIC LDDIS — Interrupt Disable in the Logical Interrupt Domain

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gic-lddis.html)

Disables the specified INTID in the Logical Interrupt Domain.

### Configuration

This instruction is present only when FEAT_GCIE is implemented, FEAT_AA64 is implemented, and EL3 is implemented. Otherwise, direct accesses to GIC LDDIS are **UNDEFINED**.

### Attributes

GIC LDDIS is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:29]` | TYPE |
| `[28:24]` | RES0 |
| `[23:0]` | ID |

#### Bits [63:32]

Reserved, **RES0**.

#### TYPE, bits [31:29]

Type of the interrupt

| TYPE | Meaning |
| --- | --- |
| 0b010 | LPI |
| 0b011 | SPI |

All other values are reserved.

#### Bits [28:24]

Reserved, **RES0**.

#### ID, bits [23:0]

The ID of the interrupt.

ID and TYPE together form an INTID.

The number of ID bits implemented is reported in ICC_IDR0_EL1.ID_BITS. Unimplemented upper bits are **RES0**.

## Executing GIC LDDIS

When executed at EL3, if SCR_EL3.{NS, NSE} select a reserved value, the behavior is **CONSTRAINED UNPREDICTABLE** with the permitted options:

- SCR_EL3.{NS, NSE} is treated as having an **UNKNOWN** value.
- The instruction is treated as a NOP.

This instruction has no effect if the INTID is unreachable.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
GIC LDDIS{, <Xt>}
```

Encoding: `(op0 = 0b01, op1 = 0b110, CRn = 0b1100, CRm = 0b0001, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64) && HaveEL(EL3)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    AArch64_GIC(X{64}(t), GICInstrDomain_LD, GICInstr_DIS);
end;
```
