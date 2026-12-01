# GITS_UMSIR — ITS Unmapped MSI register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_umsir.html)

Provides the DeviceID and EventID of the unmapped MSI that set [GITS_STATUSR](ext-gits_statusr.md).UMSI.

### Configuration

This register is present only when GITS_TYPER.UMSI == '1'. Otherwise, direct accesses to GITS_UMSIR are **RES0**.

### Attributes

GITS_UMSIR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | DeviceID |
| `[31:0]` | EventID |

#### DeviceID, bits [63:32]

DeviceID of MSI that set [GITS_STATUSR](ext-gits_statusr.md).UMSI to 1.

If [GITS_STATUSR](ext-gits_statusr.md).UMSI is 0, this field is **UNKNOWN**.

#### EventID, bits [31:0]

EventID of MSI that set [GITS_STATUSR](ext-gits_statusr.md).UMSI to 1.

If [GITS_STATUSR](ext-gits_statusr.md).UMSI is 0, this field is **UNKNOWN**.

## Accessing GITS_UMSIR

#### GITS_UMSIR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC ITS control | `0x0048` | GITS_UMSIR |

Accesses to this register are **RO**.
