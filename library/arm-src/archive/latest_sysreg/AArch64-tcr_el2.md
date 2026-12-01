# TCR_EL2 — Translation Control Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tcr_el2.html)

The control register for stage 1 of the EL2, or EL2&0, translation regime:

- When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is not 1, this register controls stage 1 of the EL2 translation regime, that supports a single VA range, translated using [TTBR0_EL2](AArch64-ttbr0_el2.md).
- When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, this register controls stage 1 of the EL2&0 translation regime, that supports both:
  - A lower VA range, translated using [TTBR0_EL2](AArch64-ttbr0_el2.md).
  - A higher VA range, translated using [TTBR1_EL2](AArch64-ttbr1_el2.md).

### Configuration

AArch64 System register TCR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [HTCR[31:0]](AArch32-htcr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to TCR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

TCR_EL2 is a 64-bit register.

## Field descriptions

### E2H0 variant when EffectiveHCR_EL2_E2H() == '0':

| Bits | Field |
| --- | --- |
| `[63:34]` | RES0 |
| `[33]` | MTX |
| `[32]` | DS |
| `[31]` | RES1 |
| `[30]` | TCMA |
| `[29]` | TBID |
| `[28]` | HWU62 |
| `[27]` | HWU61 |
| `[26]` | HWU60 |
| `[25]` | HWU59 |
| `[24]` | HPD |
| `[23]` | RES1 |
| `[22]` | HD |
| `[21]` | HA |
| `[20]` | TBI |
| `[19]` | RES0 |
| `[18:16]` | PS |
| `[15:14]` | TG0 |
| `[13:12]` | SH0 |
| `[11:10]` | ORGN0 |
| `[9:8]` | IRGN0 |
| `[7:6]` | RES0 |
| `[5:0]` | T0SZ |

Any of the bits in TCR_EL2 are permitted to be cached in a TLB.

#### Bits [63:34]

Reserved, **RES0**.

#### MTX, bit [33] when FEAT_MTE_NO_ADDRESS_TAGS is implemented or FEAT_MTE_CANONICAL_TAGS is implemented

Extended memory tag checking.

This field controls address generation and Canonical tagging when EL2 is using AArch64 where the data address would be translated by tables pointed to by [TTBR0_EL2](AArch64-ttbr0_el2.md).

This control has an effect regardless of whether stage 1 of the EL2 translation regime is enabled or not.

| MTX | Meaning |
| --- | --- |
| 0b0 | Canonical tagging is disabled.<br>This control has no effect on address generation. |
| 0b1 | Canonical tagging is enabled.<br>Bits[59:56] of a 64-bit VA hold a Logical Address Tag, and all of the following apply:<br>• Bits[59:56] are treated as `0b0000` when checking if the address is out of range.<br>• If FEAT_PAuth is implemented, bits[59:56] are not part of the PAC field.<br>• A Canonical Tag Check operation is performed on Tag Checked memory accesses to a Canonically Tagged memory location. |

For more information see Logical address tagging and Memory region tagging types.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DS, bit [32] (E2H0 variant) when FEAT_LPA2 is implemented

This field affects:

- Whether a 52-bit output address can be described by the translation tables of the 4KB or 16KB translation granules.
- The minimum value of TCR_EL2.T0SZ.
- How and where shareability for Block and Page descriptors are encoded.

| DS | Meaning |
| --- | --- |
| 0b0 | Bits[49:48] of translation descriptors are **RES0**.<br>Bits[9:8] in Block and Page descriptors encode shareability information in the SH[1:0] field. Bits[9:8] in table descriptors are ignored by hardware.<br>The minimum value of TCR_EL2.T0SZ is 16. Any memory access using a smaller value generates a stage 1 level 0 translation table fault.<br>Output address[51:48] is `0b0000`. |
| 0b1 | Bits[49:48] of translation descriptors hold output address[49:48].<br>Bits[9:8] of Translation table descriptors hold output address[51:50].<br>The shareability information of Block and Page descriptors for cacheable locations is determined by TCR_EL2.SH0.<br>The minimum value of TCR_EL2.T0SZ is 12. Any memory access using a smaller value generates a stage 1 level 0 translation table fault.<br>All calculations of the stage 1 base address are modified for tables of fewer than 8 entries so that the table is aligned to 64 bytes.<br>Bits[5:2] of [TTBR0_EL2](AArch64-ttbr0_el2.md) are used to hold bits[51:48] of the output address in all cases.<br>As FEAT_LVA must be implemented if Effective value of TCR_EL2.DS is 1, the minimum value of the TCR_EL2.T0SZ field is 12, as determined by that extension.<br>For the TLBI Range instructions affecting VA, the format of the argument is changed so that bits[36:0] hold BaseADDR[52:16]. For the 4KB translation granule, bits[15:12] of BaseADDR are treated as `0b0000`. For the 16KB translation granule, bits[15:14] of BaseADDR are treated as `0b00`.<br>This forces alignment of the ranges used by the TLBI range instructions. |

This field is **RES0** for a 64KB translation granule.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

The Effective value of this bit is 0.

Access to this field is ****RES0****.

#### Bit [31]

Reserved, **RES1**.

#### TCMA, bit [30] when FEAT_MTE2 is implemented

Controls the generation of Unchecked accesses at EL2 when address [59:56] = `0b0000`.

| TCMA | Meaning |
| --- | --- |
| 0b0 | This control has no effect on the generation of Unchecked accesses. |
| 0b1 | All accesses are Unchecked. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TBID, bit [29] when FEAT_PAuth is implemented

Controls the use of the top byte of instruction addresses for address matching.

For the purpose of this field, all cache maintenance and address translation instructions that perform address translation are treated as data accesses.

For more information, see 'Address tagging'.

| TBID | Meaning |
| --- | --- |
| 0b0 | TCR_EL2.TBI applies to Instruction and Data accesses. |
| 0b1 | TCR_EL2.TBI applies to Data accesses only. |

This affects addresses where the address would be translated by tables pointed to by [TTBR0_EL2](AArch64-ttbr0_el2.md). It has an effect whether the EL2 translation regime is enabled or not.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU62, bit [28] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[62] of the stage 1 translation table Block or Page entry.

| HWU62 | Meaning |
| --- | --- |
| 0b0 | Bit[62] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[62] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU61, bit [27] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[61] of the stage 1 translation table Block or Page entry.

| HWU61 | Meaning |
| --- | --- |
| 0b0 | Bit[61] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[61] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU60, bit [26] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[60] of the stage 1 translation table Block or Page entry.

| HWU60 | Meaning |
| --- | --- |
| 0b0 | Bit[60] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[60] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HWU59, bit [25] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[59] of the stage 1 translation table Block or Page entry.

| HWU59 | Meaning |
| --- | --- |
| 0b0 | Bit[59] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | Bit[59] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HPD, bit [24] when FEAT_HPDS is implemented

Hierarchical Permission Disables. This affects the hierarchical control bits, APTable, PXNTable, and UXNTable, except NSTable, in the translation tables pointed to by [TTBR0_EL2](AArch64-ttbr0_el2.md).

| HPD | Meaning |
| --- | --- |
| 0b0 | Hierarchical permissions are enabled. |
| 0b1 | Hierarchical permissions are disabled.<br>In this case, bit[61] (APTable[0]) and bit[59] (PXNTable) of the next level descriptor attributes are required to be ignored by the PE and are no longer reserved, allowing them to be used by software. |

When disabled, the permissions are treated as if the bits are zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [23]

Reserved, **RES1**.

#### HD, bit [22] (E2H0 variant) when FEAT_HAFDBS is implemented

Hardware management of dirty state in stage 1 translations from EL2.

| HD | Meaning |
| --- | --- |
| 0b0 | Stage 1 hardware management of dirty state disabled. |
| 0b1 | Stage 1 hardware management of dirty state enabled. |

When the Effective value of TCR_EL2.HA is 0, this field behaves as 0 for all purposes other than a direct read of the value of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HA, bit [21] (E2H0 variant) when FEAT_HAF is implemented

Hardware Access flag update in stage 1 translations from EL2.

| HA | Meaning |
| --- | --- |
| 0b0 | Stage 1 Access flag update disabled. |
| 0b1 | Stage 1 Access flag update enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TBI, bit [20]

Top Byte Ignored. Indicates whether the top byte of an address is used for address match for the [TTBR0_EL2](AArch64-ttbr0_el2.md) region, or ignored and used for tagged addresses.

For more information, see 'Address tagging'.

| TBI | Meaning |
| --- | --- |
| 0b0 | Top Byte used in the address calculation. |
| 0b1 | Top Byte ignored in the address calculation. |

This affects addresses generated at EL2 using AArch64 where the address would be translated by tables pointed to by [TTBR0_EL2](AArch64-ttbr0_el2.md). It has an effect whether the EL2 translation regime is enabled or not.

If FEAT_PAuth is implemented and TCR_EL2.TBID is 1, then this field only applies to Data accesses.

If the value of TBI is 1, then bits[63:56] of that target address are also set to 0 before the address is stored in the PC, in the following cases:

- A branch or procedure return within EL2.
- An exception taken to EL2.
- An exception return to EL2.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [19]

Reserved, **RES0**.

#### PS, bits [18:16]

Physical Address Size.

| PS | Meaning |
| --- | --- |
| 0b000 | 32 bits, 4GB. |
| 0b001 | 36 bits, 64GB. |
| 0b010 | 40 bits, 1TB. |
| 0b011 | 42 bits, 4TB. |
| 0b100 | 44 bits, 16TB. |
| 0b101 | 48 bits, 256TB. |
| 0b110 | 52 bits, 4PB. |

The following table captures the output address size represented by the value `0b110`:

| ID_AA64MMFR0_EL1.PARange | Translation Granule | DS<sup>1</sup> | Represented OA size |
| --- | --- | --- | --- |
| `0b0101` | Any | Any | 48 bits, 256TB |
| `0b011x` | 4KB or 16KB | 0 | 48 bits, 256TB |
| `0b011x` | 4KB or 16KB | 1 | 52 bits, 4PB |
| `0b011x` | 64KB | N/A | 52 bits, 4PB |

<sup>1</sup> This column represents the value of [TCR_EL2](AArch64-tcr_el2.md).DS.

The output address size represented by the value `0b111` is the OA size represented by `0b110`.

If 52-bit PA is supported, and the translation table descriptors cannot express an OA larger than 48-bits, then bits[51:48] of every translation table base address are treated as `0b0000` for the stage of translation controlled by TCR_EL2.

If 56-bit PA is supported, and the translation table descriptors cannot express an OA larger than 52-bits, then bits[55:52] of every translation table base address are treated as `0b0000` for the stage of translation controlled by TCR_EL2.

If the output address size represented by this field is larger than the supported PA size expressed in [ID_AA64MMFR0_EL1](AArch64-id_aa64mmfr0_el1.md).PARange, then the output address size is treated as being the same as the supported PA size. Arm strongly recommends that software avoids configuring this field to a value representing an output address size larger than the supported PA size.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### TG0, bits [15:14]

Granule size for the [TTBR0_EL2](AArch64-ttbr0_el2.md).

| TG0 | Meaning |
| --- | --- |
| 0b00 | 4KB. |
| 0b01 | 64KB. |
| 0b10 | 16KB. |

Other values are reserved.

If the value is programmed to either a reserved value or a size that has not been implemented, then the hardware will treat the field as if it has been programmed to an **IMPLEMENTATION DEFINED** choice of the sizes that has been implemented for all purposes other than the value read back from this register.

It is **IMPLEMENTATION DEFINED** whether the value read back is the value programmed or the value that corresponds to the size chosen.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### SH0, bits [13:12]

Shareability attribute for memory associated with translation table walks using [TTBR0_EL2](AArch64-ttbr0_el2.md).

| SH0 | Meaning |
| --- | --- |
| 0b00 | Non-shareable. |
| 0b10 | Outer Shareable. |
| 0b11 | Inner Shareable. |

Other values are reserved. The effect of programming this field to a Reserved value is that behavior is **CONSTRAINED UNPREDICTABLE**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ORGN0, bits [11:10]

Outer Cacheability attribute for memory associated with translation table walks using [TTBR0_EL2](AArch64-ttbr0_el2.md).

| ORGN0 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Outer Non-cacheable. |
| 0b01 | Normal memory, Outer Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Outer Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Outer Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### IRGN0, bits [9:8]

Inner Cacheability attribute for memory associated with translation table walks using [TTBR0_EL2](AArch64-ttbr0_el2.md).

| IRGN0 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Inner Non-cacheable. |
| 0b01 | Normal memory, Inner Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Inner Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Inner Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [7:6]

Reserved, **RES0**.

#### T0SZ, bits [5:0]

The size offset of the memory region addressed by [TTBR0_EL2](AArch64-ttbr0_el2.md). The region size is 2<sup>(64-T0SZ)</sup> bytes.

The maximum and minimum possible values for T0SZ depend on the level of translation table and the memory translation granule size, as described in the AArch64 Virtual Memory System Architecture chapter. It has an effect on computation of PAC whether the EL2 translation regime is enabled or not.

> For the 4KB translation granule, if FEAT_LPA2 is implemented, Effective value of TCR_EL2.DS is 1, and this field is less than 16, the translation table walk begins with a level -1 initial lookup.
>
> For the 16KB translation granule, if FEAT_LPA2 is implemented, Effective value of TCR_EL2.DS is 1, and this field is less than 17, the translation table walk begins with a level 0 initial lookup.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### E2H1 variant when EffectiveHCR_EL2_E2H() == '1':

| Bits | Field |
| --- | --- |
| `[63:62]` | RES0 |
| `[61]` | MTX1 |
| `[60]` | MTX0 |
| `[59]` | DS |
| `[58]` | TCMA1 |
| `[57]` | TCMA0 |
| `[56]` | E0PD1 |
| `[55]` | E0PD0 |
| `[54]` | NFD1 |
| `[53]` | NFD0 |
| `[52]` | TBID1 |
| `[51]` | TBID0 |
| `[50]` | HWU162 |
| `[49]` | HWU161 |
| `[48]` | HWU160 |
| `[47]` | HWU159 |
| `[46]` | HWU062 |
| `[45]` | HWU061 |
| `[44]` | HWU060 |
| `[43]` | HWU059 |
| `[42]` | HPD1 |
| `[41]` | HPD0 |
| `[40]` | HD |
| `[39]` | HA |
| `[38]` | TBI1 |
| `[37]` | TBI0 |
| `[36]` | AS |
| `[35]` | RES0 |
| `[34:32]` | IPS |
| `[31:30]` | TG1 |
| `[29:28]` | SH1 |
| `[27:26]` | ORGN1 |
| `[25:24]` | IRGN1 |
| `[23]` | EPD1 |
| `[22]` | A1 |
| `[21:16]` | T1SZ |
| `[15:14]` | TG0 |
| `[13:12]` | SH0 |
| `[11:10]` | ORGN0 |
| `[9:8]` | IRGN0 |
| `[7]` | EPD0 |
| `[6]` | RES0 |
| `[5:0]` | T0SZ |

Any of the bits in TCR_EL2, other than the EPDx bits when they have the value 1, and the A1 bit are permitted to be cached in a TLB.

#### Bits [63:62]

Reserved, **RES0**.

#### MTX1, bit [61] when FEAT_MTE_NO_ADDRESS_TAGS is implemented or FEAT_MTE_CANONICAL_TAGS is implemented

Extended memory tag checking.

This field controls address generation and Canonical tagging when EL0 and EL2 are using AArch64 where the data address would be translated by tables pointed to by [TTBR1_EL2](AArch64-ttbr1_el2.md).

This control has an effect regardless of whether stage 1 of the EL2&0 translation regime is enabled or not.

| MTX1 | Meaning |
| --- | --- |
| 0b0 | Canonical tagging is disabled.<br>This control has no effect on address generation. |
| 0b1 | Canonical tagging is enabled.<br>Bits[59:56] of a 64-bit VA hold a Logical Address Tag, and all of the following apply:<br>• Bits[59:56] are treated as `0b1111` when checking if the address is out of range.<br>• If FEAT_PAuth is implemented, bits[59:56] are not part of the PAC field.<br>• A Canonical Tag Check operation is performed on Tag Checked memory accesses to a Canonically Tagged memory location. |

For more information see Logical address tagging and Memory region tagging types.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.MTX1 == '1'.

#### Otherwise

Reserved, **RES0**.

#### MTX0, bit [60] when FEAT_MTE_NO_ADDRESS_TAGS is implemented or FEAT_MTE_CANONICAL_TAGS is implemented

Extended memory tag checking.

This field controls address generation and Canonical tagging when EL0 and EL2 are using AArch64 where the data address would be translated by tables pointed to by [TTBR0_EL2](AArch64-ttbr0_el2.md).

This control has an effect regardless of whether stage 1 of the EL2&0 translation regime is enabled or not.

| MTX0 | Meaning |
| --- | --- |
| 0b0 | Canonical tagging is disabled.<br>This control has no effect on address generation. |
| 0b1 | Canonical tagging is enabled.<br>Bits[59:56] of a 64-bit VA hold a Logical Address Tag, and all of the following apply:<br>• Bits[59:56] are treated as `0b0000` when checking if the address is out of range.<br>• If FEAT_PAuth is implemented, bits[59:56] are not part of the PAC field.<br>• A Canonical Tag Check operation is performed on Tag Checked memory accesses to a Canonically Tagged memory location. |

For more information see Logical address tagging and Memory region tagging types.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.MTX0 == '1'.

#### Otherwise

Reserved, **RES0**.

#### DS, bit [59] (E2H1 variant) when FEAT_LPA2 is implemented and (FEAT_D128 is not implemented or TCR2_EL2.D128 == '0')

This field affects:

- Whether a 52-bit output address can be described by the translation tables of the 4KB or 16KB translation granules.
- The minimum value of TCR_EL2.{T0SZ,T1SZ}.
- How and where shareability for Block and Page descriptors are encoded.

| DS | Meaning |
| --- | --- |
| 0b0 | Bits[49:48] of translation descriptors are **RES0**.<br>Bits[9:8] in Block and Page descriptors encode shareability information in the SH[1:0] field. Bits[9:8] in table descriptors are ignored by hardware.<br>The minimum value of the TCR_EL2.{T0SZ, T1SZ} fields is 16. Any memory access using a smaller value generates a stage 1 level 0 translation table fault.<br>Output address[51:48] is `0b0000`. |
| 0b1 | Bits[49:48] of translation descriptors hold output address[49:48].<br>Bits[9:8] of Translation table descriptors hold output address[51:50].<br>The shareability information of Block and Page descriptors for cacheable locations is determined by:<br>• TCR_EL2.SH0 if the VA is an address that is translated using tables pointed to by [TTBR0_EL2](AArch64-ttbr0_el2.md).<br>• TCR_EL2.SH1 if the VA is an address that is translated using tables pointed to by [TTBR1_EL2](AArch64-ttbr1_el2.md).<br>The minimum value of the TCR_EL2.{T0SZ, T1SZ} fields is 12. Any memory access using a smaller value generates a stage 1 level 0 translation table fault.<br>All calculations of the stage 1 base address are modified for tables of fewer than 16 entries so that the table is aligned to 64 bytes.<br>Bits[5:2] of [TTBR0_EL2](AArch64-ttbr0_el2.md) or [TTBR1_EL2](AArch64-ttbr1_el2.md) are used to hold bits[51:48] of the output address in all cases.<br>As FEAT_LVA must be implemented if Effective value of TCR_EL2.DS is 1, the minimum value of the TCR_EL2.{T0SZ, T1SZ} fields is 12, as determined by that extension.<br>For the TLBI Range instructions affecting VA, the format of the argument is changed so that bits[36:0] hold BaseADDR[52:16]. For the 4KB translation granule, bits[15:12] of BaseADDR are treated as `0b0000`. For the 16KB translation granule, bits[15:14] of BaseADDR are treated as `0b00`.<br>This forces alignment of the ranges used by the TLBI range instructions. |

This field is **RES0** for a 64KB translation granule.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.DS == '1'.

#### Otherwise

Reserved, **RES0**, and the Effective value of this bit is 0.

#### TCMA1, bit [58] when FEAT_MTE2 is implemented

Controls the generation of Unchecked accesses at EL2, and at EL0 if [HCR_EL2](AArch64-hcr_el2.md).TGE=1, when address[59:55] = `0b11111`. It has an effect whether the EL2&0 translation regime is enabled or not.

| TCMA1 | Meaning |
| --- | --- |
| 0b0 | This control has no effect on the generation of Unchecked accesses at EL2 or EL0. |
| 0b1 | All accesses are Unchecked. |

> Software may change this control bit on a context switch.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.TCMA1 == '1'.

#### Otherwise

Reserved, **RES0**.

#### TCMA0, bit [57] when FEAT_MTE2 is implemented

Controls the generation of Unchecked accesses at EL2, and at EL0 if [HCR_EL2](AArch64-hcr_el2.md).TGE=1, when address[59:55] = `0b00000`. It has an effect whether the EL2&0 translation regime is enabled or not.

| TCMA0 | Meaning |
| --- | --- |
| 0b0 | This control has no effect on the generation of Unchecked accesses at EL2 or EL0. |
| 0b1 | All accesses are Unchecked. |

> Software may change this control bit on a context switch.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.TCMA0 == '1'.

#### Otherwise

Reserved, **RES0**.

#### E0PD1, bit [56] when FEAT_E0PD is implemented

Faulting control for unprivileged access to any address translated by [TTBR1_EL2](AArch64-ttbr1_el2.md).

| E0PD1 | Meaning |
| --- | --- |
| 0b0 | Unprivileged access to any address translated by [TTBR1_EL2](AArch64-ttbr1_el2.md) will not generate a fault by this mechanism. |
| 0b1 | Unprivileged access to any address translated by [TTBR1_EL2](AArch64-ttbr1_el2.md) will generate a level 0 Translation fault. |

Level 0 Translation faults generated as a result of this field are not counted as TLB misses for performance monitoring. The fault should take the same time to generate, whether the address is present in the TLB or not, to mitigate attacks that use fault timing.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.E0PD1 == '1'.

#### Otherwise

Reserved, **RES0**.

#### E0PD0, bit [55] when FEAT_E0PD is implemented

Faulting control for unprivileged access to any address translated by [TTBR0_EL2](AArch64-ttbr0_el2.md).

| E0PD0 | Meaning |
| --- | --- |
| 0b0 | Unprivileged access to any address translated by [TTBR0_EL2](AArch64-ttbr0_el2.md) will not generate a fault by this mechanism. |
| 0b1 | Unprivileged access to any address translated by [TTBR0_EL2](AArch64-ttbr0_el2.md) will generate a level 0 Translation fault. |

Level 0 Translation faults generated as a result of this field are not counted as TLB misses for performance monitoring. The fault should take the same time to generate, whether the address is present in the TLB or not, to mitigate attacks that use fault timing.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.E0PD0 == '1'.

#### Otherwise

Reserved, **RES0**.

#### NFD1, bit [54] when FEAT_SVE is implemented

Non-Fault translation timing Disable when using [TTBR1_EL2](AArch64-ttbr1_el2.md).

Controls how a TLB miss is reported in response to a non-fault unprivileged access for a virtual address that is translated using [TTBR1_EL2](AArch64-ttbr1_el2.md).

If SVE is implemented, the affected access types include:

- All accesses due to an SVE non-fault contiguous load instruction.
- Accesses due to an SVE first-fault gather load instruction that are not for the First active element. Accesses due to an SVE first-fault contiguous load instruction are not affected.
- Accesses due to prefetch instructions might be affected, but the effect is not architecturally visible.

| NFD1 | Meaning |
| --- | --- |
| 0b0 | Does not affect the handling of a TLB miss on accesses translated using [TTBR1_EL2](AArch64-ttbr1_el2.md). |
| 0b1 | A TLB miss on a virtual address that is translated using [TTBR1_EL2](AArch64-ttbr1_el2.md) due to the specified access types causes the access to fail without taking an exception. The amount of time that the failure takes to be handled should not predictively leak whether it was caused by a TLB miss or a Permission fault, to mitigate attacks that use fault timing. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.NFD1 == '1'.

#### Otherwise

Reserved, **RES0**.

#### NFD0, bit [53] when FEAT_SVE is implemented

Non-Fault translation timing Disable when using [TTBR0_EL2](AArch64-ttbr0_el2.md).

Controls how a TLB miss is reported in response to a non-fault unprivileged access for a virtual address that is translated using [TTBR0_EL2](AArch64-ttbr0_el2.md).

If SVE is implemented, the affected access types include:

- All accesses due to an SVE non-fault contiguous load instruction.
- Accesses due to an SVE first-fault gather load instruction that are not for the First active element. Accesses due to an SVE first-fault contiguous load instruction are not affected.
- Accesses due to prefetch instructions might be affected, but the effect is not architecturally visible.

| NFD0 | Meaning |
| --- | --- |
| 0b0 | Does not affect the handling of a TLB miss on accesses translated using [TTBR0_EL2](AArch64-ttbr0_el2.md). |
| 0b1 | A TLB miss on a virtual address that is translated using [TTBR0_EL2](AArch64-ttbr0_el2.md) due to the specified access types causes the access to fail without taking an exception. The amount of time that the failure takes to be handled should not predictively leak whether it was caused by a TLB miss or a Permission fault, to mitigate attacks that use fault timing. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.NFD0 == '1'.

#### Otherwise

Reserved, **RES0**.

#### TBID1, bit [52] when FEAT_PAuth is implemented

Controls the use of the top byte of instruction addresses for address matching.

For the purpose of this field, all cache maintenance and address translation instructions that perform address translation are treated as data accesses.

For more information, see 'Address tagging'.

| TBID1 | Meaning |
| --- | --- |
| 0b0 | TCR_EL2.TBI1 applies to Instruction and Data accesses. |
| 0b1 | TCR_EL2.TBI1 applies to Data accesses only. |

This affects addresses where the address would be translated by tables pointed to by [TTBR1_EL2](AArch64-ttbr1_el2.md). It has an effect whether the EL2&0 translation regime is enabled or not.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.TBID1 == '1'.

#### Otherwise

Reserved, **RES0**.

#### TBID0, bit [51] when FEAT_PAuth is implemented

Controls the use of the top byte of instruction addresses for address matching.

For more information, see 'Address tagging'.

| TBID0 | Meaning |
| --- | --- |
| 0b0 | TCR_EL2.TBI0 applies to Instruction and Data accesses. |
| 0b1 | TCR_EL2.TBI0 applies to Data accesses only. |

This affects addresses where the address would be translated by tables pointed to by [TTBR0_EL2](AArch64-ttbr0_el2.md). It has an effect whether the EL2&0 translation regime is enabled or not.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.TBID0 == '1'.

#### Otherwise

Reserved, **RES0**.

#### HWU162, bit [50] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[62] of the stage 1 translation table Block or Page entry for translations using [TTBR1_EL2](AArch64-ttbr1_el2.md).

| HWU162 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR1_EL2](AArch64-ttbr1_el2.md), bit[62] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR1_EL2](AArch64-ttbr1_el2.md), bit[62] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD1 is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD1 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HWU162 == '1'.

#### Otherwise

Reserved, **RES0**.

#### HWU161, bit [49] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[61] of the stage 1 translation table Block or Page entry for translations using [TTBR1_EL2](AArch64-ttbr1_el2.md).

| HWU161 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR1_EL2](AArch64-ttbr1_el2.md), bit[61] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR1_EL2](AArch64-ttbr1_el2.md), bit[61] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD1 is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD1 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HWU161 == '1'.

#### Otherwise

Reserved, **RES0**.

#### HWU160, bit [48] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[60] of the stage 1 translation table Block or Page entry for translations using [TTBR1_EL2](AArch64-ttbr1_el2.md).

| HWU160 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR1_EL2](AArch64-ttbr1_el2.md), bit[60] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR1_EL2](AArch64-ttbr1_el2.md), bit[60] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD1 is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD1 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HWU160 == '1'.

#### Otherwise

Reserved, **RES0**.

#### HWU159, bit [47] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[59] of the stage 1 translation table Block or Page entry for translations using [TTBR1_EL2](AArch64-ttbr1_el2.md).

| HWU159 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR1_EL2](AArch64-ttbr1_el2.md), bit[59] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR1_EL2](AArch64-ttbr1_el2.md), bit[59] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD1 is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD1 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HWU159 == '1'.

#### Otherwise

Reserved, **RES0**.

#### HWU062, bit [46] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[62] of the stage 1 translation table Block or Page entry for translations using [TTBR0_EL2](AArch64-ttbr0_el2.md).

| HWU062 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR0_EL2](AArch64-ttbr0_el2.md), bit[62] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR0_EL2](AArch64-ttbr0_el2.md), bit[62] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD0 is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD0 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HWU062 == '1'.

#### Otherwise

Reserved, **RES0**.

#### HWU061, bit [45] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[61] of the stage 1 translation table Block or Page entry for translations using [TTBR0_EL2](AArch64-ttbr0_el2.md).

| HWU061 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR0_EL2](AArch64-ttbr0_el2.md), bit[61] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR0_EL2](AArch64-ttbr0_el2.md), bit[61] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD0 is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD0 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HWU061 == '1'.

#### Otherwise

Reserved, **RES0**.

#### HWU060, bit [44] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[60] of the stage 1 translation table Block or Page entry for translations using [TTBR0_EL2](AArch64-ttbr0_el2.md).

| HWU060 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR0_EL2](AArch64-ttbr0_el2.md), bit[60] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR0_EL2](AArch64-ttbr0_el2.md), bit[60] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD0 is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD0 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HWU060 == '1'.

#### Otherwise

Reserved, **RES0**.

#### HWU059, bit [43] when FEAT_HPDS2 is implemented

Hardware Use. Indicates **IMPLEMENTATION DEFINED** hardware use of bit[59] of the stage 1 translation table Block or Page entry for translations using [TTBR0_EL2](AArch64-ttbr0_el2.md).

| HWU059 | Meaning |
| --- | --- |
| 0b0 | For translations using [TTBR0_EL2](AArch64-ttbr0_el2.md), bit[59] of each stage 1 translation table Block or Page entry cannot be used by hardware for an **IMPLEMENTATION DEFINED** purpose. |
| 0b1 | For translations using [TTBR0_EL2](AArch64-ttbr0_el2.md), bit[59] of each stage 1 translation table Block or Page entry can be used by hardware for an **IMPLEMENTATION DEFINED** purpose if the value of TCR_EL2.HPD0 is 1. |

The Effective value of this field is 0 if the value of TCR_EL2.HPD0 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HWU059 == '1'.

#### Otherwise

Reserved, **RES0**.

#### HPD1, bit [42] when FEAT_HPDS is implemented

Hierarchical Permission Disables. This affects the hierarchical control bits, APTable, PXNTable, and UXNTable, except NSTable, in the translation tables pointed to by [TTBR1_EL2](AArch64-ttbr1_el2.md).

| HPD1 | Meaning |
| --- | --- |
| 0b0 | Hierarchical permissions are enabled. |
| 0b1 | Hierarchical permissions are disabled. |

When disabled, the permissions are treated as if the bits are zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HPD1 == '1'.

#### Otherwise

Reserved, **RES0**.

#### HPD0, bit [41] when FEAT_HPDS is implemented

Hierarchical Permission Disables. This affects the hierarchical control bits, APTable, PXNTable, and UXNTable, except NSTable, in the translation tables pointed to by [TTBR0_EL2](AArch64-ttbr0_el2.md).

| HPD0 | Meaning |
| --- | --- |
| 0b0 | Hierarchical permissions are enabled. |
| 0b1 | Hierarchical permissions are disabled. |

When disabled, the permissions are treated as if the bits are zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HPD0 == '1'.

#### Otherwise

Reserved, **RES0**.

#### HD, bit [40] (E2H1 variant) when FEAT_HAFDBS is implemented

Hardware management of dirty state in stage 1 translations from EL2.

| HD | Meaning |
| --- | --- |
| 0b0 | Stage 1 hardware management of dirty state disabled. |
| 0b1 | Stage 1 hardware management of dirty state enabled. |

When the Effective value of TCR_EL2.HA is 0, this field behaves as 0 for all purposes other than a direct read of the value of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HD == '1'.

#### Otherwise

Reserved, **RES0**.

#### HA, bit [39] (E2H1 variant) when FEAT_HAF is implemented

Hardware Access flag update in stage 1 translations from EL2.

| HA | Meaning |
| --- | --- |
| 0b0 | Stage 1 Access flag update disabled. |
| 0b1 | Stage 1 Access flag update enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.HA == '1'.

#### Otherwise

Reserved, **RES0**.

#### TBI1, bit [38]

Top Byte Ignored. Indicates whether the top byte of an address is used for address match for the [TTBR1_EL2](AArch64-ttbr1_el2.md) region, or ignored and used for tagged addresses.

For more information, see 'Address tagging'.

| TBI1 | Meaning |
| --- | --- |
| 0b0 | Top Byte used in the address calculation. |
| 0b1 | Top Byte ignored in the address calculation. |

This affects addresses generated at EL0 and EL2 using AArch64 where the address would be translated by tables pointed to by [TTBR1_EL2](AArch64-ttbr1_el2.md). It has an effect whether the EL2&0 translation regime is enabled or not.

If FEAT_PAuth is implemented and TCR_EL2.TBID1 is 1, then this field only applies to Data accesses.

If the value of TBI1 is 1 and bit [55] of the target address to be stored to the PC is 1, then bits[63:56] of that target address are also set to 1 before the address is stored in the PC, in the following cases:

- A branch or procedure return within EL2
- If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1,1}, a branch or procedure return within EL0.
- An exception taken to EL2.
- An exception return to EL2.
- If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, then an exception return to EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.TBI1 == '1'.

#### TBI0, bit [37]

Top Byte Ignored. Indicates whether the top byte of an address is used for address match for the [TTBR0_EL2](AArch64-ttbr0_el2.md) region, or ignored and used for tagged addresses.

For more information, see 'Address tagging'.

| TBI0 | Meaning |
| --- | --- |
| 0b0 | Top Byte used in the address calculation. |
| 0b1 | Top Byte ignored in the address calculation. |

This affects addresses generated at EL0 and EL2 using AArch64 where the address would be translated by tables pointed to by [TTBR0_EL2](AArch64-ttbr0_el2.md). It has an effect whether the EL2&0 translation regime is enabled or not.

If FEAT_PAuth is implemented and TCR_EL2.TBID0 is 1, then this field only applies to Data accesses.

If the value of TBI0 is 1 and bit [55] of the target address to be stored to the PC is 0, then bits[63:56] of that target address are also set to 0 before the address is stored in the PC, in the following cases:

- A branch or procedure return within EL2
- If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1,1}, a branch or procedure return within EL0.
- An exception taken to EL2.
- An exception return to EL2.
- If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, then an exception return to EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.TBI0 == '1'.

#### AS, bit [36] when FEAT_ASID16 is implemented

ASID Size.

| AS | Meaning |
| --- | --- |
| 0b0 | 8 bit - the upper 8 bits of [TTBR0_EL2](AArch64-ttbr0_el2.md) and [TTBR1_EL2](AArch64-ttbr1_el2.md) are ignored by hardware for every purpose except reading back the register, and are treated as if they are all zeros for when used for allocation and matching entries in the TLB. |
| 0b1 | 16 bit - the upper 16 bits of [TTBR0_EL2](AArch64-ttbr0_el2.md) and [TTBR1_EL2](AArch64-ttbr1_el2.md) are used for allocation and matching in the TLB. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.AS == '1'.

#### Otherwise

Reserved, **RES0**.

#### Bit [35]

Reserved, **RES0**.

#### IPS, bits [34:32]

Intermediate Physical Address Size.

| IPS | Meaning |
| --- | --- |
| 0b000 | 32 bits, 4GB. |
| 0b001 | 36 bits, 64GB. |
| 0b010 | 40 bits, 1TB. |
| 0b011 | 42 bits, 4TB. |
| 0b100 | 44 bits, 16TB. |
| 0b101 | 48 bits, 256TB. |
| 0b110 | 52 bits, 4PB. |
| 0b111 | 56 bits, 64PB. |

The values `0b110` and `0b111` represent different output address sizes depending on implementation choices and translation configuration.

The following table captures the output address size represented by the value `0b110`:

| Descriptor Format | ID_AA64MMFR0_EL1.PARange | Translation Granule | DS<sup>1</sup> | Represented OA size |
| --- | --- | --- | --- | --- |
| Any | `0b0101` | Any | Any | 48 bits, 256TB |
| VMSAv8-64 | `0b011x` | 4KB or 16KB | 0 | 48 bits, 256TB |
| VMSAv8-64 | `0b011x` | 4KB or 16KB | 1 | 52 bits, 4PB |
| VMSAv8-64 | `0b011x` | 64KB | N/A | 52 bits, 4PB |
| VMSAv9-128 | `0b011x` | Any | N/A | 52 bits, 4PB |

<sup>1</sup> This column represents the Effective value of [TCR_EL2](AArch64-tcr_el2.md).DS.

The following table captures the output address size represented by the value `0b111`:

| Descriptor Format | ID_AA64MMFR0_EL1.PARange | Translation Granule | Represented OA size |
| --- | --- | --- | --- |
| Any | `0b0110` | Any | OA size represented by`0b110` |
| VMSAv8-64 | `0b0111` | Any | OA size represented by`0b110` |
| VMSAv9-128 | `0b0111` | Any | 56 bits, 64PB |

If 52-bit PA is supported, and the translation table descriptors cannot express an OA larger than 48-bits, then bits[51:48] of every translation table base address are treated as `0b0000` for the stage of translation controlled by [TCR_EL2](AArch64-tcr_el2.md).

If 56-bit PA is supported, and the translation table descriptors cannot express an OA larger than 52-bits, then bits[55:52] of every translation table base address are treated as `0b0000` for the stage of translation controlled by [TCR_EL2](AArch64-tcr_el2.md).

If the output address size represented by this field is larger than the supported PA size expressed in [ID_AA64MMFR0_EL1](AArch64-id_aa64mmfr0_el1.md).PARange, then the output address size is treated as being the same as the supported PA size. Arm strongly recommends that software avoids configuring this field to a value representing an output address size larger than the supported PA size.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.IPS == '1'.

#### TG1, bits [31:30]

Granule size for the [TTBR1_EL2](AArch64-ttbr1_el2.md).

| TG1 | Meaning |
| --- | --- |
| 0b01 | 16KB. |
| 0b10 | 4KB. |
| 0b11 | 64KB. |

Other values are reserved.

If the value is programmed to either a reserved value, or a size that has not been implemented, then the hardware will treat the field as if it has been programmed to an **IMPLEMENTATION DEFINED** choice of the sizes that has been implemented for all purposes other than the value read back from this register.

It is **IMPLEMENTATION DEFINED** whether the value read back is the value programmed or the value that corresponds to the size chosen.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.TG1 == '1'.

#### SH1, bits [29:28]

Shareability attribute for memory associated with translation table walks using [TTBR1_EL2](AArch64-ttbr1_el2.md).

| SH1 | Meaning |
| --- | --- |
| 0b00 | Non-shareable. |
| 0b10 | Outer Shareable. |
| 0b11 | Inner Shareable. |

Other values are reserved. The effect of programming this field to a Reserved value is that behavior is **CONSTRAINED UNPREDICTABLE**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.SH1 == '1'.

#### ORGN1, bits [27:26]

Outer Cacheability attribute for memory associated with translation table walks using [TTBR1_EL2](AArch64-ttbr1_el2.md).

| ORGN1 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Outer Non-cacheable. |
| 0b01 | Normal memory, Outer Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Outer Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Outer Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.ORGN1 == '1'.

#### IRGN1, bits [25:24]

Inner Cacheability attribute for memory associated with translation table walks using [TTBR1_EL2](AArch64-ttbr1_el2.md).

| IRGN1 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Inner Non-cacheable. |
| 0b01 | Normal memory, Inner Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Inner Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Inner Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.IRGN1 == '1'.

#### EPD1, bit [23]

Translation table walk disable for translations using [TTBR1_EL2](AArch64-ttbr1_el2.md). This bit controls whether a translation table walk is performed on a TLB miss, for an address that is translated using [TTBR1_EL2](AArch64-ttbr1_el2.md). The encoding of this bit is:

| EPD1 | Meaning |
| --- | --- |
| 0b0 | Perform translation table walks using [TTBR1_EL2](AArch64-ttbr1_el2.md). |
| 0b1 | A TLB miss on an address that is translated using [TTBR1_EL2](AArch64-ttbr1_el2.md) generates a Translation fault. No translation table walk is performed. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.EPD1 == '1'.

#### A1, bit [22]

Selects whether [TTBR0_EL2](AArch64-ttbr0_el2.md) or [TTBR1_EL2](AArch64-ttbr1_el2.md) defines the ASID. The encoding of this bit is:

| A1 | Meaning |
| --- | --- |
| 0b0 | [TTBR0_EL2](AArch64-ttbr0_el2.md).ASID defines the ASID. |
| 0b1 | [TTBR1_EL2](AArch64-ttbr1_el2.md).ASID defines the ASID. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.A1 == '1'.

#### T1SZ, bits [21:16]

The size offset of the memory region addressed by [TTBR1_EL2](AArch64-ttbr1_el2.md). The region size is 2<sup>(64-T1SZ)</sup> bytes.

The maximum and minimum possible values for T1SZ depend on the level of translation table and the memory translation granule size, as described in the AArch64 Virtual Memory System Architecture chapter. It has an effect on computation of PAC whether the EL2&0 translation regime is enabled or not.

> For the 4KB translation granule, if FEAT_LPA2 is implemented, Effective value of TCR_EL2.DS is 1, and this field is less than 16, the translation table walk begins with a level -1 initial lookup.
>
> For the 16KB translation granule, if FEAT_LPA2 is implemented, Effective value of TCR_EL2.DS is 1, and this field is less than 17, the translation table walk begins with a level 0 initial lookup.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.T1SZ == '1'.

#### TG0, bits [15:14]

Granule size for the [TTBR0_EL2](AArch64-ttbr0_el2.md).

| TG0 | Meaning |
| --- | --- |
| 0b00 | 4KB. |
| 0b01 | 64KB. |
| 0b10 | 16KB. |

Other values are reserved.

If the value is programmed to either a reserved value, or a size that has not been implemented, then the hardware will treat the field as if it has been programmed to an **IMPLEMENTATION DEFINED** choice of the sizes that has been implemented for all purposes other than the value read back from this register.

It is **IMPLEMENTATION DEFINED** whether the value read back is the value programmed or the value that corresponds to the size chosen.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.TG0 == '1'.

#### SH0, bits [13:12]

Shareability attribute for memory associated with translation table walks using [TTBR0_EL2](AArch64-ttbr0_el2.md).

| SH0 | Meaning |
| --- | --- |
| 0b00 | Non-shareable. |
| 0b10 | Outer Shareable. |
| 0b11 | Inner Shareable. |

Other values are reserved. The effect of programming this field to a Reserved value is that behavior is **CONSTRAINED UNPREDICTABLE**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.SH0 == '1'.

#### ORGN0, bits [11:10]

Outer Cacheability attribute for memory associated with translation table walks using [TTBR0_EL2](AArch64-ttbr0_el2.md).

| ORGN0 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Outer Non-cacheable. |
| 0b01 | Normal memory, Outer Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Outer Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Outer Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.ORGN0 == '1'.

#### IRGN0, bits [9:8]

Inner Cacheability attribute for memory associated with translation table walks using [TTBR0_EL2](AArch64-ttbr0_el2.md).

| IRGN0 | Meaning |
| --- | --- |
| 0b00 | Normal memory, Inner Non-cacheable. |
| 0b01 | Normal memory, Inner Write-Back Read-Allocate Write-Allocate Cacheable. |
| 0b10 | Normal memory, Inner Write-Through Read-Allocate No Write-Allocate Cacheable. |
| 0b11 | Normal memory, Inner Write-Back Read-Allocate No Write-Allocate Cacheable. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.IRGN0 == '1'.

#### EPD0, bit [7]

Translation table walk disable for translations using [TTBR0_EL2](AArch64-ttbr0_el2.md). This bit controls whether a translation table walk is performed on a TLB miss, for an address that is translated using [TTBR0_EL2](AArch64-ttbr0_el2.md). The encoding of this bit is:

| EPD0 | Meaning |
| --- | --- |
| 0b0 | Perform translation table walks using [TTBR0_EL2](AArch64-ttbr0_el2.md). |
| 0b1 | A TLB miss on an address that is translated using [TTBR0_EL2](AArch64-ttbr0_el2.md) generates a Translation fault. No translation table walk is performed. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.EPD0 == '1'.

#### Bit [6]

Reserved, **RES0**.

#### T0SZ, bits [5:0]

The size offset of the memory region addressed by [TTBR0_EL2](AArch64-ttbr0_el2.md). The region size is 2<sup>(64-T0SZ)</sup> bytes.

The maximum and minimum possible values for T0SZ depend on the level of translation table and the memory translation granule size, as described in the AArch64 Virtual Memory System Architecture chapter. It has an effect on computation of PAC whether the EL2&0 translation regime is enabled or not.

> For the 4KB translation granule, if FEAT_LPA2 is implemented, Effective value of TCR_EL2.DS is 1, and this field is less than 16, the translation table walk begins with a level -1 initial lookup.
>
> For the 16KB translation granule, if FEAT_LPA2 is implemented, Effective value of TCR_EL2.DS is 1, and this field is less than 17, the translation table walk begins with a level 0 initial lookup.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK is implemented.
  - EL2 is the current Exception level.
  - IsSystemRegisterMaskingEnabled(EL2).
  - TCRMASK_EL2.T0SZ == '1'.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name TCR_EL2 or TCR_EL1 are not guaranteed to be ordered with respect to accesses using the other accessor name.

If FEAT_SRMASK is implemented, accesses to TCR_EL2 are masked by [TCRMASK_EL2](AArch64-tcrmask_el2.md).

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TCR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0000, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = TCR_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = TCR_EL2();
end;
```

```asm
MSR TCR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0000, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    TCR_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    TCR_EL2() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, TCR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0010, CRm = 0b0000, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TRVM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().TCR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x120);
    else
        X{64}(t) = TCR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        X{64}(t) = TCR_EL2();
    else
        X{64}(t) = TCR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = TCR_EL1();
end;
```

#### When FEAT_VHE is implemented

```asm
MSR TCR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0010, CRm = 0b0000, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TVM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().TCR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x120) = X{64}(t);
    else
        TCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        TCR_EL2() = X{64}(t);
    else
        TCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    TCR_EL1() = X{64}(t);
end;
```
