# EDSCR — External Debug Status and Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edscr.html)

Main control register for the debug implementation.

### Configuration

External register EDSCR bits [31:29, 27:26, 23:21, 19, 14, 6] are architecturally mapped to AArch64 System register [MDSCR_EL1[31:29, 27:26, 23:21, 19, 14, 6]](AArch64-mdscr_el1.md) when FEAT_AA64 is implemented.

External register EDSCR bits [31:29, 27:26, 23:21, 19, 14, 6] are architecturally mapped to AArch32 System register [DBGDSCRext[31:29, 27:26, 23:21, 19, 14, 6]](AArch32-dbgdscrext.md) when FEAT_AA32EL1 is implemented.

External register EDSCR bits [30:29] are architecturally mapped to AArch64 System register [MDCCSR_EL0[30:29]](AArch64-mdccsr_el0.md) when FEAT_AA64 is implemented.

External register EDSCR bits [30:29] are architecturally mapped to AArch32 System register [DBGDSCRint[30:29]](AArch32-dbgdscrint.md) when FEAT_AA32EL0 is implemented.

EDSCR is in the Core power domain.

### Attributes

EDSCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | TFO |
| `[30]` | RXfull |
| `[29]` | TXfull |
| `[28]` | ITO |
| `[27]` | RXO |
| `[26]` | TXU |
| `[25]` | PipeAdv |
| `[24]` | ITE |
| `[23:22]` | INTdis |
| `[21]` | TDA |
| `[20]` | MA |
| `[19]` | SC2 |
| `[18]` | NS |
| `[17]` | RES0 |
| `[16]` | SDD |
| `[15]` | NSE |
| `[14]` | HDE |
| `[13:10]` | RW |
| `[9:8]` | EL |
| `[7]` | A |
| `[6]` | ERR |
| `[5:0]` | STATUS |

#### TFO, bit [31] when FEAT_TRF is implemented

Trace Filter Override. Overrides the Trace Filter controls allowing the external debugger to trace any visible Exception level.

| TFO | Meaning |
| --- | --- |
| 0b0 | Trace Filter controls are not affected. |
| 0b1 | Trace Filter controls in [TRFCR_EL1](AArch64-trfcr_el1.md) and [TRFCR_EL2](AArch64-trfcr_el2.md) are ignored.<br>Trace Filter controls [TRFCR](AArch32-trfcr.md) and [HTRFCR](AArch32-htrfcr.md) are ignored. |

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this bit can be indirectly read and written through [MDSCR_EL1](AArch64-mdscr_el1.md) and [DBGDSCRext](AArch32-dbgdscrext.md).

This bit is ignored by the PE when any of the following is true:

- `ExternalSecureNoninvasiveDebugEnabled()` is FALSE and the Effective value of [MDCR_EL3](AArch64-mdcr_el3.md).STE is 1.
- FEAT_RME is implemented, `ExternalRealmNoninvasiveDebugEnabled()` is FALSE, and the Effective value of [MDCR_EL3](AArch64-mdcr_el3.md).RLTE is 1.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### RXfull, bit [30]

DTRRX full.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this bit can be indirectly read and written through [MDSCR_EL1](AArch64-mdscr_el1.md) and [DBGDSCRext](AArch32-dbgdscrext.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Access to this field is **RO**.

#### TXfull, bit [29]

DTRTX full.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this bit can be indirectly read and written through [MDSCR_EL1](AArch64-mdscr_el1.md) and [DBGDSCRext](AArch32-dbgdscrext.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Access to this field is **RO**.

#### ITO, bit [28]

ITR overrun. Set to 0 on entry to Debug state.

Accessing this field has the following behavior:

- When the PE is in Non-debug state, access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **RO**.

#### RXO, bit [27]

DTRRX overrun.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this bit can be indirectly read and written through [MDSCR_EL1](AArch64-mdscr_el1.md) and [DBGDSCRext](AArch32-dbgdscrext.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Access to this field is **RO**.

#### TXU, bit [26]

DTRTX underrun.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this bit can be indirectly read and written through [MDSCR_EL1](AArch64-mdscr_el1.md) and [DBGDSCRext](AArch32-dbgdscrext.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Access to this field is **RO**.

#### PipeAdv, bit [25]

Pipeline Advance. Indicates that software execution is progressing.

| PipeAdv | Meaning |
| --- | --- |
| 0b0 | No progress has been made by the PE since the last time this field was cleared to zero by writing 1 to [EDRCR](ext-edrcr.md).CSPA. |
| 0b1 | Progress has been made by the PE since the last time this field was cleared to zero by writing 1 to [EDRCR](ext-edrcr.md).CSPA. |

The architecture does not define precisely when this field is set to 1. It requires only that this happen periodically in Non-debug state to indicate that software execution is progressing. For example, a PE might set this field to 1 each time the PE retires one or more instructions, or at periodic intervals during the progression of an instruction.

When FEAT_MOPS is implemented, `CPY`, `CPYF`, `SET`, and `SETG` are examples of instructions that periodically make forward progress.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Access to this field is **RO**.

#### ITE, bit [24]

ITR empty.

Accessing this field has the following behavior:

- When the PE is in Non-debug state, access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **RO**.

#### INTdis, bits [23:22] when FEAT_RME is implemented

Interrupt and SError exception disable. Disables taking interrupts and SError exceptions in Non-debug state.

| INTdis | Meaning |
| --- | --- |
| 0b00 | This bit has no effect on the masking of interrupts and SError exceptions. |
| 0b01 | If ExternalInvasiveDebugEnabled() is TRUE, then all interrupts and SError exceptions taken to Non-secure state are masked.<br>If ExternalSecureInvasiveDebugEnabled() is TRUE, then all interrupts and SError exceptions taken to Secure state are masked.<br>If ExternalRootInvasiveDebugEnabled() is TRUE, then all interrupts and SError exceptions taken to Root state are masked.<br>If ExternalRealmInvasiveDebugEnabled() is TRUE, then all interrupts and SError exceptions taken to Realm state are masked. |

> This control affects both physical and virtual interrupts and SError exceptions.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this field can be indirectly read and written through the following System registers:

- [MDSCR_EL1](AArch64-mdscr_el1.md).
- [DBGDSCRext](AArch32-dbgdscrext.md).

The Effective value of this field is `0b00` when `ExternalInvasiveDebugEnabled()` is FALSE.

When FEAT_RME is implemented, bit[23] of this register is **RES0**.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'00'`.

#### when FEAT_Debugv8p4 is implemented

Interrupt and SError exception disable. Disables taking interrupts and SError exceptions in Non-debug state.

| INTdis | Meaning |
| --- | --- |
| 0b00 | Masking of interrupts and SError exceptions is controlled by PSTATE and interrupt routing controls. |
| 0b01 | If ExternalInvasiveDebugEnabled() is TRUE, then all interrupts and SError exceptions taken to Non-secure state are masked.<br>If ExternalSecureInvasiveDebugEnabled() is TRUE, then all interrupts and SError exceptions taken to Secure state are masked. |

> This control affects both physical and virtual interrupts and SError exceptions.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this field can be indirectly read and written through the following System registers:

- [MDSCR_EL1](AArch64-mdscr_el1.md).
- [DBGDSCRext](AArch32-dbgdscrext.md).

The Effective value of this field is `0b00` when `ExternalInvasiveDebugEnabled()` is FALSE.

When FEAT_Debugv8p4 is implemented, bit[23] of this register is **RES0**.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'00'`.

#### Otherwise

Interrupt and SError exception disable. Disables taking interrupts and SError exceptions in Non-debug state.

| INTdis | Meaning |
| --- | --- |
| 0b00 | Masking of interrupts and SError exceptions is controlled by PSTATE and interrupt routing controls. |
| 0b01 | If ExternalInvasiveDebugEnabled() is TRUE, then all interrupts and SError exceptions taken to Non-secure EL1 are masked. |
| 0b10 | If ExternalInvasiveDebugEnabled() is TRUE, then all interrupts and SError exceptions taken to Non-secure state are masked.<br>If ExternalSecureInvasiveDebugEnabled() is TRUE, then all interrupts and SError exceptions taken to Secure EL1 are masked. |
| 0b11 | If ExternalInvasiveDebugEnabled() is TRUE, then all interrupts and SError exceptions taken to Non-secure state are masked.<br>If ExternalSecureInvasiveDebugEnabled() is TRUE, then all interrupts and SError exceptions taken to Secure state are masked. |

> This control affects both physical and virtual interrupts and SError exceptions.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this field can be indirectly read and written through the following System registers:

- [MDSCR_EL1](AArch64-mdscr_el1.md).
- [DBGDSCRext](AArch32-dbgdscrext.md).

The Effective value of this field is `0b00` when `ExternalInvasiveDebugEnabled()` is FALSE.

Support for the values `0b01` and `0b10` is **IMPLEMENTATION DEFINED**. If these values are not supported, they are reserved. If programmed with a reserved value, the PE behaves as if EDSCR.INTdis has been programmed with a defined value, other than for a direct read of EDSCR, and the value returned by a read of EDSCR.INTdis is **UNKNOWN**.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'00'`.

#### TDA, bit [21]

Traps accesses to the following debug registers:

- AArch64: [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md), [DBGBVR\<n\>_EL1](AArch64-dbgbvrn_el1.md), [DBGWCR\<n\>_EL1](AArch64-dbgwcrn_el1.md), [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md).
- AArch32: [DBGBCR\<n\>](AArch32-dbgbcrn.md), [DBGBVR\<n\>](AArch32-dbgbvrn.md), [DBGBXVR\<n\>](AArch32-dbgbxvrn.md), [DBGWCR\<n\>](AArch32-dbgwcrn.md), [DBGWVR\<n\>](AArch32-dbgwvrn.md).

| TDA | Meaning |
| --- | --- |
| 0b0 | Accesses to debug registers do not generate a Software Access Debug event. |
| 0b1 | Accesses to debug registers generate a Software Access Debug event, if [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 0 and if halting is allowed. |

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this bit can be indirectly read and written through [MDSCR_EL1](AArch64-mdscr_el1.md) and [DBGDSCRext](AArch32-dbgdscrext.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### MA, bit [20]

Memory access mode. Controls the use of Memory access mode for accessing ITR and the DCC. This bit is ignored if in Non-debug state and set to zero on entry to Debug state.

Possible values of this field are:

| MA | Meaning |
| --- | --- |
| 0b0 | Normal access mode. |
| 0b1 | Memory access mode. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### SC2, bit [19] when FEAT_PCSRv8 is implemented, EL2 is implemented, FEAT_Debugv8p1 is implemented, and FEAT_PCSRv8p2 is not implemented

Sample [CONTEXTIDR_EL2](AArch64-contextidr_el2.md). Controls whether the PC Sample-based Profiling Extension samples [CONTEXTIDR_EL2](AArch64-contextidr_el2.md) or [VTTBR_EL2](AArch64-vttbr_el2.md).VMID.

| SC2 | Meaning |
| --- | --- |
| 0b0 | Sample [VTTBR_EL2](AArch64-vttbr_el2.md).VMID. |
| 0b1 | Sample [CONTEXTIDR_EL2](AArch64-contextidr_el2.md). |

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this bit can be indirectly read and written through [MDSCR_EL1](AArch64-mdscr_el1.md) and [DBGDSCRext](AArch32-dbgdscrext.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### NS, bit [18] when FEAT_RME is implemented

Non-secure status. Together with the NSE field, gives the current Security state:

| NSE | NS | Meaning |
| --- | --- | --- |
| `0b0` | `0b0` | When Secure state is implemented, Secure. Otherwise reserved. |
| `0b0` | `0b1` | Non-secure. |
| `0b1` | `0b0` | Root. |
| `0b1` | `0b1` | Realm. |

Accessing this field has the following behavior:

- When the PE is in Non-debug state, access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **RO**.

#### Otherwise

Non-secure status. In Debug state, gives the current Security state:

| NS | Meaning |
| --- | --- |
| 0b0 | Secure state. |
| 0b1 | Non-secure state. |

Accessing this field has the following behavior:

- When the PE is in Non-debug state, access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **RO**.

#### Bit [17]

Reserved, **RES0**.

#### SDD, bit [16] when FEAT_RME is implemented

EL3 debug disabled.

On entry to Debug state:

- If entering from EL3, SDD is set to 0.
- Otherwise, SDD is set to the inverse of `ExternalRootInvasiveDebugEnabled()`.

In Debug state, the value of SDD does not change, even if `ExternalRootInvasiveDebugEnabled()` changes.

In Non-debug state, SDD returns the inverse of `ExternalRootInvasiveDebugEnabled()`, regardless of the current Security state of the PE.

Access to this field is **RO**.

#### when FEAT_Secure is implemented

Secure debug disabled.

On entry to Debug state:

- If entering in Secure state, then SDD is set to 0.
- If entering in Non-secure state, then SDD is set to the inverse of `ExternalSecureInvasiveDebugEnabled()`.

In Debug state, the value of the SDD bit does not change, even if `ExternalSecureInvasiveDebugEnabled()` changes.

In Non-debug state, SDD returns the inverse of `ExternalSecureInvasiveDebugEnabled()`, regardless of the current Security state of the PE. If the authentication signals that control `ExternalSecureInvasiveDebugEnabled()` change, then a context synchronization event is required to guarantee their effect.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES1**.

#### NSE, bit [15] when FEAT_RME is implemented

Together with the NS field, this field gives the current Security state.

For a description of the values derived by evaluating NS and NSE together, see EDSCR.NS.

In Non-debug state, this bit is **UNKNOWN**.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HDE, bit [14]

Halting debug enable.

| HDE | Meaning |
| --- | --- |
| 0b0 | Halting disabled for Breakpoint, Watchpoint and Halt Instruction debug events. |
| 0b1 | Halting enabled for Breakpoint, Watchpoint and Halt Instruction debug events. |

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this bit can be indirectly read and written through [MDSCR_EL1](AArch64-mdscr_el1.md) and [DBGDSCRext](AArch32-dbgdscrext.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### RW, bits [13:10]

Exception level Execution state status. In Debug state, each bit gives the current Execution state of each Exception level.

| RW | Meaning | Applies when |
| --- | --- | --- |
| 0b1111 | Any of the following:<br>• The PE is in Non-debug state.<br>• The PE is at EL0 using AArch64.<br>• The PE is not at EL0, and EL1 is using AArch64. If implemented and enabled in the current Security state, EL2 and EL3 are using AArch64. |  |
| 0b1110 | The PE is in Debug state at EL0. EL0 is using AArch32. EL1 is using AArch64. If implemented and enabled in the current Security state, EL2 and EL3 are using AArch64. | When FEAT_AA32 is implemented |
| 0b110x | The PE is in Debug state. EL0 and EL1 are using AArch32. EL2 is enabled in the current Security state and is using AArch64. If implemented, EL3 is using AArch64. | When FEAT_AA32 is implemented and EL2 is implemented |
| 0b10xx | The PE is in Debug state. EL0 and EL1 are using AArch32. EL2 is not implemented, disabled in the current Security state, or using AArch32. EL3 is using AArch64. | When FEAT_AA32 is implemented and EL3 is implemented |
| 0b0xxx | The PE is in Debug state. All Exception levels are using AArch32. | When FEAT_AA32 is implemented |

Accessing this field has the following behavior:

- When the PE is in Non-debug state, access to this field is **RAO/WI**.
- Otherwise, access to this field is **RO**.

#### EL, bits [9:8]

Exception level. In Debug state, gives the current Exception level of the PE.

Accessing this field has the following behavior:

- When the PE is in Non-debug state, access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RO**.

#### A, bit [7]

SError exception pending. In Debug state, indicates whether an SError exception is pending:

- If EL2 is enabled in the current Security state, the PE is executing at EL0 or EL1, [HCR_EL2](AArch64-hcr_el2.md).TGE is 0 and either [HCR_EL2](AArch64-hcr_el2.md).AMO is 1, a virtual SError exception.
- If EL2 is enabled in the current Security state, the PE is executing at EL0 or EL1, FEAT_DoubleFault2 is implemented and the Effective value of [HCRX_EL2](AArch64-hcrx_el2.md).TMEA is 1, a virtual SError exception.
- Otherwise, if FEAT_E3DSE is implemented, the PE is executing at EL0, EL1, or EL2, and the Effective value of [SCR_EL3](AArch64-scr_el3.md).EnDSE is 1, a delegated SError exception.
- Otherwise, a physical SError exception.

| A | Meaning |
| --- | --- |
| 0b0 | No SError exception pending. |
| 0b1 | SError exception pending. |

A debugger can read EDSCR to check whether an SError exception is pending without having to execute further instructions. A pending SError might indicate data from target memory is corrupted.

Accessing this field has the following behavior:

- When the PE is in Non-debug state, access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **RO**.

#### ERR, bit [6]

Cumulative error flag. This bit is set to 1 following exceptions in Debug state and on any signaled overrun or underrun on the DTR or EDITR.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this bit can be indirectly read and written through [MDSCR_EL1](AArch64-mdscr_el1.md) and [DBGDSCRext](AArch32-dbgdscrext.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Access to this field is **RO**.

#### STATUS, bits [5:0]

On entering Debug state, the PE sets this field to indicate the reason for halting.

| STATUS | Meaning |
| --- | --- |
| 0b000001 | PE is restarting, exiting Debug state. |
| 0b000010 | PE is in Non-debug state. |
| 0b000111 | Breakpoint. |
| 0b010011 | External debug request. |
| 0b011011 | Halting step, normal. |
| 0b011111 | Halting step, exclusive. |
| 0b100011 | OS Unlock Catch. |
| 0b100111 | Reset Catch. |
| 0b101011 | Watchpoint. |
| 0b101111 | HLT instruction. |
| 0b110011 | Software access to debug register. |
| 0b110111 | Exception Catch. |
| 0b111011 | Halting step, no syndrome. |

All other values are reserved.

The PE resets into Non-debug state. However, if the PE enters Debug state immediately after reset, then the reset value is overwritten with the reason for halting.

Arm deprecates software use of the Halting step, normal and Halting step, exclusive values.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'000010'`.

Access to this field is **RO**.

## Accessing EDSCR

#### EDSCR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0x088` | EDSCR |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
