# HFGITR_EL2 — Hypervisor Fine-Grained Instruction Trap Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hfgitr_el2.html)

Provides instruction trap controls.

### Configuration

This register is present only when FEAT_FGT is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HFGITR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

HFGITR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | PSBCSYNC |
| `[62]` | ATS1E1A |
| `[61]` | RES0 |
| `[60]` | COSPRCTX |
| `[59]` | nGCSEPP |
| `[58]` | nGCSSTR_EL1 |
| `[57]` | nGCSPUSHM_EL1 |
| `[56]` | nBRBIALL |
| `[55]` | nBRBINJ |
| `[54]` | DCCVAC |
| `[53]` | SVC_EL1 |
| `[52]` | SVC_EL0 |
| `[51]` | ERET |
| `[50]` | CPPRCTX |
| `[49]` | DVPRCTX |
| `[48]` | CFPRCTX |
| `[47]` | TLBIVAALE1 |
| `[46]` | TLBIVALE1 |
| `[45]` | TLBIVAAE1 |
| `[44]` | TLBIASIDE1 |
| `[43]` | TLBIVAE1 |
| `[42]` | TLBIVMALLE1 |
| `[41]` | TLBIRVAALE1 |
| `[40]` | TLBIRVALE1 |
| `[39]` | TLBIRVAAE1 |
| `[38]` | TLBIRVAE1 |
| `[37]` | TLBIRVAALE1IS |
| `[36]` | TLBIRVALE1IS |
| `[35]` | TLBIRVAAE1IS |
| `[34]` | TLBIRVAE1IS |
| `[33]` | TLBIVAALE1IS |
| `[32]` | TLBIVALE1IS |
| `[31]` | TLBIVAAE1IS |
| `[30]` | TLBIASIDE1IS |
| `[29]` | TLBIVAE1IS |
| `[28]` | TLBIVMALLE1IS |
| `[27]` | TLBIRVAALE1OS |
| `[26]` | TLBIRVALE1OS |
| `[25]` | TLBIRVAAE1OS |
| `[24]` | TLBIRVAE1OS |
| `[23]` | TLBIVAALE1OS |
| `[22]` | TLBIVALE1OS |
| `[21]` | TLBIVAAE1OS |
| `[20]` | TLBIASIDE1OS |
| `[19]` | TLBIVAE1OS |
| `[18]` | TLBIVMALLE1OS |
| `[17]` | ATS1E1WP |
| `[16]` | ATS1E1RP |
| `[15]` | ATS1E0W |
| `[14]` | ATS1E0R |
| `[13]` | ATS1E1W |
| `[12]` | ATS1E1R |
| `[11]` | DCZVA |
| `[10]` | DCCIVAC |
| `[9]` | DCCVADP |
| `[8]` | DCCVAP |
| `[7]` | DCCVAU |
| `[6]` | DCCISW |
| `[5]` | DCCSW |
| `[4]` | DCISW |
| `[3]` | DCIVAC |
| `[2]` | ICIVAU |
| `[1]` | ICIALLU |
| `[0]` | ICIALLUIS |

#### PSBCSYNC, bit [63] when FEAT_SPEv1p5 is implemented

Trap execution of PSB CSYNC at EL1 and EL0 using AArch64 to EL2.

| PSBCSYNC | Meaning |
| --- | --- |
| 0b0 | Execution of PSB CSYNC is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of PSB CSYNC at EL1 and EL0 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x0A`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ATS1E1A, bit [62] when FEAT_ATS1A is implemented

Trap execution of [AT S1E1A](AArch64-at-s1e1a.md) at EL1 using AArch64 to EL2.

| ATS1E1A | Meaning |
| --- | --- |
| 0b0 | Execution of [AT S1E1A](AArch64-at-s1e1a.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [AT S1E1A](AArch64-at-s1e1a.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [61]

Reserved, **RES0**.

#### COSPRCTX, bit [60] when FEAT_SPECRES2 is implemented

Trap execution of [COSP RCTX](AArch64-cosp-rctx.md) at EL1 and EL0 using AArch64 and execution of [COSPRCTX](AArch32-cosprctx.md) at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| COSPRCTX | Meaning |
| --- | --- |
| 0b0 | Execution of [COSP RCTX](AArch64-cosp-rctx.md) at EL1 and EL0 using AArch64 and execution of [COSPRCTX](AArch32-cosprctx.md) at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the instruction generates a higher priority exception:<br>• Execution of [COSP RCTX](AArch64-cosp-rctx.md) at EL1 and EL0 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`.<br>• Execution of [COSPRCTX](AArch32-cosprctx.md) at EL0 using AArch32 when EL1 is using AArch64 is trapped to EL2 and reported with EC syndrome value `0x03`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nGCSEPP, bit [59] when FEAT_GCS is implemented

Trap execution of any of the following AArch64 instructions at EL1 to EL2:

- `GCSPUSHX`.
- `GCSPOPCX`.

| nGCSEPP | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution at EL1 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |
| 0b1 | Execution of the specified instructions is not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nGCSSTR_EL1, bit [58] when FEAT_GCS is implemented

Trap execution of any of the following AArch64 instructions at EL1 to EL2:

- `GCSSTR`.
- `GCSSTTR` when PSTATE.[UAO](AArch64-uao.md) is 1.
- `GCSSTTR` when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{NV, NV1} is {1, 1}.

| nGCSSTR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution at EL1 using AArch64 of any of the specified instructions generates a GCS exception with EC syndrome value `0x2D`, unless the instruction generates a higher priority exception. |
| 0b1 | Execution of the specified instructions is not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nGCSPUSHM_EL1, bit [57] when FEAT_GCS is implemented

Trap execution of `GCSPUSHM` at EL1 using AArch64 to EL2.

| nGCSPUSHM_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of `GCSPUSHM` at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |
| 0b1 | Execution of `GCSPUSHM` is not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nBRBIALL, bit [56] when FEAT_BRBE is implemented

Trap execution of [BRB IALL](AArch64-brb-iall.md) at EL1 using AArch64 to EL2.

| nBRBIALL | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [BRB IALL](AArch64-brb-iall.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |
| 0b1 | Execution of [BRB IALL](AArch64-brb-iall.md) is not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### nBRBINJ, bit [55] when FEAT_BRBE is implemented

Trap execution of [BRB INJ](AArch64-brb-inj.md) at EL1 using AArch64 to EL2.

| nBRBINJ | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [BRB INJ](AArch64-brb-inj.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |
| 0b1 | Execution of [BRB INJ](AArch64-brb-inj.md) is not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DCCVAC, bit [54]

Trap execution of any of the following AArch64 instructions at EL1 and EL0 to EL2:

- [DC CVAC](AArch64-dc-cvac.md).
- [DC CGVAC](AArch64-dc-cgvac.md), if FEAT_MTE is implemented.
- [DC CGDVAC](AArch64-dc-cgdvac.md), if FEAT_MTE is implemented.
- [DC CVAOC](AArch64-dc-cvaoc.md), if FEAT_OCCMO is implemented.
- [DC CGDVAOC](AArch64-dc-cgdvaoc.md), if FEAT_OCCMO is implemented.

| DCCVAC | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then if the execution can be trapped, execution at EL1 and EL0 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### SVC_EL1, bit [53]

Trap execution of `SVC` at EL1 using AArch64 to EL2.

| SVC_EL1 | Meaning |
| --- | --- |
| 0b0 | Execution of `SVC` is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of `SVC` at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x15`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### SVC_EL0, bit [52]

Trap execution of `SVC` at EL0 using AArch64 and execution of `SVC` at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| SVC_EL0 | Meaning |
| --- | --- |
| 0b0 | Execution of `SVC` at EL0 using AArch64 and execution of `SVC` at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the instruction generates a higher priority exception:<br>• Execution of `SVC` at EL0 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x15`.<br>• Execution of `SVC` at EL0 using AArch32 when EL1 is using AArch64 is trapped to EL2 and reported with EC syndrome value `0x11`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### ERET, bit [51]

Trap execution of any of the following AArch64 instructions at EL1 to EL2:

- `ERET`.
- `ERETAA`, if FEAT_PAuth is implemented.
- `ERETAB`, if FEAT_PAuth is implemented.

| ERET | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution at EL1 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x1A`, unless the instruction generates a higher priority exception. |

If EL2 is implemented and enabled in the current Security state, [HCR_EL2](AArch64-hcr_el2.md).API == 0, and this field enables a fine-grained trap on the instruction, then execution at EL1 using AArch64 of `ERETAA` or `ERETAB` instructions is trapped to EL2 and reported with EC syndrome value `0x1A` with its associated ISS field, as the fine-grained trap has higher priority than the trap enabled by [HCR_EL2](AArch64-hcr_el2.md).API == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### CPPRCTX, bit [50] when FEAT_SPECRES is implemented

Trap execution of [CPP RCTX](AArch64-cpp-rctx.md) at EL1 and EL0 using AArch64 and execution of [CPPRCTX](AArch32-cpprctx.md) at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| CPPRCTX | Meaning |
| --- | --- |
| 0b0 | Execution of [CPP RCTX](AArch64-cpp-rctx.md) at EL1 and EL0 using AArch64 and execution of [CPPRCTX](AArch32-cpprctx.md) at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the instruction generates a higher priority exception:<br>• Execution of [CPP RCTX](AArch64-cpp-rctx.md) at EL1 and EL0 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`.<br>• Execution of [CPPRCTX](AArch32-cpprctx.md) at EL0 using AArch32 when EL1 is using AArch64 is trapped to EL2 and reported with EC syndrome value `0x03`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DVPRCTX, bit [49] when FEAT_SPECRES is implemented

Trap execution of [DVP RCTX](AArch64-dvp-rctx.md) at EL1 and EL0 using AArch64 and execution of [DVPRCTX](AArch32-dvprctx.md) at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| DVPRCTX | Meaning |
| --- | --- |
| 0b0 | Execution of [DVP RCTX](AArch64-dvp-rctx.md) at EL1 and EL0 using AArch64 and execution of [DVPRCTX](AArch32-dvprctx.md) at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the instruction generates a higher priority exception:<br>• Execution of [DVP RCTX](AArch64-dvp-rctx.md) at EL1 and EL0 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`.<br>• Execution of [DVPRCTX](AArch32-dvprctx.md) at EL0 using AArch32 when EL1 is using AArch64 is trapped to EL2 and reported with EC syndrome value `0x03`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CFPRCTX, bit [48] when FEAT_SPECRES is implemented

Trap execution of [CFP RCTX](AArch64-cfp-rctx.md) at EL1 and EL0 using AArch64 and execution of [CFPRCTX](AArch32-cfprctx.md) at EL0 using AArch32 when EL1 is using AArch64 to EL2.

| CFPRCTX | Meaning |
| --- | --- |
| 0b0 | Execution of [CFP RCTX](AArch64-cfp-rctx.md) at EL1 and EL0 using AArch64 and execution of [CFPRCTX](AArch32-cfprctx.md) at EL0 using AArch32 are not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then unless the instruction generates a higher priority exception:<br>• Execution of [CFP RCTX](AArch64-cfp-rctx.md) at EL1 and EL0 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`.<br>• Execution of [CFPRCTX](AArch32-cfprctx.md) at EL0 using AArch32 when EL1 is using AArch64 is trapped to EL2 and reported with EC syndrome value `0x03`. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIVAALE1, bit [47]

Trap execution of [TLBI VAALE1](AArch64-tlbi-vaale1.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VAALE1NXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VAALE1](AArch64-tlbip-vaale1.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VAALE1NXS.

| TLBIVAALE1 | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VAALE1](AArch64-tlbi-vaale1.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VAALE1](AArch64-tlbi-vaale1.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIVALE1, bit [46]

Trap execution of [TLBI VALE1](AArch64-tlbi-vale1.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VALE1NXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VALE1](AArch64-tlbip-vale1.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VALE1NXS.

| TLBIVALE1 | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VALE1](AArch64-tlbi-vale1.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VALE1](AArch64-tlbi-vale1.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIVAAE1, bit [45]

Trap execution of [TLBI VAAE1](AArch64-tlbi-vaae1.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VAAE1NXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VAAE1](AArch64-tlbip-vaae1.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VAAE1NXS.

| TLBIVAAE1 | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VAAE1](AArch64-tlbi-vaae1.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VAAE1](AArch64-tlbi-vaae1.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIASIDE1, bit [44]

Trap execution of [TLBI ASIDE1](AArch64-tlbi-aside1.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI ASIDE1NXS.

| TLBIASIDE1 | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI ASIDE1](AArch64-tlbi-aside1.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI ASIDE1](AArch64-tlbi-aside1.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIVAE1, bit [43]

Trap execution of [TLBI VAE1](AArch64-tlbi-vae1.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VAE1NXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VAE1](AArch64-tlbip-vae1.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VAE1NXS.

| TLBIVAE1 | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VAE1](AArch64-tlbi-vae1.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VAE1](AArch64-tlbi-vae1.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIVMALLE1, bit [42]

Trap execution of [TLBI VMALLE1](AArch64-tlbi-vmalle1.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VMALLE1NXS.

| TLBIVMALLE1 | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VMALLE1](AArch64-tlbi-vmalle1.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VMALLE1](AArch64-tlbi-vmalle1.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIRVAALE1, bit [41] when FEAT_TLBIRANGE is implemented

Trap execution of [TLBI RVAALE1](AArch64-tlbi-rvaale1.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVAALE1NXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVAALE1](AArch64-tlbip-rvaale1.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVAALE1NXS.

| TLBIRVAALE1 | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVAALE1](AArch64-tlbi-rvaale1.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVAALE1](AArch64-tlbi-rvaale1.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIRVALE1, bit [40] when FEAT_TLBIRANGE is implemented

Trap execution of [TLBI RVALE1](AArch64-tlbi-rvale1.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVALE1NXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVALE1](AArch64-tlbip-rvale1.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVALE1NXS.

| TLBIRVALE1 | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVALE1](AArch64-tlbi-rvale1.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVALE1](AArch64-tlbi-rvale1.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIRVAAE1, bit [39] when FEAT_TLBIRANGE is implemented

Trap execution of [TLBI RVAAE1](AArch64-tlbi-rvaae1.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVAAE1NXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVAAE1](AArch64-tlbip-rvaae1.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVAAE1NXS.

| TLBIRVAAE1 | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVAAE1](AArch64-tlbi-rvaae1.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVAAE1](AArch64-tlbi-rvaae1.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIRVAE1, bit [38] when FEAT_TLBIRANGE is implemented

Trap execution of [TLBI RVAE1](AArch64-tlbi-rvae1.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVAE1NXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVAE1](AArch64-tlbip-rvae1.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVAE1NXS.

| TLBIRVAE1 | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVAE1](AArch64-tlbi-rvae1.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVAE1](AArch64-tlbi-rvae1.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIRVAALE1IS, bit [37] when FEAT_TLBIRANGE is implemented

Trap execution of [TLBI RVAALE1IS](AArch64-tlbi-rvaale1is.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVAALE1ISNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVAALE1IS](AArch64-tlbip-rvaale1is.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVAALE1ISNXS.

| TLBIRVAALE1IS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVAALE1IS](AArch64-tlbi-rvaale1is.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVAALE1IS](AArch64-tlbi-rvaale1is.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIRVALE1IS, bit [36] when FEAT_TLBIRANGE is implemented

Trap execution of [TLBI RVALE1IS](AArch64-tlbi-rvale1is.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVALE1ISNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVALE1IS](AArch64-tlbip-rvale1is.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVALE1ISNXS.

| TLBIRVALE1IS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVALE1IS](AArch64-tlbi-rvale1is.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVALE1IS](AArch64-tlbi-rvale1is.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIRVAAE1IS, bit [35] when FEAT_TLBIRANGE is implemented

Trap execution of [TLBI RVAAE1IS](AArch64-tlbi-rvaae1is.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVAAE1ISNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVAAE1IS](AArch64-tlbip-rvaae1is.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVAAE1ISNXS.

| TLBIRVAAE1IS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVAAE1IS](AArch64-tlbi-rvaae1is.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVAAE1IS](AArch64-tlbi-rvaae1is.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIRVAE1IS, bit [34] when FEAT_TLBIRANGE is implemented

Trap execution of [TLBI RVAE1IS](AArch64-tlbi-rvae1is.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVAE1ISNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVAE1IS](AArch64-tlbip-rvae1is.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVAE1ISNXS.

| TLBIRVAE1IS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVAE1IS](AArch64-tlbi-rvae1is.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVAE1IS](AArch64-tlbi-rvae1is.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIVAALE1IS, bit [33]

Trap execution of [TLBI VAALE1IS](AArch64-tlbi-vaale1is.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VAALE1ISNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VAALE1IS](AArch64-tlbip-vaale1is.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VAALE1ISNXS.

| TLBIVAALE1IS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VAALE1IS](AArch64-tlbi-vaale1is.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VAALE1IS](AArch64-tlbi-vaale1is.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIVALE1IS, bit [32]

Trap execution of [TLBI VALE1IS](AArch64-tlbi-vale1is.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VALE1ISNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VALE1IS](AArch64-tlbip-vale1is.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VALE1ISNXS.

| TLBIVALE1IS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VALE1IS](AArch64-tlbi-vale1is.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VALE1IS](AArch64-tlbi-vale1is.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIVAAE1IS, bit [31]

Trap execution of [TLBI VAAE1IS](AArch64-tlbi-vaae1is.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VAAE1ISNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VAAE1IS](AArch64-tlbip-vaae1is.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VAAE1ISNXS.

| TLBIVAAE1IS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VAAE1IS](AArch64-tlbi-vaae1is.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VAAE1IS](AArch64-tlbi-vaae1is.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIASIDE1IS, bit [30]

Trap execution of [TLBI ASIDE1IS](AArch64-tlbi-aside1is.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI ASIDE1ISNXS.

| TLBIASIDE1IS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI ASIDE1IS](AArch64-tlbi-aside1is.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI ASIDE1IS](AArch64-tlbi-aside1is.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIVAE1IS, bit [29]

Trap execution of [TLBI VAE1IS](AArch64-tlbi-vae1is.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VAE1ISNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VAE1IS](AArch64-tlbip-vae1is.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VAE1ISNXS.

| TLBIVAE1IS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VAE1IS](AArch64-tlbi-vae1is.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VAE1IS](AArch64-tlbi-vae1is.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIVMALLE1IS, bit [28]

Trap execution of [TLBI VMALLE1IS](AArch64-tlbi-vmalle1is.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VMALLE1ISNXS.

| TLBIVMALLE1IS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VMALLE1IS](AArch64-tlbi-vmalle1is.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VMALLE1IS](AArch64-tlbi-vmalle1is.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TLBIRVAALE1OS, bit [27] when FEAT_TLBIRANGE is implemented and FEAT_TLBIOS is implemented

Trap execution of [TLBI RVAALE1OS](AArch64-tlbi-rvaale1os.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVAALE1OSNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVAALE1OS](AArch64-tlbip-rvaale1os.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVAALE1OSNXS.

| TLBIRVAALE1OS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVAALE1OS](AArch64-tlbi-rvaale1os.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVAALE1OS](AArch64-tlbi-rvaale1os.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIRVALE1OS, bit [26] when FEAT_TLBIRANGE is implemented and FEAT_TLBIOS is implemented

Trap execution of [TLBI RVALE1OS](AArch64-tlbi-rvale1os.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVALE1OSNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVALE1OS](AArch64-tlbip-rvale1os.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVALE1OSNXS.

| TLBIRVALE1OS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVALE1OS](AArch64-tlbi-rvale1os.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVALE1OS](AArch64-tlbi-rvale1os.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIRVAAE1OS, bit [25] when FEAT_TLBIRANGE is implemented and FEAT_TLBIOS is implemented

Trap execution of [TLBI RVAAE1OS](AArch64-tlbi-rvaae1os.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVAAE1OSNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVAAE1OS](AArch64-tlbip-rvaae1os.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVAAE1OSNXS.

| TLBIRVAAE1OS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVAAE1OS](AArch64-tlbi-rvaae1os.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVAAE1OS](AArch64-tlbi-rvaae1os.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIRVAE1OS, bit [24] when FEAT_TLBIRANGE is implemented and FEAT_TLBIOS is implemented

Trap execution of [TLBI RVAE1OS](AArch64-tlbi-rvae1os.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI RVAE1OSNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP RVAE1OS](AArch64-tlbip-rvae1os.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP RVAE1OSNXS.

| TLBIRVAE1OS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI RVAE1OS](AArch64-tlbi-rvae1os.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI RVAE1OS](AArch64-tlbi-rvae1os.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIVAALE1OS, bit [23] when FEAT_TLBIOS is implemented

Trap execution of [TLBI VAALE1OS](AArch64-tlbi-vaale1os.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VAALE1OSNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VAALE1OS](AArch64-tlbip-vaale1os.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VAALE1OSNXS.

| TLBIVAALE1OS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VAALE1OS](AArch64-tlbi-vaale1os.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VAALE1OS](AArch64-tlbi-vaale1os.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIVALE1OS, bit [22] when FEAT_TLBIOS is implemented

Trap execution of [TLBI VALE1OS](AArch64-tlbi-vale1os.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VALE1OSNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VALE1OS](AArch64-tlbip-vale1os.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VALE1OSNXS.

| TLBIVALE1OS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VALE1OS](AArch64-tlbi-vale1os.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VALE1OS](AArch64-tlbi-vale1os.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIVAAE1OS, bit [21] when FEAT_TLBIOS is implemented

Trap execution of [TLBI VAAE1OS](AArch64-tlbi-vaae1os.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VAAE1OSNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VAAE1OS](AArch64-tlbip-vaae1os.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VAAE1OSNXS.

| TLBIVAAE1OS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VAAE1OS](AArch64-tlbi-vaae1os.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VAAE1OS](AArch64-tlbi-vaae1os.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIASIDE1OS, bit [20] when FEAT_TLBIOS is implemented

Trap execution of [TLBI ASIDE1OS](AArch64-tlbi-aside1os.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI ASIDE1OSNXS.

| TLBIASIDE1OS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI ASIDE1OS](AArch64-tlbi-aside1os.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI ASIDE1OS](AArch64-tlbi-aside1os.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIVAE1OS, bit [19] when FEAT_TLBIOS is implemented

Trap execution of [TLBI VAE1OS](AArch64-tlbi-vae1os.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VAE1OSNXS.

If FEAT_D128 is implemented, then this field also traps execution of [TLBIP VAE1OS](AArch64-tlbip-vae1os.md).

If FEAT_XS and FEAT_D128 are implemented, then this field also traps execution of TLBIP VAE1OSNXS.

| TLBIVAE1OS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VAE1OS](AArch64-tlbi-vae1os.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VAE1OS](AArch64-tlbi-vae1os.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBIVMALLE1OS, bit [18] when FEAT_TLBIOS is implemented

Trap execution of [TLBI VMALLE1OS](AArch64-tlbi-vmalle1os.md) at EL1 using AArch64 to EL2.

If FEAT_XS is implemented and [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS == 0, this field also traps execution of TLBI VMALLE1OSNXS.

| TLBIVMALLE1OS | Meaning |
| --- | --- |
| 0b0 | Execution of [TLBI VMALLE1OS](AArch64-tlbi-vmalle1os.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [TLBI VMALLE1OS](AArch64-tlbi-vmalle1os.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ATS1E1WP, bit [17] when FEAT_PAN2 is implemented

Trap execution of [AT S1E1WP](AArch64-at-s1e1wp.md) at EL1 using AArch64 to EL2.

| ATS1E1WP | Meaning |
| --- | --- |
| 0b0 | Execution of [AT S1E1WP](AArch64-at-s1e1wp.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [AT S1E1WP](AArch64-at-s1e1wp.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ATS1E1RP, bit [16] when FEAT_PAN2 is implemented

Trap execution of [AT S1E1RP](AArch64-at-s1e1rp.md) at EL1 using AArch64 to EL2.

| ATS1E1RP | Meaning |
| --- | --- |
| 0b0 | Execution of [AT S1E1RP](AArch64-at-s1e1rp.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [AT S1E1RP](AArch64-at-s1e1rp.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ATS1E0W, bit [15]

Trap execution of [AT S1E0W](AArch64-at-s1e0w.md) at EL1 using AArch64 to EL2.

| ATS1E0W | Meaning |
| --- | --- |
| 0b0 | Execution of [AT S1E0W](AArch64-at-s1e0w.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [AT S1E0W](AArch64-at-s1e0w.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### ATS1E0R, bit [14]

Trap execution of [AT S1E0R](AArch64-at-s1e0r.md) at EL1 using AArch64 to EL2.

| ATS1E0R | Meaning |
| --- | --- |
| 0b0 | Execution of [AT S1E0R](AArch64-at-s1e0r.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [AT S1E0R](AArch64-at-s1e0r.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### ATS1E1W, bit [13]

Trap execution of [AT S1E1W](AArch64-at-s1e1w.md) at EL1 using AArch64 to EL2.

| ATS1E1W | Meaning |
| --- | --- |
| 0b0 | Execution of [AT S1E1W](AArch64-at-s1e1w.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [AT S1E1W](AArch64-at-s1e1w.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### ATS1E1R, bit [12]

Trap execution of [AT S1E1R](AArch64-at-s1e1r.md) at EL1 using AArch64 to EL2.

| ATS1E1R | Meaning |
| --- | --- |
| 0b0 | Execution of [AT S1E1R](AArch64-at-s1e1r.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution of [AT S1E1R](AArch64-at-s1e1r.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DCZVA, bit [11]

Trap execution of any of the following AArch64 instructions at EL1 and EL0 to EL2:

- [DC ZVA](AArch64-dc-zva.md).
- [DC GVA](AArch64-dc-gva.md), if FEAT_MTE is implemented.
- [DC GZVA](AArch64-dc-gzva.md), if FEAT_MTE is implemented.

> Unlike [HCR_EL2](AArch64-hcr_el2.md).TDZ, this field has no effect on [DCZID_EL0](AArch64-dczid_el0.md).DZP.

| DCZVA | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution at EL1 and EL0 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DCCIVAC, bit [10]

Trap execution of any of the following AArch64 instructions at EL1 and EL0 to EL2:

- [DC CIVAC](AArch64-dc-civac.md).
- [DC CIGVAC](AArch64-dc-cigvac.md), if FEAT_MTE is implemented.
- [DC CIGDVAC](AArch64-dc-cigdvac.md), if FEAT_MTE is implemented.
- [DC CIVAOC](AArch64-dc-civaoc.md), if FEAT_OCCMO is implemented.
- [DC CIGDVAOC](AArch64-dc-cigdvaoc.md), if FEAT_OCCMO is implemented.

| DCCIVAC | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then if the execution can be trapped, execution at EL1 and EL0 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DCCVADP, bit [9] when FEAT_DPB2 is implemented

Trap execution of any of the following AArch64 instructions at EL1 and EL0 to EL2:

- [DC CVADP](AArch64-dc-cvadp.md).
- [DC CGVADP](AArch64-dc-cgvadp.md), if FEAT_MTE is implemented.
- [DC CGDVADP](AArch64-dc-cgdvadp.md), if FEAT_MTE is implemented.

| DCCVADP | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then if the execution can be trapped, execution at EL1 and EL0 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DCCVAP, bit [8]

Trap execution of any of the following AArch64 instructions at EL1 and EL0 to EL2:

- [DC CVAP](AArch64-dc-cvap.md).
- [DC CGVAP](AArch64-dc-cgvap.md), if FEAT_MTE is implemented.
- [DC CGDVAP](AArch64-dc-cgdvap.md), if FEAT_MTE is implemented.

| DCCVAP | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then if the execution can be trapped, execution at EL1 and EL0 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DCCVAU, bit [7]

Trap execution of [DC CVAU](AArch64-dc-cvau.md) at EL1 and EL0 using AArch64 to EL2.

| DCCVAU | Meaning |
| --- | --- |
| 0b0 | Execution of [DC CVAU](AArch64-dc-cvau.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then if the execution can be trapped, execution of [DC CVAU](AArch64-dc-cvau.md) at EL1 and EL0 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DCCISW, bit [6]

Trap execution of any of the following AArch64 instructions at EL1 to EL2:

- [DC CISW](AArch64-dc-cisw.md).
- [DC CIGSW](AArch64-dc-cigsw.md), if FEAT_MTE2 is implemented.
- [DC CIGDSW](AArch64-dc-cigdsw.md), if FEAT_MTE2 is implemented.

| DCCISW | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution at EL1 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DCCSW, bit [5]

Trap execution of any of the following AArch64 instructions at EL1 to EL2:

- [DC CSW](AArch64-dc-csw.md).
- [DC CGSW](AArch64-dc-cgsw.md), if FEAT_MTE2 is implemented.
- [DC CGDSW](AArch64-dc-cgdsw.md), if FEAT_MTE2 is implemented.

| DCCSW | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution at EL1 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DCISW, bit [4]

Trap execution of any of the following AArch64 instructions at EL1 to EL2:

- [DC ISW](AArch64-dc-isw.md).
- [DC IGSW](AArch64-dc-igsw.md), if FEAT_MTE2 is implemented.
- [DC IGDSW](AArch64-dc-igdsw.md), if FEAT_MTE2 is implemented.

| DCISW | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then execution at EL1 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### DCIVAC, bit [3]

Trap execution of any of the following AArch64 instructions at EL1 to EL2:

- [DC IVAC](AArch64-dc-ivac.md).
- [DC IGVAC](AArch64-dc-igvac.md), if FEAT_MTE2 is implemented.
- [DC IGDVAC](AArch64-dc-igdvac.md), if FEAT_MTE2 is implemented.

| DCIVAC | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then if the execution can be trapped, execution at EL1 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### ICIVAU, bit [2]

Trap execution of [IC IVAU](AArch64-ic-ivau.md) at EL1 and EL0 using AArch64 to EL2.

| ICIVAU | Meaning |
| --- | --- |
| 0b0 | Execution of [IC IVAU](AArch64-ic-ivau.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then if the execution can be trapped, execution of [IC IVAU](AArch64-ic-ivau.md) at EL1 and EL0 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### ICIALLU, bit [1]

Trap execution of [IC IALLU](AArch64-ic-iallu.md) at EL1 using AArch64 to EL2.

| ICIALLU | Meaning |
| --- | --- |
| 0b0 | Execution of [IC IALLU](AArch64-ic-iallu.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then if the execution can be trapped, execution of [IC IALLU](AArch64-ic-iallu.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### ICIALLUIS, bit [0]

Trap execution of [IC IALLUIS](AArch64-ic-ialluis.md) at EL1 using AArch64 to EL2.

| ICIALLUIS | Meaning |
| --- | --- |
| 0b0 | Execution of [IC IALLUIS](AArch64-ic-ialluis.md) is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and either EL3 is not implemented or [SCR_EL3](AArch64-scr_el3.md).FGTEn == 1, then if the execution can be trapped, execution of [IC IALLUIS](AArch64-ic-ialluis.md) at EL1 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HFGITR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0001, op2 = 0b110)`

```asl
if !(IsFeatureImplemented(FEAT_FGT) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x1C8);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().FGTEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = HFGITR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HFGITR_EL2();
end;
```

```asm
MSR HFGITR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0001, op2 = 0b110)`

```asl
if !(IsFeatureImplemented(FEAT_FGT) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x1C8) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().FGTEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        HFGITR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HFGITR_EL2() = X{64}(t);
end;
```
