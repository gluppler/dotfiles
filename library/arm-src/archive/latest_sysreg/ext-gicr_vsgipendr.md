# GICR_VSGIPENDR — Redistributor virtual SGI pending state register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_vsgipendr.html)

Requests the pending state of virtual SGIs for a specified vPE.

### Configuration

This register is present only when GICv4.1 is implemented. Otherwise, direct accesses to GICR_VSGIPENDR are **RES0**.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_VSGIPENDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Busy |
| `[30:16]` | RES0 |
| `[15:0]` | Pending |

#### Busy, bit [31]

ID of target vPEID

| Busy | Meaning |
| --- | --- |
| 0b0 | Query of virtual SGI state not in progress. |
| 0b1 | Query of virtual SGI state in progress. |

#### Bits [30:16]

Reserved, **RES0**.

#### Pending, bits [15:0]

Pending state of virtual SGIs for requested vPEID.

This field is **UNKNOWN** when [GICR_VSGIPENDR](ext-gicr_vsgipendr.md).Busy == 1

## Accessing GICR_VSGIPENDR

#### GICR_VSGIPENDR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | VLPI_base | `0x0088` | GICR_VSGIPENDR |

Accesses to this register are **RO**.
