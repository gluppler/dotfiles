# TTBCR2 — Translation Table Base Control Register 2

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ttbcr2.html)

The second control register for stage 1 of the PL1&0 translation regime.

If FEAT_AA32HPD is not implemented then this register is not implemented and its encoding is **UNDEFINED**. Otherwise:

- When the value of [TTBCR](AArch32-ttbcr.md).{EAE, T2E} is not {1, 1} the contents of TTBCR2 are treated as zero for all purposes other than reading or writing the register.
- When the value of [TTBCR](AArch32-ttbcr.md).{EAE, T2E} is {1, 1} TTBCR2 is used with [TTBCR](AArch32-ttbcr.md).

### Configuration

This register is banked between TTBCR2 and TTBCR2_S and TTBCR2_NS.

AArch32 System register TTBCR2 bits [31:0] are architecturally mapped to AArch64 System register [TCR_EL1[63:32]](AArch64-tcr_el1.md).

This register is present only when FEAT_AA32EL1 is implemented and FEAT_AA32HPD is implemented. Otherwise, direct accesses to TTBCR2 are **UNDEFINED**.

### Attributes

TTBCR2 is a 32-bit register.

This register has the following instances:

- TTBCR2, when EL3 is not implemented or FEAT_AA64 is implemented.
- TTBCR2_S, when FEAT_AA32EL3 is implemented.
- TTBCR2_NS, when FEAT_AA32EL3 is implemented.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:19]` | RES0 |
| `[18]` | HWU162 |
| `[17]` | HWU161 |
| `[16]` | HWU160 |
| `[15]` | HWU159 |
| `[14]` | HWU062 |
| `[13]` | HWU061 |
| `[12]` | HWU060 |
| `[11]` | HWU059 |
| `[10]` | HPD1 |
| `[9]` | HPD0 |
| `[8:0]` | RES0 |

#### Bits [31:19]

Reserved, **RES0**.

#### HWU162, bit [18] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[62] of the stage 1 translation table Block or Page entry for translations using [TTBR1](AArch32-ttbr1.md).

| HWU162 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR1](AArch32-ttbr1.md), bit[62] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR1](AArch32-ttbr1.md), bit[62] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TTBCR2.HPD1 is 1. |

The Effective value of this field is 0 if the value of TTBCR2.HPD1 is 0 or the value of [TTBCR](AArch32-ttbcr.md).T2E is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU161, bit [17] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[61] of the stage 1 translation table Block or Page entry for translations using [TTBR1](AArch32-ttbr1.md).

| HWU161 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR1](AArch32-ttbr1.md), bit[61] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR1](AArch32-ttbr1.md), bit[61] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TTBCR2.HPD1 is 1. |

The Effective value of this field is 0 if the value of TTBCR2.HPD1 is 0 or the value of [TTBCR](AArch32-ttbcr.md).T2E is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU160, bit [16] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[60] of the stage 1 translation table Block or Page entry for translations using [TTBR1](AArch32-ttbr1.md).

| HWU160 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR1](AArch32-ttbr1.md), bit[60] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR1](AArch32-ttbr1.md), bit[60] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TTBCR2.HPD1 is 1. |

The Effective value of this field is 0 if the value of TTBCR2.HPD1 is 0 or the value of [TTBCR](AArch32-ttbcr.md).T2E is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU159, bit [15] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[59] of the stage 1 translation table Block or Page entry for translations using [TTBR1](AArch32-ttbr1.md).

| HWU159 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR1](AArch32-ttbr1.md), bit[59] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR1](AArch32-ttbr1.md), bit[59] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TTBCR2.HPD1 is 1. |

The Effective value of this field is 0 if the value of TTBCR2.HPD1 is 0 or the value of [TTBCR](AArch32-ttbcr.md).T2E is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU062, bit [14] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[62] of the stage 1 translation table Block or Page entry for translations using [TTBR0](AArch32-ttbr0.md).

| HWU062 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR0](AArch32-ttbr0.md), bit[62] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR0](AArch32-ttbr0.md), bit[62] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TTBCR2.HPD0 is 1. |

The Effective value of this field is 0 if the value of TTBCR2.HPD0 is 0 or the value of [TTBCR](AArch32-ttbcr.md).T2E is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU061, bit [13] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[61] of the stage 1 translation table Block or Page entry for translations using [TTBR0](AArch32-ttbr0.md).

| HWU061 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR0](AArch32-ttbr0.md), bit[61] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR0](AArch32-ttbr0.md), bit[61] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TTBCR2.HPD0 is 1. |

The Effective value of this field is 0 if the value of TTBCR2.HPD0 is 0 or the value of [TTBCR](AArch32-ttbcr.md).T2E is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU060, bit [12] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[60] of the stage 1 translation table Block or Page entry for translations using [TTBR0](AArch32-ttbr0.md).

| HWU060 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR0](AArch32-ttbr0.md), bit[60] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR0](AArch32-ttbr0.md), bit[60] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TTBCR2.HPD0 is 1. |

The Effective value of this field is 0 if the value of TTBCR2.HPD0 is 0 or the value of [TTBCR](AArch32-ttbcr.md).T2E is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU059, bit [11] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[59] of the stage 1 translation table Block or Page entry for translations using [TTBR0](AArch32-ttbr0.md).

| HWU059 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR0](AArch32-ttbr0.md), bit[59] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR0](AArch32-ttbr0.md), bit[59] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TTBCR2.HPD0 is 1. |

The Effective value of this field is 0 if the value of TTBCR2.HPD0 is 0 or the value of [TTBCR](AArch32-ttbcr.md).T2E is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HPD1, bit [10]

Hierarchical Permission Disables. This affects the hierarchical control bits, APTable, XNTable, and PXNTable, in the translation tables pointed to by [TTBR1](AArch32-ttbr1.md).

| HPD1 | Meaning |
| --- | --- |
| 0b0 | Hierarchical permissions are enabled. |
| 0b1 | Hierarchical permissions are disabled if [TTBCR](AArch32-ttbcr.md).T2E == 1. |

When disabled, the permissions are treated as if the bits are 0.

The Effective value of this field is 0 if the value of [TTBCR](AArch32-ttbcr.md).T2E is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### HPD0, bit [9]

Hierarchical Permission Disables. This affects the hierarchical control bits, APTable, XNTable, and PXNTable, in the translation tables pointed to by [TTBR0](AArch32-ttbr0.md).

| HPD0 | Meaning |
| --- | --- |
| 0b0 | Hierarchical permissions are enabled. |
| 0b1 | Hierarchical permissions are disabled if [TTBCR](AArch32-ttbcr.md).T2E ==1. |

When disabled, the permissions are treated is as if the bits are 0.

The Effective value of this field is 0 if the value of [TTBCR](AArch32-ttbcr.md).T2E is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [8:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0010, CRm = 0b0000, opc2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA32HPD)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T2 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T2 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TRVM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TRVM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        R(t) = TTBCR2_NS();
    else
        R(t) = TTBCR2();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        R(t) = TTBCR2_NS();
    else
        R(t) = TTBCR2();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        R(t) = TTBCR2_S();
    else
        R(t) = TTBCR2_NS();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0010, CRm = 0b0000, opc2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA32HPD)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T2 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T2 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TVM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TVM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
        TTBCR2_NS() = R(t);
    else
        TTBCR2() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && ELUsingAArch32(EL3) then
        TTBCR2_NS() = R(t);
    else
        TTBCR2() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' && CP15SDISABLE == HIGH then
        Undefined();
    elsif SCR().NS == '0' && CP15SDISABLE2 == HIGH then
        Undefined();
    else
        if SCR().NS == '0' then
            TTBCR2_S() = R(t);
        else
            TTBCR2_NS() = R(t);
        end;
    end;
end;
```
