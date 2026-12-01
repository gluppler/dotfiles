# GICD_TYPER2 — Interrupt Controller Type Register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_typer2.html)

Provides information about which features the GIC implementation supports.

### Configuration

When [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, this register is Common.

### Attributes

GICD_TYPER2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:9]` | RES0 |
| `[8]` | nASSGIcap |
| `[7]` | VIL |
| `[6:5]` | RES0 |
| `[4:0]` | VID |

#### Bits [31:9]

Reserved, **RES0**.

#### nASSGIcap, bit [8]

Indicates whether SGIs can be configured to not have an active state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| nASSGIcap | Meaning |
| --- | --- |
| 0b0 | SGIs have an active state. |
| 0b1 | SGIs can be globally configured not to have an active state. |

This bit is **RES0** on implementations that support two Security states.

Access to this field is **RO**.

#### VIL, bit [7] when GICv4.1 is implemented

Indicates whether 16 bits of vPEID are implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| VIL | Meaning |
| --- | --- |
| 0b0 | GIC supports 16-bit vPEID. |
| 0b1 | GIC supports GICD_TYPER2.VID + 1 bits of vPEID. |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [6:5]

Reserved, **RES0**.

#### VID, bits [4:0] when GICD_TYPER2.VIL == '1'

The number of bits vPEID.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| VID | Meaning |
| --- | --- |
| 0b00000..0b01111 | The number of vPEID bits implemented, minus one. |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Accessing GICD_TYPER2

#### GICD_TYPER2 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x000C` | GICD_TYPER2 |

Accesses to this register are **RO**.
