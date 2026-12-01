# AMROOTCR — Activity Monitors Root Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amrootcr.html)

Control register for Root, Realm, Secure, and Non-secure access to External AMU registers.

### Configuration

It is **IMPLEMENTATION DEFINED** whether AMROOTCR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMU_EXTACR is implemented and FEAT_RME is implemented. Otherwise, direct accesses to AMROOTCR are **RES0**.

### Attributes

AMROOTCR is a 64-bit register.

This register is part of the [AMU](amu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | IMPL |
| `[30:7]` | RES0 |
| `[6:4]` | RA |
| `[3:0]` | RES0 |

#### Bits [63:32]

Reserved, **RES0**.

#### IMPL, bit [31]

| IMPL | Meaning |
| --- | --- |
| 0b1 | Indicates AMROOTCR is present. |

Access to this field is **RAO/WI**.

#### Bits [30:7]

Reserved, **RES0**.

#### RA, bits [6:4]

Register Access to all External Activity Monitors registers.

| RA | Meaning |
| --- | --- |
| 0b000 | Root register access is enabled. Access from other address spaces is disabled, meaning accesses to all External AMU registers are RAZ/WI. |
| 0b001 | Root and Realm register access is enabled. Access from other address spaces is disabled, meaning accesses to all External AMU registers are RAZ/WI. |
| 0b010 | Root and Secure register access is enabled. Access from other address spaces is disabled, meaning accesses to all External AMU registers are RAZ/WI. |
| 0b011 | Root, Secure, Non-secure and Realm register access is enabled. |

Other values are reserved.

For the CoreSight management registers, `0xFA8` to `0xFFC`, it is **IMPLEMENTATION DEFINED** whether these registers are RO or RAZ/WI when register access is disabled by this field.

#### Bits [3:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xE48` from AMU

- When an access is Root, accesses to this register are **RW**.
- Otherwise, accesses to this register are **RAZ/WI**.
