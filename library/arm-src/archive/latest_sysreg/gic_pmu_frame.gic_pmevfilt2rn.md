# GIC_PMEVFILT2R<n>, n = 0 - 63 — GIC PMU Event Filter 2 Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/gic_pmu_frame.gic_pmevfilt2rn.html)

GIC PMU Event Filter 2 Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to GIC_PMEVFILT2R\<n\> are **RES0**.

### Attributes

GIC_PMEVFILT2R\<n\> is a 64-bit register.

This register is part of the [GIC_PMU_FRAME](gic_pmu_frame.md) block.

## Field descriptions

### When GIC_PMEVTYPER<n>.PMEVTYPE IN {'01x'}:

| Bits | Field |
| --- | --- |
| `[63:61]` | RES0 |
| `[60]` | FILTER_EID_SPAN |
| `[59]` | FILTER_EID |
| `[58]` | FILTER_DID_SPAN |
| `[57]` | FILTER_DID |
| `[56:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | ITSID |

#### Bits [63:61]

Reserved, **RES0**.

#### FILTER_EID_SPAN, bit [60] when GIC_PMEVTYPER<n>.FS == '1', GIC_PMEVTYPER<n>.FSPAN == '1', and FILTER_EID == 1

Controls if filtering using EventID uses exact matching or matches a range of values.

If the ITS being monitored only implements support for 1 bit of EventID, this field is treated as 0.

See 'GIC Performance Monitoring Unit (PMU)' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

| FILTER_EID_SPAN | Meaning |
| --- | --- |
| 0b0 | GIC_PMEVFILTR\<n\>.EVENT_ID filters EventID on an exact match. |
| 0b1 | GIC_PMEVFILTR\<n\>.EVENT_ID filters EventID on a range of values. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FILTER_EID, bit [59] when GIC_PMEVTYPER<n>.FS == '1' and FILTER_DID == 1

Controls whether filtering using EventID is enabled.

Filtering on EventID is only supported when also filtering on DeviceID.

See 'GIC Performance Monitoring Unit (PMU)' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

| FILTER_EID | Meaning |
| --- | --- |
| 0b0 | Count events from all EventIDs for the matched DeviceIDs. |
| 0b1 | Count events that match the DeviceID and EventID filter programming. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FILTER_DID_SPAN, bit [58] when GIC_PMEVTYPER<n>.FS == '1', GIC_PMEVTYPER<n>.FSPAN == '1', and FILTER_DID == 1

Controls if filtering using DeviceID uses exact matching or matches a range of values.

If the ITS being monitored only implements support for 1 bit of DeviceID, this field is treated as 0.

See 'GIC Performance Monitoring Unit (PMU)' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

| FILTER_DID_SPAN | Meaning |
| --- | --- |
| 0b0 | GIC_PMEVFILTR\<n\>.DEVICE_ID filters DeviceID on an exact match. |
| 0b1 | GIC_PMEVFILTR\<n\>.DEVICE_ID filters DeviceID on a range of values. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FILTER_DID, bit [57] when GIC_PMEVTYPER<n>.FS == '1'

Controls whether filtering using DeviceID is enabled.

| FILTER_DID | Meaning |
| --- | --- |
| 0b0 | Count events from all DeviceIDs. |
| 0b1 | Count events that match the DeviceID filter programming. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [56:16]

Reserved, **RES0**.

#### ITSID, bits [15:0]

Events from the ITS that match this value are counted.

If the agent being monitored does not contain more than one ITS, this field is **RES0**.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

### When GIC_PMEVTYPER<n>.PMEVTYPE IN {'00x'}:

| Bits | Field |
| --- | --- |
| `[63]` | FILTER_VM_ID |
| `[62:61]` | FILTER_VIRT |
| `[60]` | FILTER_INTID_SPAN |
| `[59]` | FILTER_INTID |
| `[58:57]` | FILTER_RW |
| `[56]` | FILTER_SRC_PE |
| `[55:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | IAFFID |

#### FILTER_VM_ID, bit [63] when GIC_PMEVTYPER<n>.FS == '1' and FILTER_VIRT == '01'

Controls whether counting of virtual events is filtered based on their VM ID.

When an event is selected that does not support filtering on virtual events, this field is **RES0** and has no impact on the counted events.

| FILTER_VM_ID | Meaning |
| --- | --- |
| 0b0 | Events translated to virtual interrupt events are not filtered on VM ID. |
| 0b1 | Events translated to virtual interrupt events are only counted if the VM ID matches the value specified in GIC_PMEVFILTR\<n\>.VM_ID. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FILTER_VIRT, bits [62:61] when GIC_PMEVTYPER<n>.FS == '1'

Controls whether counting of events is filtered based on whether they are virtual or physical.

When an event is selected that does not support filtering on virtual events, this field is **RES0** and has no impact on the counted events.

| FILTER_VIRT | Meaning |
| --- | --- |
| 0b00 | Physical and virtual interrupt events are counted. |
| 0b01 | Only virtual interrupt events are counted. |
| 0b10 | Only physical interrupt events are counted. |

Values not defined are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FILTER_INTID_SPAN, bit [60] when GIC_PMEVTYPER<n>.FS == '1', GIC_PMEVTYPER<n>.FSPAN == '1', and FILTER_INTID == 1

Controls if filtering using INTID uses exact matching or matches a range of INTID.ID values.

When an event is selected that does not support filtering on INTID, this field is **RES0** and has no impact on the counted events.

See 'GIC Performance Monitoring Unit (PMU)' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

| FILTER_INTID_SPAN | Meaning |
| --- | --- |
| 0b0 | GIC_PMEVFILTR\<n\>.ID filters INTID.ID on an exact match. |
| 0b1 | GIC_PMEVFILTR\<n\>.ID filters INTID.ID on a range of values. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FILTER_INTID, bit [59] when GIC_PMEVTYPER<n>.FS == '1'

Controls whether filtering using INTID is enabled.

When an event is selected that does not support filtering on INTID, this field is **RES0** and has no impact on the counted events.

| FILTER_INTID | Meaning |
| --- | --- |
| 0b0 | Count interrupt events for all INTIDs. |
| 0b1 | Count interrupt events that match the GIC_PMEVFILTR\<n\>.INTID filter programming. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FILTER_RW, bits [58:57] when GIC_PMEVTYPER<n>.FS == '1'

Controls whether counting of events is filtered based on whether they are read or write events.

When an event is selected that does not support filtering on reads or writes, this field is **RES0** and has no impact on the counted events.

| FILTER_RW | Meaning |
| --- | --- |
| 0b00 | Both read and write events are counted. |
| 0b01 | Only read events are counted. |
| 0b10 | Only write events are counted. |

Values not defined are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FILTER_SRC_PE, bit [56] when GIC_PMEVTYPER<n>.FS == '1'

Controls whether filtering of PE commands using source PE IAFFID is enabled.

When an event is selected that does not support filtering on source PE IAFFID, this field is **RES0** and has no impact on the counted events.

| FILTER_SRC_PE | Meaning |
| --- | --- |
| 0b0 | Count PE commands from all PEs. |
| 0b1 | Count PE commands sent from PEs whose IAFFID match the GIC_PMEVFILTR\<n\>.IAFFID filter value. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [55:16]

Reserved, **RES0**.

#### IAFFID, bits [15:0] when GIC_PMEVTYPER<n>.FS == '1' and FILTER_SRC_PE == 1

When filtering on source PE IAFFID, only PE commands from a PE whose IAFFID matches this value are counted.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x800 + (8 * n)` from GIC_PMU_FRAME

- When PMROOTCR.RA is implemented, an access is Secure, and PMROOTCR.RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When PMROOTCR.RA is implemented, an access is Realm, and PMROOTCR.RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When PMROOTCR.RA is implemented, an access is Non-secure, and PMROOTCR.RA != '011', accesses to this register are **RAZ/WI**.
- When PMSCR.NSRA is implemented, (an access is Non-secure or an access is Realm), and PMSCR.NSRA == '0', accesses to this register are **RAZ/WI**.
- When Register is read-only, accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
