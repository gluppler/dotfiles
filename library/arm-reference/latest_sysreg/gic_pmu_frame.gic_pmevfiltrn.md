# GIC_PMEVFILTR<n>, n = 0 - 63 — GIC PMU Event Filter Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/gic_pmu_frame.gic_pmevfiltrn.html)

GIC PMU Event Filter Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to GIC_PMEVFILTR\<n\> are **RES0**.

### Attributes

GIC_PMEVFILTR\<n\> is a 64-bit register.

This register is part of the [GIC_PMU_FRAME](gic_pmu_frame.md) block.

## Field descriptions

### When GIC_PMEVTYPER<n>.PMEVTYPE IN {'01x'}:

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:32]` | EVENT_ID |
| `[31:0]` | DEVICE_ID |

#### Bits [63:48]

Reserved, **RES0**.

#### EVENT_ID, bits [47:32]

When filtering by EventID, the EventIDs that match this value are counted.

When GIC_PMEVFILT2R\<n\>.FILTER_EID is 0, this field is IGNORED.

When GIC_PMEVFILT2R\<n\>.FILTER_EID is 1, GIC_PMEVFILT2R\<n\>.FILTER_EID_SPAN controls how the EventID is matched against this value.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### DEVICE_ID, bits [31:0]

When filtering by DeviceID, the DeviceIDs that match this value are counted.

When GIC_PMEVFILT2R\<n\>.FILTER_DID is 0, this field is IGNORED.

When GIC_PMEVFILT2R\<n\>.FILTER_DID is 1, GIC_PMEVFILT2R\<n\>.FILTER_DID_SPAN controls how the DeviceID is matched against this value.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

### When GIC_PMEVTYPER<n>.PMEVTYPE IN {'00x'}:

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:32]` | VM_ID |
| `[31:29]` | TYPE |
| `[28:24]` | RES0 |
| `[23:0]` | ID |

#### Bits [63:48]

Reserved, **RES0**.

#### VM_ID, bits [47:32] when GIC_PMEVFILT2R<n>.FILTER_VM_ID == '1'

When filtering on VM_ID only events that are translated to virtual interrupt events matching this VM_ID are counted.

When an event is selected that does not support filtering on VM ID, this field is **RES0** and has no impact on the counted events.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TYPE, bits [31:29] when GIC_PMEVFILT2R<n>.FILTER_INTID == '1'

Type of the interrupt.

When an event is selected that does not support filtering on INTID, this field is **RES0** and has no impact on the counted events.

| TYPE | Meaning |
| --- | --- |
| 0b010 | LPI |
| 0b011 | SPI |

All other values are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [28:24]

Reserved, **RES0**.

#### ID, bits [23:0] when GIC_PMEVFILT2R<n>.FILTER_INTID == '1'

The ID of the interrupt.

ID and TYPE together form an INTID.

The monitored IRS may implement fewer than 24 bits of ID. Unimplemented upper bits are **RES0**.

When GIC_PMEVFILT2R\<n\>.FILTER_INTID is 1, GIC_PMEVFILT2R\<n\>.FILTER_INTID_SPAN controls how the INTID is matched against this value.

When an event is selected that does not support filtering on INTID, this field is **RES0** and has no impact on the counted events.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xA00 + (8 * n)` from GIC_PMU_FRAME

- When PMROOTCR.RA is implemented, an access is Secure, and PMROOTCR.RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When PMROOTCR.RA is implemented, an access is Realm, and PMROOTCR.RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When PMROOTCR.RA is implemented, an access is Non-secure, and PMROOTCR.RA != '011', accesses to this register are **RAZ/WI**.
- When PMSCR.NSRA is implemented, (an access is Non-secure or an access is Realm), and PMSCR.NSRA == '0', accesses to this register are **RAZ/WI**.
- When Register is read-only, accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
