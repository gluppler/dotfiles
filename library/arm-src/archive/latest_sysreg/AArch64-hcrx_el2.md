# HCRX_EL2 — Extended Hypervisor Configuration Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hcrx_el2.html)

Provides configuration controls for virtualization, including defining whether various operations are trapped to EL2.

### Configuration

This register is present only when FEAT_HCX is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HCRX_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

HCRX_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:37]` | RES0 |
| `[36]` | FNB |
| `[35]` | VTLBIDOSEn |
| `[34]` | NVnTTLBOS |
| `[33]` | NVnTTLBIS |
| `[32]` | NVnTTLB |
| `[31]` | FDIT |
| `[30:28]` | RES0 |
| `[27]` | NVTGE |
| `[26]` | SRMASKEn |
| `[25]` | VTLBIDEn |
| `[24]` | PACMEn |
| `[23]` | EnFPM |
| `[22]` | GCSEn |
| `[21]` | EnIDCP128 |
| `[20]` | EnSDERR |
| `[19]` | TMEA |
| `[18]` | EnSNERR |
| `[17]` | D128En |
| `[16]` | PTTWI |
| `[15]` | SCTLR2En |
| `[14]` | TCR2En |
| `[13:12]` | RES0 |
| `[11]` | MSCEn |
| `[10]` | MCE2 |
| `[9]` | CMOW |
| `[8]` | VFNMI |
| `[7]` | VINMI |
| `[6]` | TALLINT |
| `[5]` | SMPME |
| `[4]` | FGTnXS |
| `[3]` | FnXS |
| `[2]` | EnASR |
| `[1]` | EnALS |
| `[0]` | EnAS0 |

#### Bits [63:37]

Reserved, **RES0**.

#### FNB, bit [36] when FEAT_TLBID is implemented

This field, evaluated with [HCR_EL2](AArch64-hcr_el2.md).FB, configures how TLBI and IC instructions are broadcast when executed from EL1.

For a description of the values derived by evaluating FB and FNB together, see [HCR_EL2](AArch64-hcr_el2.md).FB.

The Effective value of this field is 0 if any of the following apply:

- EL2 is not enabled in the current Security state.
- [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.FNB == '1'.

#### Otherwise

The Effective value of this bit is 0.

Access to this field is ****RES0****.

#### VTLBIDOSEn, bit [35] when FEAT_TLBID is implemented

Enable application of VTLBIDOS transformations.

This control applies to `TLBI OS` instructions executed at EL1.

| VTLBIDOSEn | Meaning |
| --- | --- |
| 0b0 | TLBI OS operations executed at EL1 are not transformed by [VTLBIDOS\<n\>_EL2](AArch64-vtlbidosn_el2.md). |
| 0b1 | TLBI OS operations executed at EL1 are transformed by [VTLBIDOS\<n\>_EL2](AArch64-vtlbidosn_el2.md). |

The Effective value of this field is 0 if any of the following apply:

- [SCR_EL3](AArch64-scr_el3.md).VTLBIDEn is 0.
- EL2 is not enabled in the current Security state.
- [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.VTLBIDOSEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### NVnTTLBOS, bit [34] when FEAT_NV3 is implemented

Nested Virtualization override of [HCR_EL2](AArch64-hcr_el2.md).{TTLB, TTLBOS} for `TLBI E1` instructions that specify the OS Shareability domain.

| NVnTTLBOS | Meaning |
| --- | --- |
| 0b0 | This control does not affect trapping of the specified instructions. |
| 0b1 | If [NVHCR_EL2](AArch64-nvhcr_el2.md).TGE is 1, `TLBI E1OS` instructions that apply to stage 1 of the EL1&0 translation regime have their architected effect instead of being trapped by [HCR_EL2](AArch64-hcr_el2.md).{TTLB, TTLBOS}. |

If the Effective value of HCRX_EL2.NVTGE is 0, this field is ignored and has an Effective value of 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.NVnTTLBOS == '1'.

#### Otherwise

Reserved, **RES0**.

#### NVnTTLBIS, bit [33] when FEAT_NV3 is implemented

Nested Virtualization override of [HCR_EL2](AArch64-hcr_el2.md).{TTLB, TTLBIS} for `TLBI E1` instructions that specify the IS Shareability domain.

| NVnTTLBIS | Meaning |
| --- | --- |
| 0b0 | This control does not affect trapping of the specified instructions. |
| 0b1 | If [NVHCR_EL2](AArch64-nvhcr_el2.md).TGE is 1, `TLBI E1IS` instructions that apply to stage 1 of the EL1&0 translation regime have their architected effect instead of being trapped by [HCR_EL2](AArch64-hcr_el2.md).{TTLB, TTLBIS}. |

If the Effective value of HCRX_EL2.NVTGE is 0, this field is ignored and has an Effective value of 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.NVnTTLBIS == '1'.

#### Otherwise

Reserved, **RES0**.

#### NVnTTLB, bit [32] when FEAT_NV3 is implemented

Nested Virtualization override of [HCR_EL2](AArch64-hcr_el2.md).TTLB for `TLBI E1` instructions that do not specify an IS or OS Shareability domain.

| NVnTTLB | Meaning |
| --- | --- |
| 0b0 | This control does not affect trapping of the specified instructions. |
| 0b1 | If [NVHCR_EL2](AArch64-nvhcr_el2.md).TGE is 1, `TLBI E1` instructions that apply to stage 1 of the EL1&0 translation regime and do not specify an IS or OS Shareability domain have their architected effect instead of being trapped by [HCR_EL2](AArch64-hcr_el2.md).TTLB. |

If the Effective value of HCRX_EL2.NVTGE is 0, this field is ignored and has an Effective value of 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.NVnTTLB == '1'.

#### Otherwise

Reserved, **RES0**.

#### FDIT, bit [31] when FEAT_FDIT is implemented

Enforce data-independent timing for execution at EL1 and EL0.

| FDIT | Meaning |
| --- | --- |
| 0b0 | This control does not affect data-independent timing of execution. |
| 0b1 | Data-independent timing of execution is enforced. |

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this bit has no effect on execution.

The Effective value of this field is 0 when any of the following are true:

- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.
- EL2 is not implemented or not enabled in the current Security state.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.FDIT == '1'.

#### Otherwise

Reserved, **RES0**.

#### Bits [30:28]

Reserved, **RES0**.

#### NVTGE, bit [27] when FEAT_NV3 is implemented

Nested Virtualization Guest TGE behavior enable.

EL1 accesses to [HCR_EL2](AArch64-hcr_el2.md) are redirected to [NVHCR_EL2](AArch64-nvhcr_el2.md).

If FEAT_SRMASK2 is implemented, EL1 accesses to HCRX_EL2 are redirected to [NVHCRX_EL2](AArch64-nvhcrx_el2.md).

| NVTGE | Meaning |
| --- | --- |
| 0b0 | [NVHCR_EL2](AArch64-nvhcr_el2.md).TGE is ignored and EL1 accesses to [HCR_EL2](AArch64-hcr_el2.md) are not redirected to [NVHCR_EL2](AArch64-nvhcr_el2.md). |
| 0b1 | EL1 accesses to [HCR_EL2](AArch64-hcr_el2.md) are redirected to [NVHCR_EL2](AArch64-nvhcr_el2.md) instead of being transformed to loads and stores. [NVHCR_EL2](AArch64-nvhcr_el2.md).TGE is considered for ERET and TLBI traps.<br>If FEAT_SRMASK2 is implemented, EL1 accesses to HCRX_EL2 are redirected to [NVHCRX_EL2](AArch64-nvhcrx_el2.md) instead of being transformed to loads and stores. |

This field has an Effective value of 0 if any of the following apply:

- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{NV, NV1, NV2} is not {1, 0, 1}.
- EL3 is implemented and [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.
- EL3 is implemented and [SCR2_EL3](AArch64-scr2_el3.md).NV3En is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.NVTGE == '1'.

#### Otherwise

Reserved, **RES0**.

#### SRMASKEn, bit [26] when FEAT_SRMASK is implemented

If EL1 is using AArch64, accesses to the following registers are trapped to EL2 and reported using EC syndrome value `0x18`:

- [CPACRMASK_EL1](AArch64-cpacrmask_el1.md).
- [SCTLRMASK_EL1](AArch64-sctlrmask_el1.md).
- [SCTLR2MASK_EL1](AArch64-sctlr2mask_el1.md).
- [TCRMASK_EL1](AArch64-tcrmask_el1.md).
- [TCR2MASK_EL1](AArch64-tcr2mask_el1.md).
- [ACTLRMASK_EL1](AArch64-actlrmask_el1.md), if it is implemented.

| SRMASKEn | Meaning |
| --- | --- |
| 0b0 | EL1 accesses to the specified EL1 registers are trapped to EL2. The values in the registers are treated as 0. |
| 0b1 | This control does not cause any instructions to be trapped. |

Traps generated by this control have a lower priority than traps generated by the [HFGRTR2_EL2](AArch64-hfgrtr2_el2.md) and [HFGWTR2_EL2](AArch64-hfgwtr2_el2.md) controls.

When EL2 is not implemented or not enabled in the current Security state, the Effective value of this field is 1.

Otherwise, when the Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.SRMASKEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### VTLBIDEn, bit [25] when FEAT_TLBID is implemented

Enable application of VTLBID transformations.

This control applies to `TLBI IS` and `IC IALLUIS` instructions executed at EL1.

This control additionally applies to `TLBI` and `IC IALLU` instructions executed at EL1, if they apply to the Inner Shareable shareability domain as the result of [HCR_EL2](AArch64-hcr_el2.md).FB configuration.

| VTLBIDEn | Meaning |
| --- | --- |
| 0b0 | TLBI operations executed at EL1 are not transformed by [VTLBID\<n\>_EL2](AArch64-vtlbidn_el2.md). |
| 0b1 | TLBI operations executed at EL1 are transformed by [VTLBID\<n\>_EL2](AArch64-vtlbidn_el2.md). |

The Effective value of this field is 0 if any of the following apply:

- [SCR_EL3](AArch64-scr_el3.md).VTLBIDEn is 0.
- EL2 is not enabled in the current Security state.
- [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.VTLBIDEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### PACMEn, bit [24] when FEAT_PAuth_LR is implemented

PACM Enable. Controls the effect of a PACM instruction at EL1 and EL0.

| PACMEn | Meaning |
| --- | --- |
| 0b0 | The effects of PACM are disabled at EL1 and EL0, regardless of the value in any other controls. |
| 0b1 | This control does not disable the effect of PACM at EL1 and EL0. |

The Effective value of this field is 1 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.

The Effective value of this field is 0 when all of the following are true:

- EL2 is implemented and enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.PACMEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnFPM, bit [23] when FEAT_FPMR is implemented

Enables direct and indirect accesses to [FPMR](AArch64-fpmr.md) from EL0 and EL1.

When accesses to FPMR are disabled by this control:

- Direct accesses to [FPMR](AArch64-fpmr.md) from EL0 and EL1 are trapped to EL2 and reported using EC syndrome value `0x18`.
- Execution of FP8 data-processing instructions that indirectly access [FPMR](AArch64-fpmr.md) is **UNDEFINED** at EL0 and EL1.

| EnFPM | Meaning |
| --- | --- |
| 0b0 | Direct and indirect accesses to [FPMR](AArch64-fpmr.md) are disabled at EL1 and EL0. |
| 0b1 | This control does not cause any instructions to be trapped. |

Traps are not taken if there is a higher priority exception generated by the access.

The Effective value of this field is 1 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.

The Effective value of this field is 0 when all of the following are true:

- EL2 is implemented and enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.EnFPM == '1'.

#### Otherwise

Reserved, **RES0**.

#### GCSEn, bit [22] when FEAT_GCS is implemented

Guarded Control Stack enable. Controls Guarded Control Stack behavior at EL1 and EL0.

| GCSEn | Meaning |
| --- | --- |
| 0b0 | The Guarded Control Stack is disabled at EL1 and EL0. |
| 0b1 | Guarded Control Stack behavior at EL1 and EL0 is not affected by mechanism. |

The Effective value of this field is 1 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.

The Effective value of this field is 0 when all of the following are true:

- EL2 is implemented and enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.GCSEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnIDCP128, bit [21] when FEAT_SYSREG128 is implemented

Enables access to **IMPLEMENTATION DEFINED** 128-bit System registers.

| EnIDCP128 | Meaning |
| --- | --- |
| 0b0 | Execution of MRRS and MSRR instructions at EL1 and El0 to the encodings reserved for **IMPLEMENTATION DEFINED** functionality are trapped to EL2 using EC syndrome value `0x14`, unless the access generates a higher priority exception.<br>Disables the functionality of the 128-bit **IMPLEMENTATION DEFINED** System registers that are accessible at EL2. |
| 0b1 | No accesses are trapped by this control. |

The Effective value of this field is 1 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.

The Effective value of this field is 0 when all of the following are true:

- EL2 is implemented and enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.EnIDCP128 == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnSDERR, bit [20] when FEAT_ADERR is implemented

Enable Synchronous Device Read Error. Override [SCTLR2_EL1](AArch64-sctlr2_el1.md).EnADERR.

| EnSDERR | Meaning |
| --- | --- |
| 0b0 | This field has no effect on External aborts on Device memory reads in the EL1&0 translation regime. |
| 0b1 | External abort on Device memory reads generate synchronous Data Abort exceptions in the EL1&0 translation regime. |

Implementation-specific exceptions to applications of this field are described in 'Taking error exceptions'.

Setting this field to 1 does not guarantee that the PE is able to take a synchronous Data Abort exception for an External abort on a Device memory read in every case. There might be implementation-specific circumstances when an error on a load cannot be taken synchronously. These circumstances should be rare enough that treating such occurrences as fatal does not cause a significant increase in failure rate.

If FEAT_SVE is implemented, HCRX_EL2.EnSDERR is 1, and the access generating the External abort is due to any Active element of an SVE Non-fault vector load instruction or an Active element that is not the First active element of an SVE First-fault vector load instruction, then no exception is generated and the External abort is reported in the FFR.

Setting this field to 1 might have a performance impact for Device memory reads.

This field is ignored by the PE and has an Effective value of 0 when any of the following are true:

- All of the following are true:
  - FEAT_ANERR is implemented.
  - [ID_AA64MMFR3_EL1](AArch64-id_aa64mmfr3_el1.md).ADERR reads as `0b0010`.
  - HCRX_EL2.{EnSDERR, EnSNERR} == {1, 0}.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.
- EL2 is not implemented or not enabled in the current Security state.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.EnSDERR == '1'.

#### Otherwise

Reserved, **RES0**.

#### TMEA, bit [19] when FEAT_DoubleFault2 is implemented

Trap Masked External Aborts. Controls whether a masked error exception at a lower Exception level is taken to EL2.

| TMEA | Meaning |
| --- | --- |
| 0b0 | Synchronous External abort exceptions, physical SError exceptions, and delegated SError exceptions at EL1 and EL0 are unaffected by this mechanism. That is, these exceptions are not taken to EL2 unless routed to EL2 by another control.<br>Virtual SError exceptions are not enabled by this mechanism. |
| 0b1 | When executing at Exception levels below EL2, if EL2 is enabled in the current Security state, then all of the following apply:<br>• When PSTATE.A is 1, synchronous External abort exceptions are taken to EL2, unless they are routed to EL3.<br>• Masked physical SError exceptions are taken to EL2, unless they are routed to EL3.<br>• If FEAT_E3DSE is implemented, then masked delegated SError exceptions enabled by [SCR_EL3](AArch64-scr_el3.md).DSE are taken to EL2.<br>• If [HCR_EL2](AArch64-hcr_el2.md).TGE is 0, then virtual SError exceptions are enabled. |

The Effective value of this field is 0 when any of the following are true:

- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.
- EL2 is not implemented or not enabled in the current Security state.

Virtual SError exceptions are disabled when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).AMO is 0 and the Effective value of HCRX_EL2.TMEA is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.TMEA == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnSNERR, bit [18] when FEAT_ANERR is implemented

Enable Synchronous Normal Read Error. Override [SCTLR2_EL1](AArch64-sctlr2_el1.md).EnANERR.

| EnSNERR | Meaning |
| --- | --- |
| 0b0 | This field has no effect on External aborts on Normal memory reads in the EL1&0 translation regime. |
| 0b1 | External abort on Normal memory reads generate synchronous Data Abort exceptions in the EL1&0 translation regime. |

Implementation-specific exceptions to applications of this field are described in 'Taking error exceptions'.

Setting this field to 1 does not guarantee that the PE is able to take a synchronous Data Abort exception for an External abort on a Normal memory read in every case. There might be implementation-specific circumstances when an error on a load cannot be taken synchronously. These circumstances should be rare enough that treating such occurrences as fatal does not cause a significant increase in failure rate.

If FEAT_SVE is implemented, HCRX_EL2.EnSNERR is 1, and the access generating the External abort is due to any Active element of an SVE Non-fault vector load instruction or an Active element that is not the First active element of an SVE First-fault vector load instruction, then no exception is generated and the External abort is reported in the FFR.

Setting this field to 1 might have a performance impact for Normal memory reads.

This field is ignored by the PE and has an Effective value of 0 when any of the following are true:

- All of the following are true:
  - FEAT_ADERR is implemented.
  - [ID_AA64MMFR3_EL1](AArch64-id_aa64mmfr3_el1.md).ANERR reads as `0b0010`.
  - HCRX_EL2.{EnSDERR, EnSNERR} == {0, 1}.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.
- EL2 is not implemented or not enabled in the current Security state.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.EnSNERR == '1'.

#### Otherwise

Reserved, **RES0**.

#### D128En, bit [17] when FEAT_D128 is implemented

128-bit System Register trap control. Enable access to 128-bit System Registers that relate to VMSAv9-128 using `MRRS`, `MSRR` instructions.

If EL1 is using AArch64, accesses to the following registers are trapped to EL2 and reported using EC syndrome value `0x14`:

- [TTBR0_EL1](AArch64-ttbr0_el1.md).
- [TTBR1_EL1](AArch64-ttbr1_el1.md).
- If FEAT_THE is implemented, [RCWMASK_EL1](AArch64-rcwmask_el1.md), [RCWSMASK_EL1](AArch64-rcwsmask_el1.md).
- [PAR_EL1](AArch64-par_el1.md).

| D128En | Meaning |
| --- | --- |
| 0b0 | EL1 accesses to the specified registers are disabled, and trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

When EL2 is not implemented or not enabled in the current Security state, the Effective value of this field is 1.

Otherwise, when the Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.D128En == '1'.

#### Otherwise

Reserved, **RES0**.

#### PTTWI, bit [16] when FEAT_THE is implemented

Permit Translation Table Walk Incoherence.

Permits RCWS instructions to generate writes that have the Reduced Coherence property.

| PTTWI | Meaning |
| --- | --- |
| 0b0 | Write accesses generated by RCWS at EL1 and EL0 do not have the Reduced Coherence property. |
| 0b1 | Write accesses generated by RCWS at EL1 and EL0 have the Reduced Coherence property, if enabled by [TCR2_EL1](AArch64-tcr2_el1.md).PTTWI. |

The Effective value of this field is 1 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.

The Effective value of this field is 0 when all of the following are true:

- EL2 is implemented and enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

This field is permitted to be cached in TLB.

This field is permitted to be implemented as a read-only field with a fixed value of 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.PTTWI == '1'.

#### Otherwise

Reserved, **RES0**.

#### SCTLR2En, bit [15] when FEAT_SCTLR2 is implemented

[SCTLR2_EL1](AArch64-sctlr2_el1.md) Enable. In AArch64 state, accesses to [SCTLR2_EL1](AArch64-sctlr2_el1.md) are trapped to EL2 and reported using EC syndrome value `0x18`.

| SCTLR2En | Meaning |
| --- | --- |
| 0b0 | Accesses to [SCTLR2_EL1](AArch64-sctlr2_el1.md) at EL1 are trapped to EL2, unless the access generates a higher priority exception. The value in [SCTLR2_EL1](AArch64-sctlr2_el1.md) is treated as 0. |
| 0b1 | This control does not cause any instructions to be trapped. |

When EL2 is not implemented or not enabled in the current Security state, the Effective value of this field is 1.

Otherwise, when the Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.SCTLR2En == '1'.

#### Otherwise

Reserved, **RES0**.

#### TCR2En, bit [14] when FEAT_TCR2 is implemented

[TCR2_EL1](AArch64-tcr2_el1.md) Enable. In AArch64 state, accesses to [TCR2_EL1](AArch64-tcr2_el1.md) are trapped to EL2 and reported using EC syndrome value `0x18`.

| TCR2En | Meaning |
| --- | --- |
| 0b0 | Accesses to [TCR2_EL1](AArch64-tcr2_el1.md) at EL1 are trapped to EL2, unless the access generates a higher priority exception. The value in [TCR2_EL1](AArch64-tcr2_el1.md) is treated as 0. |
| 0b1 | This control does not cause any instructions to be trapped. |

When EL2 is not implemented or not enabled in the current Security state, the Effective value of this field is 1.

Otherwise, when the Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.TCR2En == '1'.

#### Otherwise

Reserved, **RES0**.

#### Bits [13:12]

Reserved, **RES0**.

#### MSCEn, bit [11] when FEAT_MOPS is implemented

Memory Set and Memory Copy instructions Enable. Enables execution of the CPY*, SETG*, SETP*, SETM*, and SETE* instructions at EL1 or EL0.

| MSCEn | Meaning |
| --- | --- |
| 0b0 | Execution of the Memory Copy and Memory Set instructions is **UNDEFINED** at EL1 or EL0. |
| 0b1 | This control does not cause any instructions to be **UNDEFINED**. |

The Effective value of this field is 1 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.

The Effective value of this field is 0 when all of the following are true:

- EL2 is implemented and enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.MSCEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### MCE2, bit [10] when FEAT_MOPS is implemented

Controls Memory Copy and Memory Set exceptions generated as part of attempting to execute the Memory Copy and Memory Set instructions from EL1.

| MCE2 | Meaning |
| --- | --- |
| 0b0 | Memory Copy and Memory Set exceptions generated from EL1 are taken to EL1. |
| 0b1 | Memory Copy and Memory Set exceptions generated from EL1 are taken to EL2. |

The Effective value of this field is 0 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.MCE2 == '1'.

#### Otherwise

Reserved, **RES0**.

#### CMOW, bit [9] when FEAT_CMOW is implemented

Controls the required permissions for the following cache maintenance instructions executed at EL1 or EL0:

- Any DC instruction that operates by VA and performs a clean and invalidate operation.
- Any IC instruction that operates by VA.

| CMOW | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to generate a stage 2 Permission fault. |
| 0b1 | For these instructions, when executed at EL1 or EL0, the absence of stage 2 write permission generates a stage 2 permission fault. |

For more information, see:

- Stage 2 permissions.
- Implications of enabling the dirty state management mechanism.

The Effective value of this field is 0 when any of the following are true:

- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.
- EL2 is not implemented or not enabled in the current Security state.

This field is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.CMOW == '1'.

#### Otherwise

Reserved, **RES0**.

#### VFNMI, bit [8] when FEAT_NMI is implemented

Virtual FIQ Interrupt with Superpriority. Enables signaling of virtual FIQ interrupts with Superpriority.

| VFNMI | Meaning |
| --- | --- |
| 0b0 | When [HCR_EL2](AArch64-hcr_el2.md).VF is 1, a signaled pending virtual FIQ interrupt does not have Superpriority. |
| 0b1 | When [HCR_EL2](AArch64-hcr_el2.md).VF is 1, a signaled pending virtual FIQ interrupt has Superpriority. |

When [HCR_EL2](AArch64-hcr_el2.md).VF is 0, this field has no effect.

The Effective value of this field is 0 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.VFNMI == '1'.

#### Otherwise

Reserved, **RES0**.

#### VINMI, bit [7] when FEAT_NMI is implemented

Virtual IRQ Interrupt with Superpriority. Enables signaling of virtual IRQ interrupts with Superpriority.

| VINMI | Meaning |
| --- | --- |
| 0b0 | When [HCR_EL2](AArch64-hcr_el2.md).VI is 1, a signaled pending virtual IRQ interrupt does not have Superpriority. |
| 0b1 | When [HCR_EL2](AArch64-hcr_el2.md).VI is 1, a signaled pending virtual IRQ interrupt has Superpriority. |

When [HCR_EL2](AArch64-hcr_el2.md).VI is 0, this field has no effect.

The Effective value of this field is 0 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.VINMI == '1'.

#### Otherwise

Reserved, **RES0**.

#### TALLINT, bit [6] when FEAT_NMI is implemented

Traps the following writes at EL1 using AArch64 to EL2, when EL2 is implemented and enabled:

- MSR (register) writes of [ALLINT](AArch64-allint.md).
- MSR (immediate) writes of [ALLINT](AArch64-allint.md) with a value of 1.

| TALLINT | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | The specified MSR accesses at EL1 using AArch64 are trapped to EL2. |

The Effective value of this field is 0 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.TALLINT == '1'.

#### Otherwise

Reserved, **RES0**.

#### SMPME, bit [5] when FEAT_SME is implemented

Streaming Mode Priority Mapping Enable.

Controls mapping of the value of [SMPRI_EL1](AArch64-smpri_el1.md).Priority for streaming execution priority at EL0 or EL1.

| SMPME | Meaning |
| --- | --- |
| 0b0 | The effective priority value is taken from [SMPRI_EL1](AArch64-smpri_el1.md).Priority. |
| 0b1 | The effective priority value is:<br>• When the current Exception level is EL2 or EL3, the value of [SMPRI_EL1](AArch64-smpri_el1.md).Priority.<br>• When the current Exception level is EL0 or EL1, the value of the [SMPRIMAP_EL2](AArch64-smprimap_el2.md) field corresponding to the value of [SMPRI_EL1](AArch64-smpri_el1.md).Priority. |

When [SMIDR_EL1](AArch64-smidr_el1.md).SMPS is '0', this field is **RES0**.

The Effective value of this field is 0 when any of the following are true:

- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.
- EL2 is not implemented or not enabled in the current Security state.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.SMPME == '1'.

#### Otherwise

Reserved, **RES0**.

#### FGTnXS, bit [4] when FEAT_XS is implemented

Determines if the fine-grained traps in [HFGITR_EL2](AArch64-hfgitr_el2.md) that apply to each of the TLBI maintenance instructions that are accessible at EL1 also apply to the corresponding TLBI maintenance instructions with the nXS qualifier.

| FGTnXS | Meaning |
| --- | --- |
| 0b0 | The fine-grained trap in the [HFGITR_EL2](AArch64-hfgitr_el2.md) that applies to a TLBI maintenance instruction at EL1 also applies to the corresponding TLBI instruction with the nXS qualifier at EL1. |
| 0b1 | The fine-grained trap in the [HFGITR_EL2](AArch64-hfgitr_el2.md) that applies to a TLBI maintenance instruction at EL1 does not apply to the corresponding TLBI instruction with the nXS qualifier at EL1. |

The Effective value of this field is 0 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.FGTnXS == '1'.

#### Otherwise

Reserved, **RES0**.

#### FnXS, bit [3] when FEAT_XS is implemented

Determines the behavior of TLBI instructions affected by the XS attribute.

This control field also determines whether an AArch64 DSB instruction behaves as a DSB instruction with an nXS qualifier when executed at EL0 and EL1.

| FnXS | Meaning |
| --- | --- |
| 0b0 | This control does not have any effect on the behavior of the TLBI maintenance instructions. |
| 0b1 | A TLBI maintenance instruction without the nXS qualifier executed at EL1 behaves in the same way as the corresponding TLBI maintenance instruction with the nXS qualifier.<br>An AArch64 DSB instruction that applies to both loads and stores executed at EL1 or EL0 behaves in the same way as the corresponding DSB instruction with the nXS qualifier executed at EL1 or EL0. |

The Effective value of this field is 0 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

This field is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.FnXS == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnASR, bit [2] when FEAT_LS64_V is implemented

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, traps execution of the following instructions at EL0 or EL1 to EL2:

- `ST64BV`.
- If FEAT_LSC64B is implemented, `STL64BV`.

| EnASR | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions at EL0 are trapped to EL2 if the execution is not trapped by [SCTLR_EL1](AArch64-sctlr_el1.md).EnASR.<br>Execution of the specified instructions at EL1 are trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

A trap of an `ST64BV` instruction is reported using EC syndrome value `0x0A`, with an ISS code of `0x0000000`.

A trap of an `STL64BV` instruction is reported using EC syndrome value `0x0A`, with an ISS code of `0x0000006`.

The Effective value of this field is 1 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.

The Effective value of this field is 0 when all of the following are true:

- EL2 is implemented and enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.EnASR == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnALS, bit [1] when FEAT_LS64 is implemented

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, traps execution of the following instructions at EL0 or EL1 to EL2:

- `LD64B` or `ST64B`.
- If FEAT_LSC64B is implemented, `LDA64B` or `STL64B`.

| EnALS | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions at EL0 are trapped to EL2 if the execution is not trapped by [SCTLR_EL1](AArch64-sctlr_el1.md).EnALS.<br>Execution of the specified instructions at EL1 are trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

A trap of an `LD64B` or `ST64B` instruction is reported using EC syndrome value `0x0A`, with an ISS code of `0x0000002`.

A trap of an `LDA64B` or `STL64B` instruction is reported using EC syndrome value `0x0A`, with an ISS code of `0x0000008`.

The Effective value of this field is 1 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.

The Effective value of this field is 0 when all of the following are true:

- EL2 is implemented and enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.EnALS == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnAS0, bit [0] when FEAT_LS64_ACCDATA is implemented

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, traps execution of the following instructions at EL0 or EL1 to EL2:

- `ST64BV0`.
- If FEAT_LSC64B is implemented, `STL64BV0`.

| EnAS0 | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions at EL0 are trapped to EL2 if the execution is not trapped by [SCTLR_EL1](AArch64-sctlr_el1.md).EnAS0.<br>Execution of the specified instructions at EL1 are trapped to EL2. |
| 0b1 | This control does not cause any instructions to be trapped. |

A trap of an `ST64BV0` instruction is reported using EC syndrome value `0x0A`, with an ISS code of `0x0000001`.

A trap of an `STL64BV0` instruction is reported using EC syndrome value `0x0A`, with an ISS code of `0x0000007`.

The Effective value of this field is 1 when any of the following are true:

- EL2 is not implemented or not enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.

The Effective value of this field is 0 when all of the following are true:

- EL2 is implemented and enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.
- The Effective value of [SCR_EL3](AArch64-scr_el3.md).HXEn is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRXMASK_EL2.EnAS0 == '1'.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HCRX_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_HCX) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HXEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        if IsFeatureImplemented(FEAT_SRMASK2) && EffectiveHCRX_EL2_NVTGE() == '1' && (!HaveEL(EL3) || SCR2_EL3().SRMASK2En == '1') then
            X{64}(t) = NVHCRX_EL2();
        else
            X{64}(t) = NVMem(0x0A0);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().HXEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = HCRX_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HCRX_EL2();
end;
```

```asm
MSR HCRX_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_HCX) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HXEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        if IsFeatureImplemented(FEAT_SRMASK2) && EffectiveHCRX_EL2_NVTGE() == '1' && (!HaveEL(EL3) || SCR2_EL3().SRMASK2En == '1') then
            NVHCRX_EL2() = X{64}(t);
        else
            NVMem(0x0A0) = X{64}(t);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().HXEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        HCRX_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HCRX_EL2() = X{64}(t);
end;
```
