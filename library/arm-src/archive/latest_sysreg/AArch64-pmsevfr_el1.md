# PMSEVFR_EL1 — Sampling Event Filter Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmsevfr_el1.html)

Controls sample filtering by events. The overall filter is the logical AND of these filters. For example, if PMSEVFR_EL1.E[3] and PMSEVFR_EL1.E[5] are both set to 1, only samples that have both event 3 (Level 1 unified or data cache refill) and event 5 (TLB walk) set to 1 are recorded.

### Configuration

This register is present only when FEAT_SPE is implemented. Otherwise, direct accesses to PMSEVFR_EL1 are **UNDEFINED**.

### Attributes

PMSEVFR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | E[63] |
| `[62]` | E[62] |
| `[61]` | E[61] |
| `[60]` | E[60] |
| `[59]` | E[59] |
| `[58]` | E[58] |
| `[57]` | E[57] |
| `[56]` | E[56] |
| `[55]` | E[55] |
| `[54]` | E[54] |
| `[53]` | E[53] |
| `[52]` | E[52] |
| `[51]` | E[51] |
| `[50]` | E[50] |
| `[49]` | E[49] |
| `[48]` | E[48] |
| `[47:32]` | RAZ/WI |
| `[31]` | E[31] |
| `[30]` | E[30] |
| `[29]` | E[29] |
| `[28]` | E[28] |
| `[27]` | E[27] |
| `[26]` | E[26] |
| `[25]` | E[25] |
| `[24]` | E[24] |
| `[23]` | E[23] |
| `[22]` | E[22] |
| `[21]` | E[21] |
| `[20]` | E[20] |
| `[19]` | E[19] |
| `[18]` | E[18] |
| `[17]` | E[17] |
| `[16]` | RAZ/WI |
| `[15]` | E[15] |
| `[14]` | E[14] |
| `[13]` | E[13] |
| `[12]` | E[12] |
| `[11]` | E[11] |
| `[10]` | E[10] |
| `[9]` | E[9] |
| `[8]` | E[8] |
| `[7]` | E[7] |
| `[6]` | E[6] |
| `[5]` | E[5] |
| `[4]` | E[4] |
| `[3]` | E[3] |
| `[2]` | E[2] |
| `[1]` | E[1] |
| `[0]` | RAZ/WI |

#### E[63], bit [63] when event 63 is implemented and filtering on event 63 is supported

Filter on **IMPLEMENTATION DEFINED** event 63.

| E[63] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[63] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[63] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[63] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[63] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[62], bit [62] when event 62 is implemented and filtering on event 62 is supported

Filter on **IMPLEMENTATION DEFINED** event 62.

| E[62] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[62] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[62] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[62] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[62] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[61], bit [61] when event 61 is implemented and filtering on event 61 is supported

Filter on **IMPLEMENTATION DEFINED** event 61.

| E[61] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[61] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[61] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[61] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[61] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[60], bit [60] when event 60 is implemented and filtering on event 60 is supported

Filter on **IMPLEMENTATION DEFINED** event 60.

| E[60] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[60] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[60] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[60] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[60] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[59], bit [59] when event 59 is implemented and filtering on event 59 is supported

Filter on **IMPLEMENTATION DEFINED** event 59.

| E[59] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[59] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[59] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[59] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[59] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[58], bit [58] when event 58 is implemented and filtering on event 58 is supported

Filter on **IMPLEMENTATION DEFINED** event 58.

| E[58] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[58] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[58] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[58] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[58] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[57], bit [57] when event 57 is implemented and filtering on event 57 is supported

Filter on **IMPLEMENTATION DEFINED** event 57.

| E[57] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[57] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[57] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[57] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[57] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[56], bit [56] when event 56 is implemented and filtering on event 56 is supported

Filter on **IMPLEMENTATION DEFINED** event 56.

| E[56] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[56] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[56] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[56] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[56] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[55], bit [55] when event 55 is implemented and filtering on event 55 is supported

Filter on **IMPLEMENTATION DEFINED** event 55.

| E[55] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[55] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[55] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[55] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[55] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[54], bit [54] when event 54 is implemented and filtering on event 54 is supported

Filter on **IMPLEMENTATION DEFINED** event 54.

| E[54] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[54] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[54] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[54] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[54] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[53], bit [53] when event 53 is implemented and filtering on event 53 is supported

Filter on **IMPLEMENTATION DEFINED** event 53.

| E[53] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[53] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[53] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[53] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[53] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[52], bit [52] when event 52 is implemented and filtering on event 52 is supported

Filter on **IMPLEMENTATION DEFINED** event 52.

| E[52] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[52] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[52] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[52] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[52] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[51], bit [51] when event 51 is implemented and filtering on event 51 is supported

Filter on **IMPLEMENTATION DEFINED** event 51.

| E[51] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[51] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[51] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[51] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[51] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[50], bit [50] when event 50 is implemented and filtering on event 50 is supported

Filter on **IMPLEMENTATION DEFINED** event 50.

| E[50] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[50] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[50] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[50] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[50] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[49], bit [49] when event 49 is implemented and filtering on event 49 is supported

Filter on **IMPLEMENTATION DEFINED** event 49.

| E[49] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[49] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[49] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[49] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[49] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[48], bit [48] when event 48 is implemented and filtering on event 48 is supported

Filter on **IMPLEMENTATION DEFINED** event 48.

| E[48] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[48] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[48] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[48] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[48] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### Bits [47:32]

Reserved, RAZ/WI.

#### E[31], bit [31] when FEAT_SPEv1p4 is not implemented, event 31 is implemented, and filtering on event 31 is supported

Filter on **IMPLEMENTATION DEFINED** event 31.

| E[31] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[31] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[31] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[31] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[31] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[30], bit [30] when FEAT_SPEv1p4 is not implemented, event 30 is implemented, and filtering on event 30 is supported

Filter on **IMPLEMENTATION DEFINED** event 30.

| E[30] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[30] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[30] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[30] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[30] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[29], bit [29] when FEAT_SPEv1p4 is not implemented, event 29 is implemented, and filtering on event 29 is supported

Filter on **IMPLEMENTATION DEFINED** event 29.

| E[29] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[29] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[29] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[29] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[29] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[28], bit [28] when FEAT_SPEv1p4 is not implemented, event 28 is implemented, and filtering on event 28 is supported

Filter on **IMPLEMENTATION DEFINED** event 28.

| E[28] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[28] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[28] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[28] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[28] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[27], bit [27] when FEAT_SPEv1p4 is not implemented, event 27 is implemented, and filtering on event 27 is supported

Filter on **IMPLEMENTATION DEFINED** event 27.

| E[27] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[27] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[27] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[27] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[27] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[26], bit [26] when FEAT_SPEv1p4 is not implemented, event 26 is implemented, and filtering on event 26 is supported

Filter on **IMPLEMENTATION DEFINED** event 26.

| E[26] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[26] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[26] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[26] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[26] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[25], bit [25] when (FEAT_SPE_SME is implemented or FEAT_SPEv1p5 is implemented) and event 25 is implemented

Filter on the 'Shared resource' event, Events packet.E[25], not set.

| E[25] | Meaning |
| --- | --- |
| 0b0 | The 'Shared resource' event, Events packet.E[25], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[25] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[25] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[25] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_SPEv1p4 is not implemented, event 25 is implemented, and filtering on event 25 is supported

Filter on **IMPLEMENTATION DEFINED** event 25.

| E[25] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[25] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[25] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[25] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[25] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[24], bit [24] when FEAT_SPE_SME is implemented

Filter on the 'Streaming SVE mode' event, Events packet.E[24], not set.

| E[24] | Meaning |
| --- | --- |
| 0b0 | The 'Streaming SVE mode' event, Events packet.E[24], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[24] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[24] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[24] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_SPEv1p4 is not implemented, event 24 is implemented, and filtering on event 24 is supported

Filter on **IMPLEMENTATION DEFINED** event 24.

| E[24] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[24] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[24] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[24] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[24] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[23], bit [23] when FEAT_SPEv1p4 is implemented and event 23 is implemented

Filter on the 'Data snooped' event, Events packet.E[23], not set.

| E[23] | Meaning |
| --- | --- |
| 0b0 | The 'Data snooped' event, Events packet.E[23], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[23] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[23] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[23] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[22], bit [22] when FEAT_SPEv1p4 is implemented and event 22 is implemented

Filter on the 'Recently fetched' event, Events packet.E[22], not set.

| E[22] | Meaning |
| --- | --- |
| 0b0 | The 'Recently fetched' event, Events packet.E[22], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[22] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[22] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[22] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[21], bit [21] when FEAT_SPEv1p4 is implemented and event 21 is implemented

Filter on the 'Cache data modified' event, Events packet.E[21], not set.

| E[21] | Meaning |
| --- | --- |
| 0b0 | The 'Cache data modified' event, Events packet.E[21], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[21] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[21] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[21] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[20], bit [20] when FEAT_SPEv1p4 is implemented and event 20 is implemented

Filter on the 'Level 2 data cache miss' event, Events packet.E[20], not set.

| E[20] | Meaning |
| --- | --- |
| 0b0 | The 'Level 2 data cache miss' event, Events packet.E[20], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[20] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[20] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[20] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[19], bit [19] when FEAT_SPEv1p4 is implemented and event 19 is implemented

Filter on the 'Level 2 data cache access' event, Events packet.E[19], not set.

| E[19] | Meaning |
| --- | --- |
| 0b0 | The 'Level 2 data cache access' event, Events packet.E[19], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[19] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[19] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[19] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[18], bit [18] when FEAT_SPEv1p1 is implemented and (FEAT_SVE is implemented or FEAT_SME is implemented)

Filter on the 'Empty predicate' event, Events packet.E[18], not set.

| E[18] | Meaning |
| --- | --- |
| 0b0 | The 'Empty predicate' event, Events packet.E[18], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[18] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[18] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[18] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[17], bit [17] when FEAT_SPEv1p1 is implemented and (FEAT_SVE is implemented or FEAT_SME is implemented)

Filter on the 'Partial or empty predicate' event, Events packet.E[17], not set.

| E[17] | Meaning |
| --- | --- |
| 0b0 | The 'Partial or empty predicate' event, Events packet.E[17], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[17] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[17] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[17] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### Bit [16]

Reserved, RAZ/WI.

#### E[15], bit [15] when event 15 is implemented and filtering on event 15 is supported

Filter on **IMPLEMENTATION DEFINED** event 15.

| E[15] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[15] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[15] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[15] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[15] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[14], bit [14] when event 14 is implemented and filtering on event 14 is supported

Filter on **IMPLEMENTATION DEFINED** event 14.

| E[14] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[14] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[14] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[14] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[14] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[13], bit [13] when event 13 is implemented and filtering on event 13 is supported

Filter on **IMPLEMENTATION DEFINED** event 13.

| E[13] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[13] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[13] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[13] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[13] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[12], bit [12] when event 12 is implemented and filtering on event 12 is supported

Filter on **IMPLEMENTATION DEFINED** event 12.

| E[12] | Meaning |
| --- | --- |
| 0b0 | Events packet.E[12] is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[12] == 0. |

An **IMPLEMENTATION DEFINED** event might be recorded as a multi-bit field. In this case, the corresponding bits of PMSEVFR_EL1 define an **IMPLEMENTATION DEFINED** filter for the event.

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[12] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[12] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[11], bit [11] when FEAT_SPEv1p1 is implemented

Filter on the 'Misalignment' event, Events packet.E[11], not set.

| E[11] | Meaning |
| --- | --- |
| 0b0 | The 'Misalignment' event, Events packet.E[11], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[11] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[11] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[11] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[10], bit [10] when (FEAT_SPEv1p4 is implemented or filtering on event 10 is optionally supported) and event 10 is implemented

Filter on the 'Remote access' event, Events packet.E[10], not set.

| E[10] | Meaning |
| --- | --- |
| 0b0 | The 'Remote access' event, Events packet.E[10], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[10] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[10] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[10] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[9], bit [9] when (FEAT_SPEv1p4 is implemented or filtering on event 9 is optionally supported) and event 9 is implemented

Filter on the 'Last-level cache miss' event, Events packet.E[9], not set.

| E[9] | Meaning |
| --- | --- |
| 0b0 | The 'Last-level cache miss' event, Events packet.E[9], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[9] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[9] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[9] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[8], bit [8] when (FEAT_SPEv1p4 is implemented or filtering on event 8 is optionally supported) and event 8 is implemented

Filter on the 'Last-level cache access' event, Events packet.E[8], not set.

| E[8] | Meaning |
| --- | --- |
| 0b0 | The 'Last-level cache access' event, Events packet.E[8], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[8] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[8] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[8] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[7], bit [7]

Filter on the 'Mispredicted' event, Events packet.E[7], not set.

| E[7] | Meaning |
| --- | --- |
| 0b0 | The 'Mispredicted' event, Events packet.E[7], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[7] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[7] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[7] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### E[6], bit [6] when FEAT_SPE_FnE is implemented

Filter on the 'Not taken' event, Events packet.E[6], not set.

| E[6] | Meaning |
| --- | --- |
| 0b0 | The 'Not taken' event, Events packet.E[6], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[6] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[6] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[6] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[5], bit [5]

Filter on the 'TLB walk' event, Events packet.E[5], not set.

| E[5] | Meaning |
| --- | --- |
| 0b0 | The 'TLB walk' event, Events packet.E[5], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[5] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[5] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[5] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### E[4], bit [4] when FEAT_SPEv1p4 is implemented or filtering on event 4 is optionally supported

Filter on the 'TLB access' event, Events packet.E[4], not set.

| E[4] | Meaning |
| --- | --- |
| 0b0 | The 'TLB access' event, Events packet.E[4], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[4] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[4] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[4] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[3], bit [3]

Filter on the 'Level 1 data cache miss' event, Events packet.E[3], not set.

| E[3] | Meaning |
| --- | --- |
| 0b0 | The 'Level 1 data cache miss' event, Events packet.E[3], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[3] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[3] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[3] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### E[2], bit [2] when FEAT_SPEv1p4 is implemented or filtering on event 2 is optionally supported

Filter on the 'Level 1 data cache access' event, Events packet.E[2], not set.

| E[2] | Meaning |
| --- | --- |
| 0b0 | The 'Level 1 data cache access' event, Events packet.E[2], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[2] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[2] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[2] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### E[1], bit [1] when the PE supports sampling of speculative instructions

Filter on the 'Retired' event, Events packet.E[1], not set.

| E[1] | Meaning |
| --- | --- |
| 0b0 | The 'Retired' event, Events packet.E[1], is ignored by the PMSEVFR_EL1 filter. |
| 0b1 | Do not record samples that have Events packet.E[1] == 0. |

If FEAT_SPE_FnE is implemented, [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FnE is 1, PMSFCR_EL1.FE is 1, PMSEVFR_EL1.E[1] is 1, and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[1] is 1, then, for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded, and it is **CONSTRAINED UNPREDICTABLE** whether the SAMPLE_FEED_EVENT PMU event is generated.

This field is ignored by the PE when [PMSFCR_EL1](AArch64-pmsfcr_el1.md).FE is 0.

If the PE does not support the sampling of speculative instructions, or always discards the sample record for speculative instructions, this bit reads as an **UNKNOWN** value and the PE ignores its value.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **UNKNOWN**.

#### Bit [0]

Reserved, RAZ/WI.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMSEVFR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1001, op2 = 0b101)`

```asl
if !IsFeatureImplemented(FEAT_SPE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMSEVFR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMS == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x830);
    else
        X{64}(t) = PMSEVFR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMSEVFR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMSEVFR_EL1();
end;
```

```asm
MSR PMSEVFR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1001, op2 = 0b101)`

```asl
if !IsFeatureImplemented(FEAT_SPE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMSEVFR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMS == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x830) = X{64}(t);
    else
        PMSEVFR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMSEVFR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PMSEVFR_EL1() = X{64}(t);
end;
```
