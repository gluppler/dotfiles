# CTIPIDR6 — CTI Peripheral Identification Register 6

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctipidr6.html)

Provides information to identify a CTI component.

For more information, see 'About the Peripheral identification scheme'.

### Configuration

CTIPIDR6 is in the Debug power domain.

This register is present only when FEAT_CTI_PIDR is implemented. Otherwise, direct accesses to CTIPIDR6 are **RES0**.

### Attributes

CTIPIDR6 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing CTIPIDR6

#### CTIPIDR6 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFD8` | CTIPIDR6 |

Accesses to this register are **RO**.
