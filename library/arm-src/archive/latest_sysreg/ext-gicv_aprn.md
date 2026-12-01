# GICV_APR<n>, n = 0 - 3 — Virtual Machine Active Priorities Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicv_aprn.html)

Provides information about interrupt active priorities.

These registers correspond to the physical CPU interface registers [GICC_APR\<n\>](ext-gicc_aprn.md).

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented and EL2 is implemented. Otherwise, direct accesses to GICV_APR\<n\> are **RES0**.

When System register access is disabled for EL2, these registers access [GICH_APR\<n\>](ext-gich_aprn.md), and all active priorities for virtual machines are held in [GICH_APR\<n\>](ext-gich_aprn.md) regardless of interrupt group.

When System register access is enabled for EL2, these registers access [ICH_AP1R\<n\>_EL2](AArch64-ich_ap1rn_el2.md), and all active priorities for virtual machines are held in [ICH_AP1R\<n\>_EL2](AArch64-ich_ap1rn_el2.md) regardless of interrupt group.

### Attributes

GICV_APR\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | P31 |
| `[30]` | P30 |
| `[29]` | P29 |
| `[28]` | P28 |
| `[27]` | P27 |
| `[26]` | P26 |
| `[25]` | P25 |
| `[24]` | P24 |
| `[23]` | P23 |
| `[22]` | P22 |
| `[21]` | P21 |
| `[20]` | P20 |
| `[19]` | P19 |
| `[18]` | P18 |
| `[17]` | P17 |
| `[16]` | P16 |
| `[15]` | P15 |
| `[14]` | P14 |
| `[13]` | P13 |
| `[12]` | P12 |
| `[11]` | P11 |
| `[10]` | P10 |
| `[9]` | P9 |
| `[8]` | P8 |
| `[7]` | P7 |
| `[6]` | P6 |
| `[5]` | P5 |
| `[4]` | P4 |
| `[3]` | P3 |
| `[2]` | P2 |
| `[1]` | P1 |
| `[0]` | P0 |

#### P<x>, bit [x], for x = 31 to 0

Provides information about active priorities for the virtual machine.

See [GICH_APR\<n\>](ext-gich_aprn.md) and [ICH_AP1R\<n\>_EL2](AArch64-ich_ap1rn_el2.md) for the correspondence between priorities and bits.

## Accessing GICV_APR<n>

If System register access is not enabled for EL2, these registers access [GICH_APR\<n\>](ext-gich_aprn.md). If System register access is enabled for EL2, these registers access [ICH_AP1R\<n\>_EL2](AArch64-ich_ap1rn_el2.md). All active priority mapped guests are held in the accessed registers, regardless of interrupt group.

#### GICV_APR<n> can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC Virtual CPU interface | `0x00D0` + (4 * n) | GICV_APR\<n\> |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RW**.
- When an access is Secure, accesses to this register are **RW**.
- When an access is Non-secure, accesses to this register are **RW**.
