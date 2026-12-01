# ERRGSR<m>, n = 0 - 13 — Error Group <m> Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errgsrm.html)

Shows the status for the records in the group.

### Configuration

This register is present only when FEAT_RASSAv1 is implemented. Otherwise, direct accesses to ERRGSR\<m\> are **RES0**.

ERRGSR is implemented only as part of a memory-mapped group of error records.

If FEAT_RASSA_4KB_GRP is implemented, then a single ERRGSR register is implemented.

### Attributes

ERRGSR\<m\> is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | S63 |
| `[62]` | S62 |
| `[61]` | S61 |
| `[60]` | S60 |
| `[59]` | S59 |
| `[58]` | S58 |
| `[57]` | S57 |
| `[56]` | S56 |
| `[55]` | S55 |
| `[54]` | S54 |
| `[53]` | S53 |
| `[52]` | S52 |
| `[51]` | S51 |
| `[50]` | S50 |
| `[49]` | S49 |
| `[48]` | S48 |
| `[47]` | S47 |
| `[46]` | S46 |
| `[45]` | S45 |
| `[44]` | S44 |
| `[43]` | S43 |
| `[42]` | S42 |
| `[41]` | S41 |
| `[40]` | S40 |
| `[39]` | S39 |
| `[38]` | S38 |
| `[37]` | S37 |
| `[36]` | S36 |
| `[35]` | S35 |
| `[34]` | S34 |
| `[33]` | S33 |
| `[32]` | S32 |
| `[31]` | S31 |
| `[30]` | S30 |
| `[29]` | S29 |
| `[28]` | S28 |
| `[27]` | S27 |
| `[26]` | S26 |
| `[25]` | S25 |
| `[24]` | S24 |
| `[23]` | S23 |
| `[22]` | S22 |
| `[21]` | S21 |
| `[20]` | S20 |
| `[19]` | S19 |
| `[18]` | S18 |
| `[17]` | S17 |
| `[16]` | S16 |
| `[15]` | S15 |
| `[14]` | S14 |
| `[13]` | S13 |
| `[12]` | S12 |
| `[11]` | S11 |
| `[10]` | S10 |
| `[9]` | S9 |
| `[8]` | S8 |
| `[7]` | S7 |
| `[6]` | S6 |
| `[5]` | S5 |
| `[4]` | S4 |
| `[3]` | S3 |
| `[2]` | S2 |
| `[1]` | S1 |
| `[0]` | S0 |

#### S<n>, bit [n], for n = 63 to 0

If FEAT_RASSA_4KB_GRP is implemented, the status for error record \<n\>. A read-only copy of [ERR\<n\>STATUS](ext-errnstatus.md).V.

If FEAT_RASSA_16KB_GRP is implemented or FEAT_RASSA_64KB_GRP is implemented, the status for error record <m×64+n>. A read-only copy of [ERR<m×64+n>STATUS](ext-errnstatus.md).V.

| S\<n\> | Meaning |
| --- | --- |
| 0b0 | No error. |
| 0b1 | One or more errors. |

Accessing this field has the following behavior:

- Access to this field is ****RES0**** if all the following are true:
  - FEAT_RASSA_4KB_GRP is implemented.
  - n >= 56.
- Access to this field is ****RES0**** if all the following are true:
  - FEAT_RASSA_4KB_GRP is implemented.
  - FEAT_RASSA_PFG is implemented by any error record in the group.
  - FEAT_RASSA_PFG_GRP is not implemented.
  - n >= 24.
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_RASSA_4KB_GRP is implemented.
  - error record n is not implemented.
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_RASSA_16KB_GRP is implemented or FEAT_RASSA_64KB_GRP is implemented.
  - error record (m * 64) + n is not implemented.
- Access to this field is **RAZ/WI** if all the following are true:
  - RAS System Architecture v2 is not implemented.
  - error record n does not support this type of reporting.
- Otherwise, access to this field is **RO**.

## Accessing ERRGSR<m>

This section shows the offset of ERRGSR when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRGSR\<n\>.

#### ERRGSR<m> can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xE00` + (64 * m) | ERRGSR\<m\> |

Accesses to this register are **RO**.
