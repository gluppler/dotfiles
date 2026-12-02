# HTCR — Hyp Translation Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-htcr.html)

The control register for stage 1 of the EL2 translation regime.

> This stage of translation always uses the Long-descriptor translation table format.

### Configuration

AArch32 System register HTCR bits [31:0] are architecturally mapped to AArch64 System register [TCR_EL2[31:0]](AArch64-tcr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to HTCR are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

HTCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | RES1 |
| `[30]` | IMPLEMENTATION DEFINED |
| `[29]` | RES0 |
| `[28]` | HWU62 |
| `[27]` | HWU61 |
| `[26]` | HWU60 |
| `[25]` | HWU59 |
| `[24]` | HPD |
| `[23]` | RES1 |
| `[22:14]` | RES0 |
| `[13:12]` | SH0 |
| `[11:10]` | ORGN0 |
| `[9:8]` | IRGN0 |
| `[7:3]` | RES0 |
| `[2:0]` | T0SZ |

#### Bit [31]

Reserved, **RES1**.

#### IMPLEMENTATION DEFINED, bit [30]

**IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [29]

Reserved, **RES0**.

#### HWU62, bit [28] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[62] of the stage 1 translation table Block or Page entry.

| HWU62 | Meaning |
| --- | --- |
| 0b0 | Bit[62] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[62] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of HTCR.HPD is 1. |

The Effective value of this field is 0 if the value of HTCR.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU61, bit [27] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[61] of the stage 1 translation table Block or Page entry.

| HWU61 | Meaning |
| --- | --- |
| 0b0 | Bit[61] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[61] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of HTCR.HPD is 1. |

The Effective value of this field is 0 if the value of HTCR.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU60, bit [26] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[60] of the stage 1 translation table Block or Page entry.

| HWU60 | Meaning |
| --- | --- |
| 0b0 | Bit[60] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[60] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of HTCR.HPD is 1. |

The Effective value of this field is 0 if the value of HTCR.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU59, bit [25] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[59] of the stage 1 translation table Block or Page entry.

| HWU59 | Meaning |
| --- | --- |
| 0b0 | Bit[59] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[59] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of HTCR.HPD is 1. |

The Effective value of this field is 0 if the value of HTCR.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HPD, bit [24] when FEAT_AA32HPD is implemented

Hierarchical Permission Disables. This affects the hierarchical control bits, APTable, XNTable, and PXNTable, in the PL2 translation regime.

| HPD | Meaning |
| --- | --- |
| 0b0 | Hierarchical permissions are enabled. |
| 0b1 | Hierarchical permissions are disabled. |

When disabled, the permissions are treated as if the bits are zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [23]

Reserved, **RES1**.

#### Bits [22:14]

Reserved, **RES0**.

#### SH0, bits [13:12]

Shareability attribute for memory associated with translation table walks using [HTTBR](AArch32-httbr.md).

| SH0 | Meaning |
| --- | --- |
| 0b00 | Non-shareable. |
| 0b10 | Outer Shareable. |
| 0b11 | Inner Shareable. |

Other values are reserved. The effect of programming this field to a Reserved value is that behavior is **CONSTRAINED UNPREDICTABLE**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ORGN0, bits [11:10]

Outer Cacheability attribute for memory associated with translation table walks using [HTTBR](AArch32-httbr.md).

| ORGN0 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Outer Non-cacheable. |
| 0b01 | Normal memory, Outer Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Outer Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Outer Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### IRGN0, bits [9:8]

Inner Cacheability attribute for memory associated with translation table walks using [HTTBR](AArch32-httbr.md).

| IRGN0 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Inner Non-cacheable. |
| 0b01 | Normal memory, Inner Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Inner Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Inner Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [7:3]

Reserved, **RES0**.

#### T0SZ, bits [2:0]

The size offset of the memory region addressed by [HTTBR](AArch32-httbr.md). The region size is 2<sup>(32-T0SZ)</sup> bytes.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0010, CRm = 0b0000, opc2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T2 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T2 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = HTCR();
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        R(t) = HTCR();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0010, CRm = 0b0000, opc2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T2 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T2 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    HTCR() = R(t);
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        HTCR() = R(t);
    end;
end;
```
