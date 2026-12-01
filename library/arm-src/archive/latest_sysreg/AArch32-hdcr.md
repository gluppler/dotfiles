# HDCR — Hyp Debug Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-hdcr.html)

Controls the trapping to Hyp mode of Non-secure accesses, at EL1 or lower, to functions provided by the debug and trace architectures and the Performance Monitors Extension.

### Configuration

AArch32 System register HDCR bits [31:0] are architecturally mapped to AArch64 System register [MDCR_EL2[31:0]](AArch64-mdcr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to HDCR are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3, and other than for a direct read of the register, the PE behaves as if HDCR.HPMN == [PMCR](AArch32-pmcr.md).N.

### Attributes

HDCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:30]` | RES0 |
| `[29]` | HPMFZO |
| `[28]` | MTPME |
| `[27]` | TDCC |
| `[26]` | HLP |
| `[25:24]` | RES0 |
| `[23]` | HCCD |
| `[22:20]` | RES0 |
| `[19]` | TTRF |
| `[18]` | RES0 |
| `[17]` | HPMD |
| `[16:12]` | RES0 |
| `[11]` | TDRA |
| `[10]` | TDOSA |
| `[9]` | TDA |
| `[8]` | TDE |
| `[7]` | HPME |
| `[6]` | TPM |
| `[5]` | TPMCR |
| `[4:0]` | HPMN |

#### Bits [31:30]

Reserved, **RES0**.

#### HPMFZO, bit [29] when FEAT_PMUv3p7 is implemented

Hyp Performance Monitors Freeze-on-overflow. Stop event counters on overflow.

| HPMFZO | Meaning |
| --- | --- |
| 0b0 | Do not freeze on overflow. |
| 0b1 | Event counters do not count when [PMOVSR](AArch32-pmovsr.md)[([PMCR](AArch32-pmcr.md).N-1):HDCR.HPMN] is nonzero. |

If HDCR.HPMN is less than [PMCR](AArch32-pmcr.md).N, this field affects the operation of event counters in the range [HDCR.HPMN .. ([PMCR](AArch32-pmcr.md).N-1)].

This field does not affect the operation of other event counters and [PMCCNTR](AArch32-pmccntr.md).

The operation of this field applies even when EL2 is disabled in the current Security state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### MTPME, bit [28] when FEAT_MTPMU is implemented and EL3 is not implemented

Multi-threaded PMU Enable. Enables use of the [PMEVTYPER\<n\>](AArch32-pmevtypern.md).MT bits.

| MTPME | Meaning |
| --- | --- |
| 0b0 | FEAT_MTPMU is disabled. The Effective value of [PMEVTYPER\<n\>](AArch32-pmevtypern.md).MT is zero. |
| 0b1 | [PMEVTYPER\<n\>](AArch32-pmevtypern.md).MT bits not affected by this bit. |

If FEAT_MTPMU is disabled for any other PE in the system that has the same level 1 Affinity as the PE, it is **IMPLEMENTATION DEFINED** whether the PE behaves as if this bit is 0.

The reset behavior of this field is:

- On a Cold reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'1'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TDCC, bit [27] when FEAT_FGT is implemented

Trap DCC. Traps use of the Debug Comms Channel at EL1 and EL0 to EL2.

| TDCC | Meaning |
| --- | --- |
| 0b0 | This control does not cause any register accesses to be trapped. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, accesses to the DCC System registers at EL1 and EL0 generate a Hyp Trap exception, unless the access also generates a higher priority exception.<br>Traps on the DCC data transfer registers are ignored when the PE is in Debug state. |

The DCC System registers trapped by this control are:

- [DBGDTRRXext](AArch32-dbgdtrrxext.md), [DBGDTRTXext](AArch32-dbgdtrtxext.md), [DBGDSCRint](AArch32-dbgdscrint.md), [DBGDCCINT](AArch32-dbgdccint.md), and, when the PE is in Non-debug state, [DBGDTRRXint](AArch32-dbgdtrrxint.md) and [DBGDTRTXint](AArch32-dbgdtrtxint.md).

The traps are reported with EC syndrome value:

- `0x05` for trapped `MRC` and `MCR` accesses with coproc == `0b1110`.
- `0x06` for trapped `LDC` to [DBGDTRTXint](AArch32-dbgdtrtxint.md) and `STC` from [DBGDTRRXint](AArch32-dbgdtrrxint.md).

When the PE is in Debug state, HDCR.TDCC does not trap any accesses to:

- [DBGDTRRXint](AArch32-dbgdtrrxint.md) and [DBGDTRTXint](AArch32-dbgdtrtxint.md).

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HLP, bit [26] when FEAT_PMUv3p5 is implemented

Hypervisor Long event counter enable. Determines when unsigned overflow is recorded by an event counter overflow bit.

| HLP | Meaning |
| --- | --- |
| 0b0 | Event counter overflow on increment that causes unsigned overflow of [PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[31:0]. |
| 0b1 | Event counter overflow on increment that causes unsigned overflow of [PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[63:0]. |

If the highest implemented Exception level is using AArch32, it is **IMPLEMENTATION DEFINED** whether this bit is read/write or RAZ/WI.

If HDCR.HPMN is less than PMCR.N, this bit affects the operation of event counters in the range [HDCR.HPMN..([PMCR](AArch32-pmcr.md).N-1)].

This field does not affect the operation of other event counters.

The operation of this field applies even when EL2 is disabled in the current Security state.

> [PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[63:32] cannot be accessed directly in AArch32 state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [25:24]

Reserved, **RES0**.

#### HCCD, bit [23] when FEAT_PMUv3p5 is implemented

Hypervisor Cycle Counter Disable. Prohibits [PMCCNTR](AArch32-pmccntr.md) from counting at EL2.

| HCCD | Meaning |
| --- | --- |
| 0b0 | Cycle counting by [PMCCNTR](AArch32-pmccntr.md) is not affected by this mechanism. |
| 0b1 | Cycle counting by [PMCCNTR](AArch32-pmccntr.md) is prohibited at EL2. |

This field does not affect the CPU_CYCLES event or any other event that counts cycles.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [22:20]

Reserved, **RES0**.

#### TTRF, bit [19] when FEAT_TRF is implemented

Traps use of the Trace Filter Control registers at EL1 to EL2 for MRC or MCR accesses, reported using EC syndrome value `0x03`.

| TTRF | Meaning |
| --- | --- |
| 0b0 | Accesses to [TRFCR](AArch32-trfcr.md) at EL1 are not affected by this control bit. |
| 0b1 | Accesses to [TRFCR](AArch32-trfcr.md) at EL1 generate a Hyp Trap exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [18]

Reserved, **RES0**.

#### HPMD, bit [17] when FEAT_PMUv3p1 is implemented and FEAT_Debugv8p2 is implemented

Guest Performance Monitors Disable. Controls PMU operation in Hyp mode.

| HPMD | Meaning |
| --- | --- |
| 0b0 | Counters are not affected by this mechanism. |
| 0b1 | Affected counters are prohibited from counting in Hyp mode.<br>If [PMCR](AArch32-pmcr.md).DP is 1, then [PMCCNTR](AArch32-pmccntr.md) is disabled in Hyp mode. Otherwise, [PMCCNTR](AArch32-pmccntr.md) is not affected by this mechanism. |

The counters affected by this field are:

- Event counters [PMEVCNTR\<n\>](AArch32-pmevcntrn.md) for values of n less than HDCR.HPMN.
- If [PMCR](AArch32-pmcr.md).DP is 1, the cycle counter [PMCCNTR](AArch32-pmccntr.md).

Other event counters are not affected by this field.

When [PMCR](AArch32-pmcr.md).DP is 0, [PMCCNTR](AArch32-pmccntr.md) is not affected by this field.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_PMUv3p1 is implemented

Guest Performance Monitors Disable. Controls PMU operation in Hyp mode when `ExternalSecureNoninvasiveDebugEnabled()` is FALSE.

| HPMD | Meaning |
| --- | --- |
| 0b0 | Counters are not affected by this mechanism. |
| 0b1 | If `ExternalSecureNoninvasiveDebugEnabled()` is FALSE, then all the following apply:<br>• Affected event counters are prohibited from counting in Hyp mode.<br>• If [PMCR](AArch32-pmcr.md).DP is 1, then [PMCCNTR](AArch32-pmccntr.md) is disabled in Hyp mode. Otherwise, [PMCCNTR](AArch32-pmccntr.md) is not affected by this mechanism. |

If `ExternalSecureNoninvasiveDebugEnabled()` is TRUE, then the event counters and [PMCCNTR](AArch32-pmccntr.md) are not affected by this field.

Otherwise, the counters affected by this field are:

- Event counters [PMEVCNTR\<n\>](AArch32-pmevcntrn.md) for values of n less than HDCR.HPMN.
- If [PMCR](AArch32-pmcr.md).DP is 1, the cycle counter, [PMCCNTR](AArch32-pmccntr.md).

Other event counters are not affected by this field. When [PMCR](AArch32-pmcr.md).DP is 0, [PMCCNTR](AArch32-pmccntr.md) is not affected by this field.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [16:12]

Reserved, **RES0**.

#### TDRA, bit [11]

Trap Debug ROM Address register access. Traps Non-secure EL0 and EL1 System register MRC or MCR accesses, reported using EC syndrome value `0x05`, and MRRC accesses, reported using EC syndrome value `0x0C`, to the Debug ROM registers to Hyp mode.

| TDRA | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Non-secure EL0 and EL1 System register accesses to the [DBGDRAR](AArch32-dbgdrar.md) or [DBGDSAR](AArch32-dbgdsar.md) are trapped to Hyp mode, unless it is trapped by [DBGDSCRext](AArch32-dbgdscrext.md).UDCCdis. |

If [HCR](AArch32-hcr.md).TGE or HDCR.TDE is 1, behavior is as if this bit is 1 other than for the purpose of a direct read.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TDOSA, bit [10] when FEAT_DoubleLock is implemented

Trap debug OS-related register access. Traps Non-secure EL1 System register MRC or MCR accesses, reported using EC syndrome value `0x05`, to the powerdown debug System registers to Hyp mode.

| TDOSA | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Non-secure EL1 System register accesses to the powerdown debug System registers are trapped to Hyp mode. |

The registers for which accesses are trapped are as follows:

- [DBGOSLSR](AArch32-dbgoslsr.md), [DBGOSLAR](AArch32-dbgoslar.md), [DBGOSDLR](AArch32-dbgosdlr.md), and [DBGPRCR](AArch32-dbgprcr.md).
- Any **IMPLEMENTATION DEFINED** register with similar functionality that the implementation specifies as trapped by this bit.

> These registers are not accessible at EL0.

If [HCR](AArch32-hcr.md).TGE or HDCR.TDE is 1, behavior is as if this bit is 1 other than for the purpose of a direct read.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Trap debug OS-related register access. Traps Non-secure EL1 System register MRC or MCR accesses, reported using EC syndrome value `0x05`, to the powerdown debug System registers to Hyp mode.

| TDOSA | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Non-secure EL1 System register accesses to the powerdown debug System registers are trapped to Hyp mode. |

The registers for which accesses are trapped are as follows:

- [DBGOSLSR](AArch32-dbgoslsr.md), [DBGOSLAR](AArch32-dbgoslar.md), and [DBGPRCR](AArch32-dbgprcr.md).
- Any **IMPLEMENTATION DEFINED** register with similar functionality that the implementation specifies as trapped by this bit.

It is **IMPLEMENTATION DEFINED** whether accesses to [DBGOSDLR](AArch32-dbgosdlr.md) are trapped.

> These registers are not accessible at EL0.

If [HCR](AArch32-hcr.md).TGE or HDCR.TDE is 1, behavior is as if this bit is 1 other than for the purpose of a direct read.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TDA, bit [9]

Trap debug access. Traps Non-secure EL0 and EL1 System register MRC or MCR accesses, reported using EC syndrome value `0x05`, to those debug System registers in the (coproc==`0b1110`) encoding space that are not trapped by either of the following:

- HDCR.TDRA.
- HDCR.TDOSA.

| TDA | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Non-secure EL0 or EL1 System register accesses to the debug System registers, other than the registers trapped by HDCR.TDRA and HDCR.TDOSA, are trapped to Hyp mode, unless it is trapped by [DBGDSCRext](AArch32-dbgdscrext.md).UDCCdis. |

Traps of AArch32 accesses to [DBGDTRRXint](AArch32-dbgdtrrxint.md) and [DBGDTRTXint](AArch32-dbgdtrtxint.md) are ignored in Debug state.

If [HCR](AArch32-hcr.md).TGE or HDCR.TDE is 1, behavior is as if this bit is 1 other than for the purpose of a direct read.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TDE, bit [8]

Trap Debug exceptions. Controls routing of Debug exceptions, and defines the debug target Exception level, EL<sub>D</sub>.

| TDE | Meaning |
| --- | --- |
| 0b0 | The debug target Exception level is EL1. |
| 0b1 | If EL2 is enabled for the current Effective value of [SCR](AArch32-scr.md).NS, the debug target Exception level is EL2, otherwise the debug target Exception level is EL1.<br>The HDCR.{TDRA, TDOSA, TDA} fields are treated as being 1 for all purposes other than returning the result of a direct read of the register. |

For more information, see 'Routing debug exceptions'.

When [HCR](AArch32-hcr.md).TGE == 1, the PE behaves as if the value of this field is 1 for all purposes other than returning the value of a direct read of the register.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### HPME, bit [7] when FEAT_PMUv3 is implemented

Hyp Enable.

| HPME | Meaning |
| --- | --- |
| 0b0 | Affected counters are disabled and do not count. |
| 0b1 | Affected counters are enabled by [PMCNTENSET](AArch32-pmcntenset.md). |

The counters affected by this field are event counters [PMEVCNTR\<n\>](AArch32-pmevcntrn.md) for values of n greater than or equal to HDCR.HPMN and less than [PMCR](AArch32-pmcr.md).N. This applies even when EL2 is disabled in the current Security state.

Other event counters and [PMCCNTR](AArch32-pmccntr.md) are not affected by this field.

If HDCR.HPMN is equal to [PMCR](AArch32-pmcr.md).N, then this field has no effect.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TPM, bit [6] when FEAT_PMUv3 is implemented

Trap accesses of PMU System registers. Enables a trap to EL2 on accesses of PMU System registers.

| TPM | Meaning |
| --- | --- |
| 0b0 | Accesses of the specified PMU System registers are not trapped by this mechanism. |
| 0b1 | Accesses of the specified PMU System registers at EL1 and EL0 are trapped to EL2, unless the instruction generates a higher priority exception. |

The instructions affected by this control are:

- `MRC` and `MCR` accesses to [PMCCFILTR](AArch32-pmccfiltr.md), [PMCCNTR](AArch32-pmccntr.md), [PMCNTENCLR](AArch32-pmcntenclr.md), [PMCNTENSET](AArch32-pmcntenset.md), [PMCR](AArch32-pmcr.md), [PMEVCNTR\<n\>](AArch32-pmevcntrn.md), [PMEVTYPER\<n\>](AArch32-pmevtypern.md), [PMINTENCLR](AArch32-pmintenclr.md), [PMINTENSET](AArch32-pmintenset.md), [PMOVSR](AArch32-pmovsr.md), [PMOVSSET](AArch32-pmovsset.md), [PMSELR](AArch32-pmselr.md), [PMSWINC](AArch32-pmswinc.md), [PMUSERENR](AArch32-pmuserenr.md), [PMXEVCNTR](AArch32-pmxevcntr.md), and [PMXEVTYPER](AArch32-pmxevtyper.md).
- `MRC` accesses to [PMCEID0](AArch32-pmceid0.md) and [PMCEID1](AArch32-pmceid1.md).
- `MRRC` and `MCRR` accesses to [PMCCNTR](AArch32-pmccntr.md).
- If FEAT_PMUv3p1 is implemented, `MRC` accesses to [PMCEID2](AArch32-pmceid2.md) and [PMCEID3](AArch32-pmceid3.md).
- If FEAT_PMUv3p4 is implemented, `MRC` accesses to [PMMIR](AArch32-pmmir.md).

Unless the instruction generates a higher priority exception, trapped instructions generate a Hyp Trap exception.

Trapped instructions are reported using EC syndrome value `0x03` for `MRC` and `MCR` accesses, and `0x04` for `MRRC` and `MCRR` accesses.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TPMCR, bit [5] when FEAT_PMUv3 is implemented

Trap [PMCR](AArch32-pmcr.md) accesses. Traps Non-secure EL0 and EL1 MCR or MRC accesses to the [PMCR](AArch32-pmcr.md) to Hyp mode, reported using EC syndrome value `0x03`.

| TPMCR | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Non-secure EL0 and EL1 accesses to the [PMCR](AArch32-pmcr.md) are trapped to Hyp mode, unless it is trapped by [PMUSERENR](AArch32-pmuserenr.md).EN. |

> EL2 does not provide traps on Performance Monitor System register accesses through the optional memory-mapped external debug interface.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### HPMN, bits [4:0] when FEAT_PMUv3 is implemented

Defines the number of event counters [PMEVCNTR\<n\>](AArch32-pmevcntrn.md) that are accessible from EL1 and, if permitted, from EL0.

HDCR.HPMN divides the event counters into a first range and a second range.

If HDCR.HPMN is not 0 and is less than the number of PMU event counters implemented by the PE, NUM_PMU_COUNTERS, then event counters [0..(HDCR.HPMN-1)] are in the first range, and the remaining event counters [HDCR.HPMN..(NUM_PMU_COUNTERS-1)] are in the second range.

If FEAT_HPMN0 is implemented and HDCR.HPMN is 0, then all of the following apply:

- No event counters are in the first range.
- All event counters are in the second range.

If HDCR.HPMN is equal to NUM_PMU_COUNTERS, or EL2 is not implemented, then all of the following apply:

- All event counters are in the first range.
- No event counters are in the second range.

All of the following apply for an event counter [PMEVCNTR\<n\>](AArch32-pmevcntrn.md) in the first range:

- The counter is accessible from EL1, EL2, and EL3.
- The counter is accessible from EL0 if permitted by [PMUSERENR](AArch32-pmuserenr.md).
- If FEAT_PMUv3p5 is implemented, then [PMCR](AArch32-pmcr.md).LP determines whether the counter overflow flag [PMOVSSET](AArch32-pmovsset.md)[n] is set on unsigned overflow of [PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[31:0] or [PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[63:0]. [PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[63:32] cannot be accessed directly in AArch32 state.
- [PMCR](AArch32-pmcr.md).E and [PMCNTENSET](AArch32-pmcntenset.md)[n] enable the operation of the event counter.

All of the following apply for an event counter [PMEVCNTR\<n\>](AArch32-pmevcntrn.md) in the second range:

- The counter is accessible from EL2 and EL3.
- If EL2 is disabled in the current Security state, then the event counter is accessible from EL1, and from EL0 if permitted by [PMUSERENR](AArch32-pmuserenr.md).
- If FEAT_PMUv3p5 is implemented, HDCR.HLP determines whether the counter overflow flag [PMOVSSET](AArch32-pmovsset.md)[n] is set on unsigned overflow of [PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[31:0] or [PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[63:0]. [PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[63:32] cannot be accessed directly in AArch32 state.
- HDCR.HPME and [PMCNTENSET](AArch32-pmcntenset.md)[n] enable the operation of the event counter.

Values greater than NUM_PMU_COUNTERS are reserved. If FEAT_HPMN0 is not implemented, then the value 0 is reserved.

If this field is set to a reserved value, then the following **CONSTRAINED UNPREDICTABLE** behaviors apply:

- The value returned by a direct read of HDCR.HPMN is **UNKNOWN**.
- The number of event counters in each of the first and second ranges is **UNKNOWN**. That is, either:
  - The PE behaves as if HDCR.HPMN is set to an **UNKNOWN** nonzero value less than or equal to NUM_PMU_COUNTERS.
  - All counters are in the second range and none are in the first range.

The reset behavior of this field is:

- On a Warm reset, this field resets to the expression `NUM_PMU_COUNTERS`.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0001, CRm = 0b0001, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        R(t) = HDCR();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        R(t) = HDCR();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0001, CRm = 0b0001, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        HDCR() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        HDCR() = R(t);
    end;
end;
```
