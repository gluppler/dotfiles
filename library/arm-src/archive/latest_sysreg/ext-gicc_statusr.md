# GICC_STATUSR — CPU Interface Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicc_statusr.html)

Provides software with a mechanism to detect:

- Accesses to reserved locations.
- Writes to read-only locations.
- Reads of write-only locations.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented. Otherwise, direct accesses to GICC_STATUSR are **RES0**.

If the GIC implementation supports two Security states this register is Banked to provide Secure and Non-secure copies.

This register is used only when System register access is not enabled. If System register access is enabled, this register is not updated. Equivalent functionality might be provided by appropriate traps and exceptions.

### Attributes

GICC_STATUSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:5]` | RES0 |
| `[4]` | ASV |
| `[3]` | WROD |
| `[2]` | RWOD |
| `[1]` | WRD |
| `[0]` | RRD |

#### Bits [31:5]

Reserved, **RES0**.

#### ASV, bit [4]

Attempted security violation.

| ASV | Meaning |
| --- | --- |
| 0b0 | Normal operation. |
| 0b1 | A Non-secure access to a Secure register has been detected. |

> This bit is not set to 1 for registers where any of the fields are Non-secure.

#### WROD, bit [3]

Write to an RO location.

| WROD | Meaning |
| --- | --- |
| 0b0 | Normal operation. |
| 0b1 | A write to an RO location has been detected. |

When a violation is detected, software must write 1 to this register to reset it.

#### RWOD, bit [2]

Read of a WO location.

| RWOD | Meaning |
| --- | --- |
| 0b0 | Normal operation. |
| 0b1 | A read of a WO location has been detected. |

When a violation is detected, software must write 1 to this register to reset it.

#### WRD, bit [1]

Write to a reserved location.

| WRD | Meaning |
| --- | --- |
| 0b0 | Normal operation. |
| 0b1 | A write to a reserved location has been detected. |

When a violation is detected, software must write 1 to this register to reset it.

#### RRD, bit [0]

Read of a reserved location.

| RRD | Meaning |
| --- | --- |
| 0b0 | Normal operation. |
| 0b1 | A read of a reserved location has been detected. |

When a violation is detected, software must write 1 to this register to reset it.

## Accessing GICC_STATUSR

This is an optional register. If the register is not implemented, the location is RAZ/WI.

If this register is implemented, [GICV_STATUSR](ext-gicv_statusr.md) must also be implemented.

#### GICC_STATUSR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC CPU interface | `0x002C` | GICC_STATUSR (S) |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RW**.
- When an access is Secure, accesses to this register are **RW**.

| Component | Offset | Instance |
| --- | --- | --- |
| GIC CPU interface | `0x002C` | GICC_STATUSR (NS) |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RW**.
- When an access is Non-secure, accesses to this register are **RW**.
