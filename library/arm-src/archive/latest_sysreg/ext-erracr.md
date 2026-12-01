# ERRACR — Access Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-erracr.html)

Controls visibility of error records.

### Configuration

This register is present only when (FEAT_RME is implemented or HaveSecureState()) and FEAT_RASSA_ACR is implemented. Otherwise, direct accesses to ERRACR are **RES0**.

### Attributes

ERRACR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | IMPLEMENTATION DEFINED |
| `[31]` | IMPL |
| `[30:6]` | RES0 |
| `[5:4]` | RLRA |
| `[3:2]` | SRA |
| `[1:0]` | NSRA |

#### IMPLEMENTATION DEFINED, bits [63:32]

**IMPLEMENTATION DEFINED** observation controls. Additional **IMPLEMENTATION DEFINED** access control bits.

#### IMPL, bit [31]

| IMPL | Meaning |
| --- | --- |
| 0b1 | Indicates ERRACR is present. |

Access to this field is **RAO/WI**.

#### Bits [30:6]

Reserved, **RES0**.

#### RLRA, bits [5:4] when FEAT_RME is implemented and the error record group allows configuration of Secure and Realm register accesses

Realm Restricted Access. Controls Realm access to error records and interrupt configuration registers in the error record group.

| RLRA | Meaning |
| --- | --- |
| 0b00 | Realm access is disabled. All error record, ERR\<irq\>CR\<m\>, and [ERRIRQSR](ext-errirqsr.md) registers are RAZ/WI to Realm accesses. |
| 0b01 | Realm read access is enabled. Realm writes are ignored. |
| 0b11 | Realm read/write access is allowed. If the error record group supports MSIs, generated MSIs are always Non-secure. |

All other values are reserved.

This control applies to all error record registers (ERR\<n\>*, including fault injection registers ERR\<n\>PFG* if implemented), and interrupt configuration registers (ERR\<irq\>CR\<m\> and [ERRIRQSR](ext-errirqsr.md), if implemented) in the error record group. The effect on any **IMPLEMENTATION DEFINED** registers is **IMPLEMENTATION DEFINED**.

When Realm access to error records is disabled, a Realm read of [ERRGSR\<m\>](ext-errgsrm.md) will return the error record status for the error records that cannot be accessed.

When Realm access is fully or partially disabled, the effect on Realm accesses to **IMPLEMENTATION DEFINED** registers is **IMPLEMENTATION DEFINED**.

The reset domain and value of this field is **IMPLEMENTATION DEFINED**, and depends on the security policy of the component implementing this register.

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an **IMPLEMENTATION DEFINED** value.
- On a Cold reset, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Otherwise

Reserved, RAZ/WI.

#### SRA, bits [3:2] when HaveSecureState(), FEAT_RME is implemented, and the error record group allows configuration of Secure and Realm register accesses

Secure Restricted Access. Controls Secure access to error records and interrupt configuration registers in the error record group.

| SRA | Meaning |
| --- | --- |
| 0b00 | Secure access is disabled. All error record, ERR\<irq\>CR\<m\>, and [ERRIRQSR](ext-errirqsr.md) registers are RAZ/WI to Secure accesses. |
| 0b01 | Secure read access is enabled. Secure writes are ignored. |
| 0b11 | Secure read/write access is allowed. |

All other values are reserved.

This control applies to all error record registers (ERR\<n\>*, including fault injection registers ERR\<n\>PFG* if implemented), and interrupt configuration registers (ERR\<irq\>CR\<m\> and [ERRIRQSR](ext-errirqsr.md), if implemented) in the error record group. The effect on any **IMPLEMENTATION DEFINED** registers is **IMPLEMENTATION DEFINED**.

When Secure access to error records is disabled, a Secure read of [ERRGSR\<m\>](ext-errgsrm.md) will return the error record status for the error records that cannot be accessed.

When Secure access is fully or partially disabled, the effect on Secure accesses to **IMPLEMENTATION DEFINED** registers is **IMPLEMENTATION DEFINED**.

The reset domain and value of this field is **IMPLEMENTATION DEFINED**, and depends on the security policy of the component implementing this register.

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an **IMPLEMENTATION DEFINED** value.
- On a Cold reset, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Otherwise

Reserved, RAZ/WI.

#### NSRA, bits [1:0]

Non-secure Restricted Access. Controls Non-secure access to error records and interrupt configuration registers in the error record group.

| NSRA | Meaning |
| --- | --- |
| 0b00 | Non-secure access is disabled. All error record, ERR\<irq\>CR\<m\>, and [ERRIRQSR](ext-errirqsr.md) registers are RAZ/WI to Non-secure accesses. |
| 0b01 | Non-secure read access is enabled. Non-secure writes are ignored. |
| 0b11 | Non-secure read/write access is allowed. If the error record group supports MSIs, generated MSIs are always Non-secure. |

All other values are reserved.

This control applies to all error record registers (ERR\<n\>*, including fault injection registers ERR\<n\>PFG* if implemented), and interrupt configuration registers (ERR\<irq\>CR\<m\> and [ERRIRQSR](ext-errirqsr.md), if implemented) in the error record group. The effect on any **IMPLEMENTATION DEFINED** registers is **IMPLEMENTATION DEFINED**.

When Non-secure access to error records is disabled, a Non-secure read of [ERRGSR\<m\>](ext-errgsrm.md) will return the error record status for the error records that cannot be accessed.

When Non-secure access is fully or partially disabled, the effect on Non-secure accesses to **IMPLEMENTATION DEFINED** registers is **IMPLEMENTATION DEFINED**.

If FEAT_RME is implemented and ERRACR.{RLRA, SRA} are not implemented, then ERRACR.NSRA applies to all Security states other than Root.

The reset domain and value of this field is **IMPLEMENTATION DEFINED**, and depends on the security policy of the component implementing this register.

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an **IMPLEMENTATION DEFINED** value.
- On a Cold reset, this field resets to an **IMPLEMENTATION DEFINED** value.

## Accessing ERRACR

This section shows the offset of ERRACR when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRACR.

#### ERRACR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xE40` | ERRACR |

Accessible as follows:

- When (FEAT_RME is implemented and an access is not Root) or an access is Non-secure, accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RW**.
