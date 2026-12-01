# TRCCLAIMCLR — Trace Claim Tag Clear Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcclaimclr.html)

In conjunction with [TRCCLAIMSET](ext-trcclaimset.md), provides Claim Tag bits that can be separately set and cleared to indicate whether functionality is in use by a debug agent.

For additional information, see the CoreSight Architecture Specification.

### Configuration

External register TRCCLAIMCLR bits [31:0] are architecturally mapped to AArch64 System register [TRCCLAIMCLR[31:0]](AArch64-trcclaimclr.md).

External register TRCCLAIMCLR bits [31:0] are architecturally mapped to AArch64 System register [TRCCLAIMSET[31:0]](AArch64-trcclaimset.md).

External register TRCCLAIMCLR bits [31:0] are architecturally mapped to External register [TRCCLAIMSET[31:0]](ext-trcclaimset.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCLAIMCLR are **RES0**.

### Attributes

TRCCLAIMCLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | CLR[31] |
| `[30]` | CLR[30] |
| `[29]` | CLR[29] |
| `[28]` | CLR[28] |
| `[27]` | CLR[27] |
| `[26]` | CLR[26] |
| `[25]` | CLR[25] |
| `[24]` | CLR[24] |
| `[23]` | CLR[23] |
| `[22]` | CLR[22] |
| `[21]` | CLR[21] |
| `[20]` | CLR[20] |
| `[19]` | CLR[19] |
| `[18]` | CLR[18] |
| `[17]` | CLR[17] |
| `[16]` | CLR[16] |
| `[15]` | CLR[15] |
| `[14]` | CLR[14] |
| `[13]` | CLR[13] |
| `[12]` | CLR[12] |
| `[11]` | CLR[11] |
| `[10]` | CLR[10] |
| `[9]` | CLR[9] |
| `[8]` | CLR[8] |
| `[7]` | CLR[7] |
| `[6]` | CLR[6] |
| `[5]` | CLR[5] |
| `[4]` | CLR[4] |
| `[3]` | CLR[3] |
| `[2]` | CLR[2] |
| `[1]` | CLR[1] |
| `[0]` | CLR[0] |

#### CLR[<m>], bit [m], for m = 31 to 0

Claim Tag Clear. Indicates the current status of Claim Tag bit \<m\>, and is used to clear Claim Tag bit \<m\> to 0.

| CLR[\<m\>] | Meaning |
| --- | --- |
| 0b0 | On a read: Claim Tag bit \<m\> is not set.<br>On a write: Ignored. |
| 0b1 | On a read: Claim Tag bit \<m\> is set.<br>On a write: Clear Claim tag bit \<m\> to 0. |

The number of Claim Tag bits implemented is indicated in [TRCCLAIMSET](ext-trcclaimset.md).

The reset behavior of this field is:

- On a Trace unit reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When m >= NUM_TRC_CLAIM_TAGS, access to this field is **RAZ/WI**.
- Otherwise, access to this field is **W1C**.

## Accessing TRCCLAIMCLR

#### TRCCLAIMCLR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0xFA4` | TRCCLAIMCLR |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
