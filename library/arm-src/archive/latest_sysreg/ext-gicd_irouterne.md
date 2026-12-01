# GICD_IROUTER<n>E, n = 0 - 1023 — Interrupt Routing Registers (Extended SPI Range)

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_irouterne.html)

When affinity routing is enabled, provides routing information for the corresponding SPI in the extended SPI range.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GICD_IROUTER\<n\>E are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==0, these registers are **RES0**.

When [GICD_TYPER](ext-gicd_typer.md).ESPI==1, the number of implemented GICD_IROUTER\<n\>E registers is ((([GICD_TYPER](ext-gicd_typer.md).ESPI_range+1)*32)-1). Registers are numbered from 0.

### Attributes

GICD_IROUTER\<n\>E is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:40]` | RES0 |
| `[39:32]` | Aff3 |
| `[31]` | Interrupt_Routing_Mode |
| `[30:24]` | RES0 |
| `[23:16]` | Aff2 |
| `[15:8]` | Aff1 |
| `[7:0]` | Aff0 |

#### Bits [63:40]

Reserved, **RES0**.

#### Aff3, bits [39:32]

Affinity level 3.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Interrupt_Routing_Mode, bit [31]

Interrupt Routing Mode. Defines how SPIs are routed in an affinity hierarchy:

| Interrupt_Routing_Mode | Meaning |
| --- | --- |
| 0b0 | Interrupts routed to the PE specified by a.b.c.d. In this routing, a, b, c, and d are the values of fields Aff3, Aff2, Aff1, and Aff0 respectively. |
| 0b1 | Interrupts routed to any PE defined as a participating node. |

If GICD_IROUTER\<n\>E.IRM == 0 and the affinity path does not correspond to an implemented PE, then if the corresponding interrupt becomes pending behavior is **CONSTRAINED UNPREDICTABLE**:

- The interrupt is not forwarded to any PE, direct reads return the written value
- The affinity path is treated as an **UNKNOWN** implemented PE, direct reads return the **UNKNOWN** implemented PE
- The affinity path is treated as an **UNKNOWN** implemented PE, direct reads return the written value

When [GICD_TYPER](ext-gicd_typer.md).No1N is 1, 1 of N distribution is not supported. Setting this field to 1 is **CONSTRAINED UNPREDICTABLE**, the permitted behaviors are:

- The field behaves as if set to 0 for all purposes.
- The field behaves as if set to 0 for all purposes other than a direct-read of the register.
- The interrupt is treated as not targeting any PE.

When this bit is set to 1, GICD_IROUTER\<n\>E.{Aff3, Aff2, Aff1, Aff0} are **UNKNOWN**.

> An implementation might choose to make the Aff\<n\> fields RO when this field is 1.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:24]

Reserved, **RES0**.

#### Aff2, bits [23:16]

Affinity level 2.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Aff1, bits [15:8]

Affinity level 1.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Aff0, bits [7:0]

Affinity level 0.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Additional information

For an SPI with INTID m:

- The corresponding GICD_IROUTER\<n\>E register number, n, is given by n = m.
- The offset of the GICD_IROUTER\<n\>E register is `0x6000` + 8n.

## Accessing GICD_IROUTER<n>E

When affinity routing is not enabled for the Security state of an interrupt in GICD_IROUTER\<n\>E, the register is **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, a register that corresponds to a Group 0 or Secure Group 1 interrupt is RAZ/WI to Non-secure accesses.

Bits corresponding to unimplemented interrupts are RAZ/WI.

#### GICD_IROUTER<n>E can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x8000` + (8 * n) | GICD_IROUTER\<n\>E |

Accesses to this register are **RW**.
