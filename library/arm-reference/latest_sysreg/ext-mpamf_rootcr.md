# MPAMF_ROOTCR — MPAM Root Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_rootcr.html)

Allows Root software to configure the physical address space to which the MSC feature page is assigned.

### Configuration

The power domain of MPAMF_ROOTCR is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAMv2_MSC is implemented, FEAT_RME is implemented, and MPAMF_IDR.PAS_CFG == '1'. Otherwise, direct accesses to MPAMF_ROOTCR are **RES0**.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_ROOTCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:3]` | RES0 |
| `[2:0]` | PAS_MAP |

#### Bits [31:3]

Reserved, **RES0**.

#### PAS_MAP, bits [2:0]

Controls the physical address space to which the feature page is assigned.

| PAS_MAP | Meaning |
| --- | --- |
| 0b000 | The feature page is assigned to Non-secure physical address space. |
| 0b001 | The feature page is assigned to Secure physical address space. |
| 0b010 | The feature page is assigned to Realm physical address space. |
| 0b011 | The feature page is assigned to Root physical address space. |
| 0b100 | Reserved. |
| 0b101 | Reserved. |
| 0b110 | Reserved. |
| 0b111 | The feature page is not assigned to any physical address space. |

The reset behavior of this field is:

- On a Warm reset, this field resets to the expression `0`.

## Accessing MPAMF_ROOTCR

#### MPAMF_ROOTCR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x2200` |

Accessible as follows:

- When an access is not Root, accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RW**.
