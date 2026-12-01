# DCZID_EL0 — Data Cache Zero ID Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dczid_el0.html)

Indicates the block size that is written with byte values of 0 by the [DC ZVA](AArch64-dc-zva.md) (Data Cache Zero by Address) System instruction.

If FEAT_MTE is implemented, this register indicates the granularity at which the [DC GVA](AArch64-dc-gva.md) and [DC GZVA](AArch64-dc-gzva.md) instructions write.

If FEAT_MTETC is implemented, this register indicates the granularity at which the [DC GBVA](AArch64-dc-gbva.md) and [DC ZGBVA](AArch64-dc-zgbva.md) instructions write.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DCZID_EL0 are **UNDEFINED**.

### Attributes

DCZID_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:9]` | RES0 |
| `[8:5]` | TBS |
| `[4]` | DZP |
| `[3:0]` | BS |

#### Bits [63:9]

Reserved, **RES0**.

#### TBS, bits [8:5] when FEAT_MTETC is implemented

Log<sub>2</sub> of the block size in words written by a [DC ZGBVA](AArch64-dc-zgbva.md) or [DC GBVA](AArch64-dc-gbva.md) instruction. The maximum size supported is 2KB, indicated by value `0b1001`.

The minimum supported size is 16B (1 Allocation tag) indicated by the value `0b0010`.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### DZP, bit [4]

Data Zero Prohibited. This field indicates whether use of [DC ZVA](AArch64-dc-zva.md) instructions is permitted or prohibited.

If FEAT_MTE is implemented, this field indicates whether use of the [DC GVA](AArch64-dc-gva.md) and [DC GZVA](AArch64-dc-gzva.md) instructions are permitted or prohibited.

If FEAT_MTETC is implemented, this field indicates whether use of the [DC GBVA](AArch64-dc-gbva.md) and [DC ZGBVA](AArch64-dc-zgbva.md) instructions are permitted or prohibited.

| DZP | Meaning |
| --- | --- |
| 0b0 | Instructions are permitted. |
| 0b1 | Instructions are prohibited. |

The value read from this field is governed by the current Exception level and the values of the following fields:

- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).TDZ.
- When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} != '11', [SCTLR_EL1](AArch64-sctlr_el1.md).DZE.
- When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} == '11', [SCTLR_EL2](AArch64-sctlr_el2.md).DZE.

#### BS, bits [3:0]

Log<sub>2</sub> of the block size in words written by a [DC ZVA](AArch64-dc-zva.md) instruction. The maximum size supported is 2KB, indicated by value `0b1001`.

If FEAT_MTE2 is implemented, then this field determines the block size written by a [DC GVA](AArch64-dc-gva.md) or [DC GZVA](AArch64-dc-gzva.md) instruction and the minimum size supported is 16 bytes, indicated by value `0b0010`.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, DCZID_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0000, CRm = 0b0000, op2 = 0b111)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    UnimplementedIDRegister();
elsif EffectivelyAtEL0NotInHost() then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().DCZID_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = DCZID_EL0();
    end;
elsif EffectivelyAtEL0InHost() then
    X{64}(t) = DCZID_EL0();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().DCZID_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = DCZID_EL0();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = DCZID_EL0();
elsif PSTATE.EL == EL3 then
    X{64}(t) = DCZID_EL0();
end;
```
