# AMSCR — Activity Monitors Secure Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amscr.html)

Control register for Secure, and Non-secure access to External AMU registers.

### Configuration

It is **IMPLEMENTATION DEFINED** whether AMSCR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMU_EXTACR is implemented and FEAT_RME is not implemented. Otherwise, direct accesses to AMSCR are **RES0**.

### Attributes

AMSCR is a 64-bit register.

This register is part of the [AMU](amu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | IMPL |
| `[30:2]` | RES0 |
| `[1]` | NSRA |
| `[0]` | RES0 |

#### Bits [63:32]

Reserved, **RES0**.

#### IMPL, bit [31]

| IMPL | Meaning |
| --- | --- |
| 0b1 | Indicates AMSCR is present. |

Access to this field is **RAO/WI**.

#### Bits [30:2]

Reserved, **RES0**.

#### NSRA, bit [1]

Register Access to all External Activity Monitors registers.

| NSRA | Meaning |
| --- | --- |
| 0b0 | Non-secure access is disabled, RAZ/WI. |
| 0b1 | Non-Secure access is enabled. |

#### Bit [0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xE40` from AMU

- When an access is Secure, accesses to this register are **RW**.
- Otherwise, accesses to this register are **RAZ/WI**.
