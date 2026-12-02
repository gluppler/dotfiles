# CTIPIDR5 — CTI Peripheral Identification Register 5

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctipidr5.html)

Provides information to identify a CTI component.

For more information, see 'About the Peripheral identification scheme'.

### Configuration

CTIPIDR5 is in the Debug power domain.

This register is present only when FEAT_CTI_PIDR is implemented. Otherwise, direct accesses to CTIPIDR5 are **RES0**.

### Attributes

CTIPIDR5 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing CTIPIDR5

#### CTIPIDR5 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFD4` | CTIPIDR5 |

Accesses to this register are **RO**.
