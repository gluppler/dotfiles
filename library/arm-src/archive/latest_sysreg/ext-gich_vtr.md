# GICH_VTR — Virtual Type Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gich_vtr.html)

Indicates the number of implemented virtual priority bits and List registers.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented and EL2 is implemented. Otherwise, direct accesses to GICH_VTR are **RES0**.

This register is available when the GIC implementation supports interrupt virtualization.

### Attributes

GICH_VTR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:29]` | PRIbits |
| `[28:26]` | PREbits |
| `[25:23]` | IDbits |
| `[22]` | SEIS |
| `[21]` | A3V |
| `[20:5]` | RES0 |
| `[4:0]` | ListRegs |

#### PRIbits, bits [31:29]

The number of virtual priority bits implemented, minus one.

An implementation must implement at least 32 levels of virtual priority (5 priority bits).

#### PREbits, bits [28:26]

The number of virtual preemption bits implemented, minus one.

An implementation must implement at least 32 levels of virtual preemption priority (5 preemption bits).

The value of this field must be less than or equal to the value of GICH_VTR.PRIbits.

#### IDbits, bits [25:23]

The number of virtual interrupt identifier bits supported:

| IDbits | Meaning |
| --- | --- |
| 0b000 | 16 bits. |
| 0b001 | 24 bits. |

All other values are reserved.

#### SEIS, bit [22]

SEI support. Indicates whether the virtual CPU interface supports generation of SEIs:

| SEIS | Meaning |
| --- | --- |
| 0b0 | The virtual CPU interface logic does not support generation of SEIs. |
| 0b1 | The virtual CPU interface logic supports generation of SEIs. |

#### A3V, bit [21]

Affinity 3 valid. Possible values are:

| A3V | Meaning |
| --- | --- |
| 0b0 | The virtual CPU interface logic only supports zero values of the Aff3 field in [ICC_SGI0R_EL1](AArch64-icc_sgi0r_el1.md), [ICC_SGI1R_EL1](AArch64-icc_sgi1r_el1.md), and [ICC_ASGI1R_EL1](AArch64-icc_asgi1r_el1.md). |
| 0b1 | The virtual CPU interface logic supports nonzero values of the Aff3 field in [ICC_SGI0R_EL1](AArch64-icc_sgi0r_el1.md), [ICC_SGI1R_EL1](AArch64-icc_sgi1r_el1.md), and [ICC_ASGI1R_EL1](AArch64-icc_asgi1r_el1.md). |

#### Bits [20:5]

Reserved, **RES0**.

#### ListRegs, bits [4:0]

The number of implemented List registers, minus one.

## Accessing GICH_VTR

This register is used only when System register access is not enabled. When System register access is enabled:

- For AArch32 implementations, [ICH_VTR](AArch32-ich_vtr.md) provides equivalent functionality.
- For AArch64 implementations, [ICH_VTR_EL2](AArch64-ich_vtr_el2.md) provides equivalent functionality.

#### GICH_VTR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC Virtual interface control | `0x0004` | GICH_VTR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RO**.
- When an access is Secure, accesses to this register are **RO**.
- When an access is Non-secure, accesses to this register are **RO**.
