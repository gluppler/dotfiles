# IRS_IDR1 — IRS Identification Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_idr1.html)

IRS Identification Register 1. Contains read-only fields with information about the IRS GIC component.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_IDR1 are **RES0**.

### Attributes

IRS_IDR1 is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:23]` | RES0 |
| `[22:20]` | PRI_BITS |
| `[19:16]` | IAFFID_BITS |
| `[15:0]` | PE_CNT |

#### Bits [31:23]

Reserved, **RES0**.

#### PRI_BITS, bits [22:20]

The number of priority bits implemented, minus one.

| PRI_BITS | Meaning |
| --- | --- |
| 0b000 | 1 bit of priority. |
| 0b001 | 2 bits of priority. |
| 0b010 | 3 bits of priority. |
| 0b011 | 4 bits of priority. |
| 0b100 | 5 bits of priority. |

Values not defined above are reserved.

When fewer than 5 bits are implemented, the lower order priority bits are **RES0**.

#### IAFFID_BITS, bits [19:16]

Number of bits of IAFFID supported - 1.

Unimplemented upper bits of IAFFID are **RES0** when sending and receiving commands between a PE and the IRS, and when a level 2 ISTE becomes valid.

#### PE_CNT, bits [15:0]

The number of PEs connected to this IRS.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0004` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
