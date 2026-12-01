# TRCCLAIMSET — Trace Claim Tag Set Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcclaimset.html)

In conjunction with [TRCCLAIMCLR](ext-trcclaimclr.md), provides Claim Tag bits that can be separately set and cleared to indicate whether functionality is in use by a debug agent.

For additional information, see the CoreSight Architecture Specification.

### Configuration

External register TRCCLAIMSET bits [31:0] are architecturally mapped to AArch64 System register [TRCCLAIMSET[31:0]](AArch64-trcclaimset.md).

External register TRCCLAIMSET bits [31:0] are architecturally mapped to AArch64 System register [TRCCLAIMCLR[31:0]](AArch64-trcclaimclr.md).

External register TRCCLAIMSET bits [31:0] are architecturally mapped to External register [TRCCLAIMCLR[31:0]](ext-trcclaimclr.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCLAIMSET are **RES0**.

The number of claim tag bits implemented is **IMPLEMENTATION DEFINED**. Arm recommends that implementations support a minimum of four claim tag bits, that is, SET[3:0] reads as `0b1111`.

### Attributes

TRCCLAIMSET is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | SET[31] |
| `[30]` | SET[30] |
| `[29]` | SET[29] |
| `[28]` | SET[28] |
| `[27]` | SET[27] |
| `[26]` | SET[26] |
| `[25]` | SET[25] |
| `[24]` | SET[24] |
| `[23]` | SET[23] |
| `[22]` | SET[22] |
| `[21]` | SET[21] |
| `[20]` | SET[20] |
| `[19]` | SET[19] |
| `[18]` | SET[18] |
| `[17]` | SET[17] |
| `[16]` | SET[16] |
| `[15]` | SET[15] |
| `[14]` | SET[14] |
| `[13]` | SET[13] |
| `[12]` | SET[12] |
| `[11]` | SET[11] |
| `[10]` | SET[10] |
| `[9]` | SET[9] |
| `[8]` | SET[8] |
| `[7]` | SET[7] |
| `[6]` | SET[6] |
| `[5]` | SET[5] |
| `[4]` | SET[4] |
| `[3]` | SET[3] |
| `[2]` | SET[2] |
| `[1]` | SET[1] |
| `[0]` | SET[0] |

#### SET[<m>], bit [m], for m = 31 to 0

Claim Tag Set. Indicates whether Claim Tag bit \<m\> is implemented, and is used to set Claim Tag bit \<m\> to 1.

| SET[\<m\>] | Meaning |
| --- | --- |
| 0b0 | On a read: Claim Tag bit \<m\> is not implemented.<br>On a write: Ignored. |
| 0b1 | On a read: Claim Tag bit \<m\> is implemented.<br>On a write: Set Claim Tag bit \<m\> to 1. |

Accessing this field has the following behavior:

- When m >= NUM_TRC_CLAIM_TAGS, access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RAO/W1S**.

## Accessing TRCCLAIMSET

#### TRCCLAIMSET can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0xFA0` | TRCCLAIMSET |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
