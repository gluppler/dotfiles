# IRS_IDR0 — IRS Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_idr0.html)

IRS Identification Register 0. Contains read-only fields with information about the IRS GIC component.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_IDR0 are **RES0**.

### Attributes

IRS_IDR0 is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | IRSID |
| `[15]` | RES0 |
| `[14]` | INTCFG |
| `[13]` | MPAM2 |
| `[12]` | SWE |
| `[11]` | MPAM |
| `[10]` | MEC |
| `[9]` | SETLPI |
| `[8]` | VIRT_ONE_N |
| `[7]` | ONE_N |
| `[6]` | VIRT |
| `[5:2]` | PA_RANGE |
| `[1:0]` | INT_DOM |

#### IRSID, bits [31:16]

Unique identifier for this IRS in the system.

This value is the same across all Interrupt Domains for this IRS.

#### Bit [15]

Reserved, **RES0**.

#### INTCFG, bit [14]

IRS register for interrupt configuration support.

| INTCFG | Meaning |
| --- | --- |
| 0b0 | The IRS interrupt configuration register interface is not supported. |
| 0b1 | The IRS interrupt configuration register interface is supported. |

#### MPAM2, bit [13]

Memory Partitioning And Monitoring (MPAM) 2 support.

| MPAM2 | Meaning |
| --- | --- |
| 0b0 | MPAMv2.0 is not supported. |
| 0b1 | MPAMv2.0 is supported. |

Support for MPAMv2.0 is optional.

If MPAMv2.0 is supported, MPAMv1.x is not supported.

#### SWE, bit [12]

Software error reporting support in the Interrupt Domain.

| SWE | Meaning |
| --- | --- |
| 0b0 | Software error reporting is not supported. |
| 0b1 | Software error reporting is supported. |

Support for Software error reporting is optional.

#### MPAM, bit [11]

Memory Partitioning And Monitoring (MPAM) 1.x support.

| MPAM | Meaning |
| --- | --- |
| 0b0 | MPAMv1.x is not supported. |
| 0b1 | MPAMv1.x is supported. |

Support for MPAMv1.x is optional.

If MPAMv1.x is supported, MPAMv2.0 is not supported.

#### MEC, bit [10] when IRS_IDR0.INT_DOM == '11'

Support for Memory Encryption Contexts (MEC) for the Realm Interrupt Domain.

| MEC | Meaning |
| --- | --- |
| 0b0 | Memory Encryption Contexts are not supported. |
| 0b1 | Memory Encryption Contexts are supported. |

Support for MEC is optional.

#### Otherwise

Reserved, **RES0**.

#### SETLPI, bit [9] when IRS_IDR2.LPI == '1'

Whether the IRS implements the IRS SETLPI register.

The IRS SETLPI register allows an MSI to set a physical LPI Pending without translation by an ITS.

| SETLPI | Meaning |
| --- | --- |
| 0b0 | The IRS does not implement the IRS SETLPI register. |
| 0b1 | The IRS implements the IRS SETLPI register. |

#### Otherwise

Reserved, **RES0**.

#### VIRT_ONE_N, bit [8]

Whether virtual 1ofN is supported.

| VIRT_ONE_N | Meaning |
| --- | --- |
| 0b0 | Virtual 1ofN is not supported. |
| 0b1 | Virtual 1ofN is supported. |

This field is **RES0**, if any of the following are true:

- Virt is 0.
- ONE_N is 0.

#### ONE_N, bit [7]

| ONE_N | Meaning |
| --- | --- |
| 0b0 | 1ofN is not supported. |
| 0b1 | 1ofN is supported. |

#### VIRT, bit [6]

This field is **RES0** for the EL3 Interrupt Domain

| VIRT | Meaning |
| --- | --- |
| 0b0 | Virtualization is not supported. |
| 0b1 | Virtualization is supported. |

#### PA_RANGE, bits [5:2]

Physical Address range supported.

The physical address range corresponds to the system physical address size.

The value of this field is the same for all Interrupt Domains across all IRSs in the system.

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

The Interrupt Domain that the register frame containing this register controls.

| INT_DOM | Meaning |
| --- | --- |
| 0b00 | Secure |
| 0b01 | Non-secure |
| 0b10 | EL3 |
| 0b11 | Realm |

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0000` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
