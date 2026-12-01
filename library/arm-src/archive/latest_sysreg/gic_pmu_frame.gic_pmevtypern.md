# GIC_PMEVTYPER<n>, n = 0 - 63 — GIC PMU Event Type Select Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/gic_pmu_frame.gic_pmevtypern.html)

GIC PMU Event Type Select Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to GIC_PMEVTYPER\<n\> are **RES0**.

### Attributes

GIC_PMEVTYPER\<n\> is a 64-bit register.

This register is part of the [GIC_PMU_FRAME](gic_pmu_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | V |
| `[30]` | FS |
| `[29]` | FSPAN |
| `[28]` | RL |
| `[27]` | EL3 |
| `[26]` | NS |
| `[25]` | S |
| `[24:16]` | RES0 |
| `[15:12]` | PMEVTYPE |
| `[11:0]` | PMEVTID |

#### Bits [63:32]

Reserved, **RES0**.

#### V, bit [31]

Whether PMEVTYPE and PMEVTID select a valid event.

| V | Meaning |
| --- | --- |
| 0b0 | The event selected by PMEVTYPE and PMEVTID is invalid. |
| 0b1 | The event selected by PMEVTYPE and PMEVTID is valid. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Access to this field is **RO**.

#### FS, bit [30]

Whether filtering is supported for the event selected in GIC_PMEVTID.

When V is 0, the value of this field is **UNKNOWN**.

| FS | Meaning |
| --- | --- |
| 0b0 | Filtering for the selected event is not supported. |
| 0b1 | Filtering for the selected event is supported. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Access to this field is **RO**.

#### FSPAN, bit [29]

Whether filtering using a range of values is supported for the event selected in GIC_PMEVTID. See 'GIC Performance Monitoring Unit (PMU)' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information about filtering on a range of values.

When V is 0 or FS is 0, the value of this field is **UNKNOWN**.

| FSPAN | Meaning |
| --- | --- |
| 0b0 | Filtering using a range of values is not supported. |
| 0b1 | Filtering using a range of values is supported. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Access to this field is **RO**.

#### RL, bit [28] when GIC_PMIDR0.OACE == '1' and GIC_PMIDR0.DOM_RL == '1'

Configures matching the Realm Interrupt Domain.

| RL | Meaning |
| --- | --- |
| 0b0 | Events or characteristics attributable to the Realm Interrupt Domain are unaffected by this bit. |
| 0b1 | Do not count events or monitor characteristics attributable to the Realm Interrupt Domain. |

This bit is ignored by the PMU when the PMU is not allowed to observe events or characteristics attributable to Realm operation of the agent being monitored.

Accessing this bit has the following behavior:

- This bit reads-as-zero if the PMU is never allowed to observe events or characteristics attributable to Realm operation of the agent being monitored.
- Otherwise, this bit is read/write.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EL3, bit [27] when GIC_PMIDR0.OACE == '1' and GIC_PMIDR0.DOM_EL3 == '1'

Configures matching the EL3 Interrupt Domain.

| EL3 | Meaning |
| --- | --- |
| 0b0 | Events or characteristics attributable to the EL3 Interrupt Domain are unaffected by this bit. |
| 0b1 | Do not count events or monitor characteristics attributable to the EL3 Interrupt Domain. |

This bit is ignored by the PMU when the PMU is not allowed to observe events or characteristics attributable to EL3 operation of the agent being monitored.

Accessing this bit has the following behavior:

- This bit reads-as-zero if the PMU is never allowed to observe events or characteristics attributable to EL3 operation of the agent being monitored.
- Otherwise, this bit is read/write.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NS, bit [26] when GIC_PMIDR0.OACE == '1' and GIC_PMIDR0.DOM_NS == '1'

Configures matching the Non-secure Interrupt Domain.

| NS | Meaning |
| --- | --- |
| 0b0 | Events or characteristics attributable to the Non-secure Interrupt Domain are unaffected by this bit. |
| 0b1 | Do not count events or monitor characteristics attributable to the Non-secure Interrupt Domain. |

This bit is ignored by the PMU when the PMU is not allowed to observe events or characteristics attributable to Non-secure operation of the agent being monitored.

Accessing this bit has the following behavior:

- This bit reads-as-zero if the PMU is never allowed to observe events or characteristics attributable to Non-secure operation of the agent being monitored.
- Otherwise, this bit is read/write.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### S, bit [25] when GIC_PMIDR0.OACE == '1' and GIC_PMIDR0.DOM_S == '1'

Configures matching the Secure Interrupt Domain.

| S | Meaning |
| --- | --- |
| 0b0 | Events or characteristics attributable to the Secure Interrupt Domain are unaffected by this bit. |
| 0b1 | Do not count events or monitor characteristics attributable to the Secure Interrupt Domain. |

This bit is ignored by the PMU when the PMU is not allowed to observe events or characteristics attributable to Secure operation of the agent being monitored.

Accessing this bit has the following behavior:

- This bit reads-as-zero if the PMU is never allowed to observe events or characteristics attributable to Secure operation of the agent being monitored.
- Otherwise, this bit is read/write.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [24:16]

Reserved, **RES0**.

#### PMEVTYPE, bits [15:12]

The performance monitor event type.

The value in this field selects the event for the type selected in PMEVTYPE.

Values not defined are reserved.

| PMEVTYPE | Meaning |
| --- | --- |
| 0b0000 | Architected IRS event. |
| 0b0001 | **IMPLEMENTATION DEFINED** IRS event. |
| 0b0010 | Architected ITS event. |
| 0b0011 | **IMPLEMENTATION DEFINED** ITS event. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### PMEVTID, bits [11:0]

The performance monitor event ID.

The value in this field selects the event for the type selected in PMEVTYPE.

If the value in this field combined with the value in PMEVTYPE selects an invalid event, all other fields in this register are IGNORED.

If less than 16 bits of event ID is implemented, unimplemented upper bits are **RES0**.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x400 + (8 * n)` from GIC_PMU_FRAME

- When PMROOTCR.RA is implemented, an access is Secure, and PMROOTCR.RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When PMROOTCR.RA is implemented, an access is Realm, and PMROOTCR.RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When PMROOTCR.RA is implemented, an access is Non-secure, and PMROOTCR.RA != '011', accesses to this register are **RAZ/WI**.
- When PMSCR.NSRA is implemented, (an access is Non-secure or an access is Realm), and PMSCR.NSRA == '0', accesses to this register are **RAZ/WI**.
- When Register is read-only, accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
