# GITS_CWRITER — ITS Write Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_cwriter.html)

Specifies the offset from [GITS_CBASER](ext-gits_cbaser.md) where software writes the next ITS command.

### Configuration

Bits [63:32] and bits [31:0] are accessible separately.

### Attributes

GITS_CWRITER is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:20]` | RES0 |
| `[19:5]` | Offset |
| `[4:1]` | RES0 |
| `[0]` | Retry |

#### Bits [63:20]

Reserved, **RES0**.

#### Offset, bits [19:5]

Bits [19:5] of the offset from [GITS_CBASER](ext-gits_cbaser.md). Bits [4:0] of the offset are zero.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [4:1]

Reserved, **RES0**.

#### Retry, bit [0]

Writing this bit has the following effects:

| Retry | Meaning |
| --- | --- |
| 0b0 | No effect on the processing commands by the ITS. |
| 0b1 | Restarts the processing of commands by the ITS if it stalled because of a command error.<br>If the processing of commands is not stalled because of a command error, writing 1 to this bit has no effect. |

When read, this bit is **RES0**.

#### Additional information

For more information, see 'The ITS command interface' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

If GITS_CWRITER is written with a value outside of the valid range specified by [GITS_CBASER](ext-gits_cbaser.md).Physical_Address and [GITS_CBASER](ext-gits_cbaser.md).Size, behavior is a **CONSTRAINED UNPREDICTABLE** choice, as follows:

- The command queue is considered invalid, and no further commands are processed until GITS_CWRITER is written with a value that is in the valid range.
- The value is treated as a valid **UNKNOWN** value.

An implementation might choose to report a system error in an **IMPLEMENTATION DEFINED** manner.

## Accessing GITS_CWRITER

#### GITS_CWRITER can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC ITS control | `0x0088` | GITS_CWRITER |

Accesses to this register are **RW**.
