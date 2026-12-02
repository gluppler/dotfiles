# PMPCSCTL — PC Sample-based Profiling Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmpcsctl.html)

Controls the PC Sample-based Profiling feature.

### Configuration

This register is present only when FEAT_PCSRv8p9 is implemented and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMPCSCTL are **RES0**.

PMPCSCTL is in the Core power domain.

### Attributes

PMPCSCTL is a 64-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:5]` | RES0 |
| `[4]` | SS |
| `[3:2]` | RES0 |
| `[1]` | IMP |
| `[0]` | EN |

#### Bits [63:5]

Reserved, **RES0**.

#### SS, bit [4] when FEAT_PMUv3_SS is implemented

Sample on Snapshot.

Controls whether the following registers are sampled on a PMU snapshot Capture event:

- If FEAT_PMUv3_EXT32 is implemented: [PMCID1SR](pmu.pmcid1sr.md), [PMCID2SR](pmu.pmcid2sr.md), [PMPCSR](pmu.pmpcsr.md), and [PMVIDSR](pmu.pmvidsr.md).
- If FEAT_PMUv3_EXT64 is implemented: [PMCCIDSR](pmu.pmccidsr.md), [PMPCSR](pmu.pmpcsr.md), and [PMVCIDSR](pmu.pmvcidsr.md).

| SS | Meaning |
| --- | --- |
| 0b0 | Sample on Read. |
| 0b1 | Sample on Snapshot. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bits [3:2]

Reserved, **RES0**.

#### IMP, bit [1]

Profiling enable implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IMP | Meaning |
| --- | --- |
| 0b0 | PMPCSCTL.EN reads-as-zero and ignores writes. |
| 0b1 | PMPCSCTL.EN is a read-write control bit. |

Access to this field is **RO**.

#### EN, bit [0] when PMU.PMPCSCTL.IMP == '1'

PC Sample-based Profiling Enable.

| EN | Meaning |
| --- | --- |
| 0b0 | PC Sample-based Profiling is suspended. |
| 0b1 | PC Sample-based Profiling is active. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, RAZ/WI.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xE50` from PMU

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
