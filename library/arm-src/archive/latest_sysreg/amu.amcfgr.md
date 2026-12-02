# AMCFGR — Activity Monitors Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amcfgr.html)

Global configuration register for the activity monitors.

Provides information on supported features, the number of counter groups implemented, the total number of activity monitor event counters implemented, and the size of the counters. AMCFGR is applicable to both the architected and the auxiliary counter groups.

### Configuration

External register AMCFGR bits [31:0] are architecturally mapped to AArch64 System register [AMCFGR_EL0[31:0]](AArch64-amcfgr_el0.md) when FEAT_AMU_EXT32 is implemented.

External register AMCFGR bits [63:0] are architecturally mapped to AArch64 System register [AMCFGR_EL0[63:0]](AArch64-amcfgr_el0.md) when FEAT_AMU_EXT64 is implemented.

External register AMCFGR bits [31:0] are architecturally mapped to AArch32 System register [AMCFGR[31:0]](AArch32-amcfgr.md).

It is **IMPLEMENTATION DEFINED** whether AMCFGR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMCFGR are **RES0**.

### Attributes

AMCFGR is a:

- 64-bit register when FEAT_AMU_EXT64 is implemented
- 32-bit register otherwise

This register is part of the [AMU](amu.md) block.

## Field descriptions

### When FEAT_AMU_EXT64 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | NCG |
| `[27:25]` | RES0 |
| `[24]` | HDBG |
| `[23:14]` | RAZ |
| `[13:8]` | SIZE |
| `[7:0]` | N |

#### Bits [63:32]

Reserved, **RES0**.

#### NCG, bits [31:28]

Defines the number of counter groups implemented, minus one.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NCG | Meaning |
| --- | --- |
| 0b0000 | One counter group implemented. |
| 0b0001 | Two counter groups implemented. |

All other values are reserved.

Access to this field is **RO**.

#### Bits [27:25]

Reserved, **RES0**.

#### HDBG, bit [24]

Halt-on-debug supported.

This feature must be supported, and so this bit is 1.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HDBG | Meaning |
| --- | --- |
| 0b0 | [AMCR](amu.amcr.md).HDBG is **RES0**. |
| 0b1 | [AMCR](amu.amcr.md).HDBG is read/write. |

Access to this field is **RO**.

#### Bits [23:14]

Reserved, RAZ.

#### SIZE, bits [13:8]

Defines the size of the activity monitor event counters, minus one.

The counters are 64-bit, so the value of this field is `0b111111`.

This field is used by software to determine the spacing of the counters in the memory-map. The counters are at doubleword-aligned addresses.

Reads as `0b111111`.

Access to this field is **RO**.

#### N, bits [7:0]

Defines the number of activity monitor event counters implemented in all groups.

If FEAT_AMUv1p1 is not implemented, the value of N is one less than the sum of [AMCGCR](amu.amcgcr.md).CG1NC and [AMCGCR](amu.amcgcr.md).CG0NC.

If FEAT_AMUv1p1 is implemented, then bits [15:0] of AMCG1IDR_EL0 define which auxiliary counters are implemented. The value of N is one less than the sum of [AMCGCR](amu.amcgcr.md).CG0NC and the number of auxiliary counters implemented.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:28]` | NCG |
| `[27:25]` | RES0 |
| `[24]` | HDBG |
| `[23:14]` | RAZ |
| `[13:8]` | SIZE |
| `[7:0]` | N |

#### NCG, bits [31:28]

Defines the number of counter groups implemented, minus one.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NCG | Meaning |
| --- | --- |
| 0b0000 | One counter group implemented. |
| 0b0001 | Two counter groups implemented. |

All other values are reserved.

Access to this field is **RO**.

#### Bits [27:25]

Reserved, **RES0**.

#### HDBG, bit [24]

Halt-on-debug supported.

This feature must be supported, and so this bit is 1.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HDBG | Meaning |
| --- | --- |
| 0b0 | [AMCR](amu.amcr.md).HDBG is **RES0**. |
| 0b1 | [AMCR](amu.amcr.md).HDBG is read/write. |

Access to this field is **RO**.

#### Bits [23:14]

Reserved, RAZ.

#### SIZE, bits [13:8]

Defines the size of the activity monitor event counters, minus one.

The counters are 64-bit, so the value of this field is `0b111111`.

This field is used by software to determine the spacing of the counters in the memory-map. The counters are at doubleword-aligned addresses.

Reads as `0b111111`.

Access to this field is **RO**.

#### N, bits [7:0]

Defines the number of activity monitor event counters implemented in all groups.

If FEAT_AMUv1p1 is not implemented, the value of N is one less than the sum of [AMCGCR](amu.amcgcr.md).CG1NC and [AMCGCR](amu.amcgcr.md).CG0NC.

If FEAT_AMUv1p1 is implemented, then bits [15:0] of AMCG1IDR_EL0 define which auxiliary counters are implemented. The value of N is one less than the sum of [AMCGCR](amu.amcgcr.md).CG0NC and the number of auxiliary counters implemented.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

#### When FEAT_AMU_EXT64 is implemented

Accessible at offset `0xE00` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.

#### When FEAT_AMU_EXT32 is implemented

Accessible at offset `0xE00` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
