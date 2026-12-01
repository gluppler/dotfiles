# ITS_IDR0 — ITS Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_idr0.html)

ITS Identification Register 0. Contains read-only fields with information about the ITS GIC component.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_IDR0 are **RES0**.

### Attributes

ITS_IDR0 is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | ITSID |
| `[15:10]` | RES0 |
| `[9]` | MPAM2 |
| `[8]` | SWE |
| `[7]` | MPAM |
| `[6]` | MEC |
| `[5:2]` | PA_RANGE |
| `[1:0]` | INT_DOM |

#### ITSID, bits [31:16]

Unique identifier for this ITS in the system.

This value is the same across all Interrupt Domains for this ITS.

#### Bits [15:10]

Reserved, **RES0**.

#### MPAM2, bit [9]

Memory Partitioning And Monitoring (MPAM) 2 support.

| MPAM2 | Meaning |
| --- | --- |
| 0b0 | MPAMv2.0 is not supported. |
| 0b1 | MPAMv2.0 is supported. |

Support for MPAMv2.0 is optional.

If MPAMv2.0 is supported, MPAMv1.x is not supported.

#### SWE, bit [8]

Software error reporting support in the Interrupt Domain.

| SWE | Meaning |
| --- | --- |
| 0b0 | Software error reporting is not supported. |
| 0b1 | Software error reporting is supported. |

Support for Software error reporting is optional.

#### MPAM, bit [7]

Memory Partitioning And Monitoring (MPAM) 1.x support.

| MPAM | Meaning |
| --- | --- |
| 0b0 | MPAMv1.x is not supported. |
| 0b1 | MPAMv1.x is supported. |

Support for MPAMv1.x is optional.

If MPAMv1.x is supported, MPAMv2.0 is not supported.

#### MEC, bit [6] when ITS_IDR0.INT_DOM == '11'

Support for Memory Encryption Contexts (MEC) for the Realm ITS Domain.

| MEC | Meaning |
| --- | --- |
| 0b0 | Memory Encryption Contexts are not supported. |
| 0b1 | Memory Encryption Contexts are supported. |

Support for MEC is optional.

#### Otherwise

Reserved, **RES0**.

#### PA_RANGE, bits [5:2]

Physical Address range supported.

The physical address range corresponds to the system physical address size.

The value of this field is the same for all ITS Domains across all ITSs in the system

| PA_RANGE | Meaning |
| --- | --- |
| 0b0000 | 32 bits, 4GB |
| 0b0001 | 36 bits, 64GB |
| 0b0010 | 40 bits, 1TB |
| 0b0011 | 42 bits, 4TB |
| 0b0100 | 44 bits, 16TB |
| 0b0101 | 48 bits, 256TB |
| 0b0110 | 52 bits, 4PB |
| 0b0111 | 56 bits, 64PB |

All other values are reserved.

#### INT_DOM, bits [1:0]

The ITS Domain that the register frame containing this register controls.

| INT_DOM | Meaning |
| --- | --- |
| 0b00 | Secure |
| 0b01 | Non-secure |
| 0b10 | EL3 |
| 0b11 | Realm |

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0000` from ITS_CONFIG_FRAME

Accesses to this register are **RO**.
