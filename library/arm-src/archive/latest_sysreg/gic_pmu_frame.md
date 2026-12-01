# GIC_PMU_FRAME — GIC PMU register frame

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/gic_pmu_frame.html)

Contains GIC PMU registers.

The GIC PMU register frame is accessible in each PAS corresponding to an Interrupt Domain that the PMU can count events for.

The base address of the GIC PMU register frame is distinct from any other GIC register frame.

The base address of the GIC PMU register frame is aligned to 64KB.

### Configuration

This block is present only when FEAT_GICv5_EXT is implemented.

### Attributes

GIC_PMU_FRAME is a block of size: 64KB

## Contents

| Offset | Name | Accessor condition | Register condition | Most permissive access |
| --- | --- | --- | --- | --- |
| `0x400 + (8 * n) for n in 63:0` | [GIC_PMEVTYPER\<n\>](gic_pmu_frame.gic_pmevtypern.md) | - | - | RW |
| `0x800 + (8 * n) for n in 63:0` | [GIC_PMEVFILT2R\<n\>](gic_pmu_frame.gic_pmevfilt2rn.md) | - | - | RW |
| `0xA00 + (8 * n) for n in 63:0` | [GIC_PMEVFILTR\<n\>](gic_pmu_frame.gic_pmevfiltrn.md) | - | - | RW |
| `0xD80` | [GIC_PMIDR0](gic_pmu_frame.gic_pmidr0.md) | - | - | RW |

Direct accesses to other offsets in this block are **RES0**.
