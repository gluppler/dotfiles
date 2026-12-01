# ERRCIDR3 — Component Identification Register 3

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errcidr3.html)

Provides discovery information about the component.

### Configuration

Implementation of this register is **OPTIONAL**.

ERRCIDR3 is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRCIDR3 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | PRMBL_3 |

#### Bits [31:8]

Reserved, **RES0**.

#### PRMBL_3, bits [7:0]

Component identification preamble, segment 3.

Reads as `0xB1`.

Access to this field is **RO**.

## Accessing ERRCIDR3

This section shows the offset of ERRCIDR3 when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRCIDR3.

#### ERRCIDR3 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xFFC` | ERRCIDR3 |

Accesses to this register are **RO**.
