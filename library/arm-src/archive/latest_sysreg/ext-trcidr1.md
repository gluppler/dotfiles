# TRCIDR1 — Trace ID Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcidr1.html)

Returns the tracing capabilities of the trace unit.

### Configuration

External register TRCIDR1 bits [31:0] are architecturally mapped to AArch64 System register [TRCIDR1[31:0]](AArch64-trcidr1.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR1 are **RES0**.

### Attributes

TRCIDR1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | DESIGNER |
| `[23:16]` | RES0 |
| `[15:12]` | RES1 |
| `[11:8]` | TRCARCHMAJ |
| `[7:4]` | TRCARCHMIN |
| `[3:0]` | REVISION |

#### DESIGNER, bits [31:24]

Indicates which company designed the trace unit. The permitted values of this field are the same as [MIDR_EL1](AArch64-midr_el1.md).Implementer.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bits [23:16]

Reserved, **RES0**.

#### Bits [15:12]

Reserved, **RES1**.

#### TRCARCHMAJ, bits [11:8]

Major architecture version.

| TRCARCHMAJ | Meaning |
| --- | --- |
| 0b1111 | If both TRCIDR1.TRCARCHMAJ and TRCIDR1.TRCARCHMIN == `0xF` then refer to [TRCDEVARCH](ext-trcdevarch.md). |

All other values are reserved.

This field reads as `0b1111`.

Access to this field is **RO**.

#### TRCARCHMIN, bits [7:4]

Minor architecture version.

| TRCARCHMIN | Meaning |
| --- | --- |
| 0b1111 | If both TRCIDR1.TRCARCHMAJ and TRCIDR1.TRCARCHMIN == `0xF` then refer to [TRCDEVARCH](ext-trcdevarch.md). |

All other values are reserved.

This field reads as `0b1111`.

Access to this field is **RO**.

#### REVISION, bits [3:0]

Implementation revision.

Returns an **IMPLEMENTATION DEFINED** value that identifies the revision of the trace unit.

Arm deprecates any use of this field and recommends that implementations set this field to zero.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing TRCIDR1

#### TRCIDR1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x1E4` | TRCIDR1 |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
