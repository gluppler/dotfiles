# ERRCIDR0 — Component Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errcidr0.html)

Provides discovery information about the component.

### Configuration

Implementation of this register is **OPTIONAL**.

ERRCIDR0 is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRCIDR0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | PRMBL_0 |

#### Bits [31:8]

Reserved, **RES0**.

#### PRMBL_0, bits [7:0]

Component identification preamble, segment 0.

Reads as `0x0D`.

Access to this field is **RO**.

## Accessing ERRCIDR0

This section shows the offset of ERRCIDR0 when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRCIDR0.

#### ERRCIDR0 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xFF0` | ERRCIDR0 |

Accesses to this register are **RO**.
