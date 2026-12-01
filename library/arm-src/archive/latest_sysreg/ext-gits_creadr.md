# GITS_CREADR — ITS Read Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_creadr.html)

Specifies the offset from [GITS_CBASER](ext-gits_cbaser.md) where the ITS reads the next ITS command.

### Configuration

This register is cleared to 0 when a value is written to [GITS_CBASER](ext-gits_cbaser.md).

Bits [63:32] and bits [31:0] are accessible separately.

### Attributes

GITS_CREADR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:20]` | RES0 |
| `[19:5]` | Offset |
| `[4:1]` | RES0 |
| `[0]` | Stalled |

#### Bits [63:20]

Reserved, **RES0**.

#### Offset, bits [19:5]

Bits [19:5] of the offset from [GITS_CBASER](ext-gits_cbaser.md). Bits [4:0] of the offset are zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bits [4:1]

Reserved, **RES0**.

#### Stalled, bit [0]

Reports whether the processing of commands is stalled because of a command error.

| Stalled | Meaning |
| --- | --- |
| 0b0 | ITS command queue is not stalled because of a command error. |
| 0b1 | ITS command queue is stalled because of a command error. |

#### Additional information

For more information, see 'The ITS command interface' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

## Accessing GITS_CREADR

#### GITS_CREADR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC ITS control | `0x0090` | GITS_CREADR |

Accesses to this register are **RO**.
