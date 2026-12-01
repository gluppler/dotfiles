# VTCR — Virtualization Translation Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-vtcr.html)

The control register for stage 2 of the Non-secure PL1&0 translation regime.

> This stage of translation always uses the Long-descriptor translation table format.

### Configuration

AArch32 System register VTCR bits [31:0] are architecturally mapped to AArch64 System register [VTCR_EL2[31:0]](AArch64-vtcr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to VTCR are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

VTCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | RES1 |
| `[30:29]` | RES0 |
| `[28]` | HWU62 |
| `[27]` | HWU61 |
| `[26]` | HWU60 |
| `[25]` | HWU59 |
| `[24:14]` | RES0 |
| `[13:12]` | SH0 |
| `[11:10]` | ORGN0 |
| `[9:8]` | IRGN0 |
| `[7:6]` | SL0 |
| `[5]` | RES0 |
| `[4]` | S |
| `[3:0]` | T0SZ |

#### Bit [31]

Reserved, **RES1**.

#### Bits [30:29]

Reserved, **RES0**.

#### HWU62, bit [28] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[62] of the stage 2 translation table Block or Page entry.

| HWU62 | Meaning |
| --- | --- |
| 0b0 | Bit[62] of each stage 2 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[62] of each stage 2 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU61, bit [27] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[61] of the stage 2 translation table Block or Page entry.

| HWU61 | Meaning |
| --- | --- |
| 0b0 | Bit[61] of each stage 2 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[61] of each stage 2 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU60, bit [26] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[60] of the stage 2 translation table Block or Page entry.

| HWU60 | Meaning |
| --- | --- |
| 0b0 | Bit[60] of each stage 2 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[60] of each stage 2 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU59, bit [25] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[59] of the stage 2 translation table Block or Page entry.

| HWU59 | Meaning |
| --- | --- |
| 0b0 | Bit[59] of each stage 2 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[59] of each stage 2 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [24:14]

Reserved, **RES0**.

#### SH0, bits [13:12]

Shareability attribute for memory associated with translation table walks using [VTTBR](AArch32-vttbr.md).

| SH0 | Meaning |
| --- | --- |
| 0b00 | Non-shareable. |
| 0b10 | Outer Shareable. |
| 0b11 | Inner Shareable. |

Other values are reserved. The effect of programming this field to a Reserved value is that behavior is **CONSTRAINED UNPREDICTABLE**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ORGN0, bits [11:10]

Outer Cacheability attribute for memory associated with translation table walks using [VTTBR](AArch32-vttbr.md).

| ORGN0 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Outer Non-cacheable. |
| 0b01 | Normal memory, Outer Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Outer Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Outer Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### IRGN0, bits [9:8]

Inner Cacheability attribute for memory associated with translation table walks using [VTTBR](AArch32-vttbr.md).

| IRGN0 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Inner Non-cacheable. |
| 0b01 | Normal memory, Inner Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Inner Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Inner Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### SL0, bits [7:6]

Starting level for translation table walks using [VTTBR](AArch32-vttbr.md).

| SL0 | Meaning |
| --- | --- |
| 0b00 | Start at level 2 |
| 0b01 | Start at level 1 |

All other values are reserved. If this field is programmed to a reserved value, or to a value that is not consistent with the programming of T0SZ, then a stage 2 level 1 Translation fault is generated.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [5]

Reserved, **RES0**.

#### S, bit [4]

Sign extension bit. This bit must be programmed to the value of T0SZ[3]. If it is not, then the stage 2 T0SZ value is treated as an **UNKNOWN** value

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### T0SZ, bits [3:0]

The size offset of the memory region addressed by [VTTBR](AArch32-vttbr.md). The region size is 2<sup>(32-T0SZ)</sup> bytes.

This field holds a four-bit signed integer value, meaning it supports values from -8 to 7.

> This is different from the other translation control registers, where TnSZ holds a three-bit unsigned integer, supporting values from 0 to 7.

If this field is programmed to a value that is not consistent with the programming of SL0 then a stage 2 level 1 Translation fault is generated.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0010, CRm = 0b0001, opc2 = 0b010)`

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
    R(t) = VTCR();
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        R(t) = VTCR();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0010, CRm = 0b0001, opc2 = 0b010)`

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
    VTCR() = R(t);
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        VTCR() = R(t);
    end;
end;
```
