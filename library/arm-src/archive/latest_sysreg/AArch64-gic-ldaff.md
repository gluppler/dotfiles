# GIC LDAFF — Interrupt Set Target in the Logical Interrupt Domain

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gic-ldaff.html)

Sets the routing mode and target PE for the specified INTID in the Logical Interrupt Domain.

### Configuration

This instruction is present only when FEAT_GCIE is implemented, FEAT_AA64 is implemented, and EL3 is implemented. Otherwise, direct accesses to GIC LDAFF are **UNDEFINED**.

### Attributes

GIC LDAFF is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:32]` | IAFFID |
| `[31:29]` | TYPE |
| `[28]` | IRM |
| `[27:24]` | RES0 |
| `[23:0]` | ID |

#### Bits [63:48]

Reserved, **RES0**.

#### IAFFID, bits [47:32]

The interrupt Affinity value.

The IRS may support fewer than 16 bits of IAFFID. Unimplemented upper bits are treated as **RES0** by the IRS.

When IRM is 1, this field provides an IMPDEF hint to 1ofN selection algorithm. A value of 0 means that no hint is provided.

#### TYPE, bits [31:29]

Type of the interrupt

| TYPE | Meaning |
| --- | --- |
| 0b010 | LPI |
| 0b011 | SPI |

All other values are reserved.

#### IRM, bit [28]

Controls how the interrupt is routed.

If the GIC IRS does not support 1ofN distribution of the specified interrupt Type, this configuration is treated as **RES0**.

| IRM | Meaning |
| --- | --- |
| 0b0 | Targeted |
| 0b1 | 1ofN |

#### Bits [27:24]

Reserved, **RES0**.

#### ID, bits [23:0]

The ID of the interrupt.

ID and TYPE together form an INTID.

The number of ID bits implemented is reported in [ICC_IDR0_EL1](AArch64-icc_idr0_el1.md).ID_BITS. Unimplemented upper bits are **RES0**.

## Executing GIC LDAFF

When executed at EL3, if SCR_EL3.{NS, NSE} select a reserved value, the behavior is **CONSTRAINED UNPREDICTABLE** with the permitted options:

- SCR_EL3.{NS, NSE} is treated as having an **UNKNOWN** value.
- The instruction is treated as a NOP.

This instruction has no effect if the INTID is unreachable

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
GIC LDAFF{, <Xt>}
```

Encoding: `(op0 = 0b01, op1 = 0b110, CRn = 0b1100, CRm = 0b0001, op2 = 0b011)`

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
    AArch64_GIC(X{64}(t), GICInstrDomain_LD, GICInstr_AFF);
end;
```
