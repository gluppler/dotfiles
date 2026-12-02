# MSMON_MBWU_ROOTCR — MPAM Monitor Memory Bandwidth Usage Root Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_mbwu_rootcr.html)

Allows Root software to control the PA space of:

- The monitor instance selected in [MSMON_SEL_ROOTCR](ext-msmon_sel_rootcr.md).
- Accesses matched for filtering by the monitor instance.
- Events that will trigger a capture.

### Configuration

The power domain of MSMON_MBWU_ROOTCR is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_RME is implemented, FEAT_MPAMv2_MSC is implemented, FEAT_MPAM_MSC_MSMON is implemented, MPAMF_MSMON_IDR.MSMON_MBWU == '1', and MPAMF_MBWUMON_IDR.HAS_MON_SEC == '1'. Otherwise, direct accesses to MSMON_MBWU_ROOTCR are **RES0**.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_MBWU_ROOTCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:3]` | RES0 |
| `[2:0]` | PAS |

#### Bits [31:3]

Reserved, **RES0**.

#### PAS, bits [2:0]

PA space of the monitor instance selected in [MSMON_SEL_ROOTCR](ext-msmon_sel_rootcr.md).SEL.

Also restricts which accesses are monitored by the monitor instance based on their PAS.

| PAS | Meaning |
| --- | --- |
| 0b000 | NS_Only: The monitor instance selected in [MSMON_SEL_ROOTCR](ext-msmon_sel_rootcr.md).SEL is assigned to Non-secure PA space. Accesses with Non-secure and Non-secure Protected PAS are monitored. Only events triggered from Non-secure PAS cause capture. |
| 0b001 | NS_Plus: The monitor instance selected in [MSMON_SEL_ROOTCR](ext-msmon_sel_rootcr.md).SEL is assigned to Non-secure PA space. Accesses with Non-secure, Non-secure Protected, and Realm PAS are monitored. Only events triggered from Non-secure, Non-secure Protected, and Realm PAS cause capture. |
| 0b010 | NS_Any: The monitor instance selected in [MSMON_SEL_ROOTCR](ext-msmon_sel_rootcr.md).SEL is assigned to Non-secure PA space. Accesses with any PAS are monitored. Events triggered from any PAS cause capture. |
| 0b011 | RL_Only: The monitor instance selected in [MSMON_SEL_ROOTCR](ext-msmon_sel_rootcr.md).SEL is assigned to Realm PA space. Accesses with Realm PAS are monitored. Only events triggered from Realm PAS cause capture. |
| 0b100 | RL_Plus: The monitor instance selected in [MSMON_SEL_ROOTCR](ext-msmon_sel_rootcr.md).SEL is assigned to Realm PA space. Accesses with Realm, Non-secure Protected, and Non-secure PAS are monitored. Only events triggered from Realm, Non-secure Protected, or Non-secure PAS cause capture. |
| 0b101 | S_Only: The monitor instance selected in [MSMON_SEL_ROOTCR](ext-msmon_sel_rootcr.md).SEL is assigned to Secure PA space. Accesses with Secure PAS are monitored. Only events triggered from Secure PAS cause capture. |
| 0b110 | S_Plus: The monitor instance selected in [MSMON_SEL_ROOTCR](ext-msmon_sel_rootcr.md).SEL is assigned to Secure PA space. Accesses with Secure, Non-Secure Protected, and Non-secure PAS are monitored. Only events triggered from Secure, Non-Secure Protected, or Non-secure PAS cause capture. |
| 0b111 | RT_Any: The monitor instance selected in [MSMON_SEL_ROOTCR](ext-msmon_sel_rootcr.md).SEL is assigned to Root PA space. Accesses with any PAS are monitored. Events triggered from any PAS cause capture. |

The reset behavior of this field is:

- On a Warm reset, this field resets to the expression `0`.

## Accessing MSMON_MBWU_ROOTCR

#### MSMON_MBWU_ROOTCR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x2220` |

Accessible as follows:

- When an access is not Root, accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RW**.
