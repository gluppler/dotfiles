# MIDR_EL1 — Main ID Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-midr_el1.html)

Provides identification information for the PE, including an implementer code for the device and a device ID number.

### Configuration

External register MIDR_EL1 bits [31:0] are architecturally mapped to AArch64 System register [MIDR_EL1[31:0]](AArch64-midr_el1.md).

External register MIDR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [MIDR[31:0]](AArch32-midr.md).

The power domain of MIDR_EL1 is **IMPLEMENTATION DEFINED**.

### Attributes

MIDR_EL1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | Implementer |
| `[23:20]` | Variant |
| `[19:16]` | Architecture |
| `[15:4]` | PartNum |
| `[3:0]` | Revision |

#### Implementer, bits [31:24]

The Implementer code. This field must hold an implementer code that has been assigned by Arm.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Implementer | Meaning |
| --- | --- |
| 0x00 | Reserved for software use. |
| 0x41 | Arm Limited. |
| 0x42 | Broadcom Corporation. |
| 0x43 | Cavium Inc. |
| 0x44 | Digital Equipment Corporation. |
| 0x46 | Fujitsu Ltd. |
| 0x49 | Infineon Technologies AG. |
| 0x4D | Motorola or Freescale Semiconductor Inc. |
| 0x4E | NVIDIA Corporation. |
| 0x50 | Applied Micro Circuits Corporation. |
| 0x51 | Qualcomm Inc. |
| 0x56 | Marvell International Ltd. |
| 0x69 | Intel Corporation. |
| 0xC0 | Ampere Computing. |

Arm can assign codes that are not published in this manual. All values not assigned by Arm are reserved and must not be used.

Access to this field is **RO**.

#### Variant, bits [23:20]

Variant number. Typically, this field is used to distinguish between different product variants, or major revisions of a product.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Architecture, bits [19:16]

Architecture version.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Architecture | Meaning |
| --- | --- |
| 0b0001 | Armv4. |
| 0b0010 | Armv4T. |
| 0b0011 | Armv5 (obsolete). |
| 0b0100 | Armv5T. |
| 0b0101 | Armv5TE. |
| 0b0110 | Armv5TEJ. |
| 0b0111 | Armv6. |
| 0b1111 | Architectural features are individually identified in the ID_* registers. |

All other values are reserved.

Access to this field is **RO**.

#### PartNum, bits [15:4]

Primary Part Number for the device.

On processors implemented by Arm, if the top four bits of the primary part number are `0x0` or `0x7`, the variant and architecture are encoded differently.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Revision, bits [3:0]

Revision number for the device.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing MIDR_EL1

#### MIDR_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xD00` | MIDR_EL1 |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register are **IMPDEF**.
- Otherwise, accesses to this register are **RO**.
