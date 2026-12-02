# ERRCIDR1 — Component Identification Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errcidr1.html)

Provides discovery information about the component.

### Configuration

Implementation of this register is **OPTIONAL**.

ERRCIDR1 is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRCIDR1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | CLASS |
| `[3:0]` | PRMBL_1 |

#### Bits [31:8]

Reserved, **RES0**.

#### CLASS, bits [7:4]

Component class.

| CLASS | Meaning |
| --- | --- |
| 0b1111 | Generic peripheral with **IMPLEMENTATION DEFINED** register layout. |

Other values are defined by the CoreSight Architecture.

This field reads as `0xF`.

Access to this field is **RO**.

#### PRMBL_1, bits [3:0]

Component identification preamble, segment 1.

Reads as `0b0000`.

Access to this field is **RO**.

## Accessing ERRCIDR1

This section shows the offset of ERRCIDR1 when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRCIDR1.

#### ERRCIDR1 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xFF4` | ERRCIDR1 |

Accesses to this register are **RO**.
