# HCR_EL2 — Hypervisor Configuration Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hcr_el2.html)

Provides configuration controls for virtualization, including defining whether various operations are trapped to EL2.

### Configuration

AArch64 System register HCR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [HCR[31:0]](AArch32-hcr.md).

AArch64 System register HCR_EL2 bits [63:32] are architecturally mapped to AArch32 System register [HCR2[31:0]](AArch32-hcr2.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to HCR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

Unless otherwise stated, the bits in this register behave as if they are 0 for all purposes other than direct reads of the register if EL2 is not enabled in the current Security state.

### Attributes

HCR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | TWEDEL |
| `[59]` | TWEDEn |
| `[58]` | TID5 |
| `[57]` | DCT |
| `[56]` | ATA |
| `[55]` | TTLBOS |
| `[54]` | TTLBIS |
| `[53]` | EnSCXT |
| `[52]` | TOCU |
| `[51]` | AMVOFFEN |
| `[50]` | TICAB |
| `[49]` | TID4 |
| `[48]` | GPF |
| `[47]` | FIEN |
| `[46]` | FWB |
| `[45]` | NV2 |
| `[44]` | AT |
| `[43]` | NV1 |
| `[42]` | NV |
| `[41]` | API |
| `[40]` | APK |
| `[39]` | RES0 |
| `[38]` | RES0 |
| `[37]` | TEA |
| `[36]` | TERR |
| `[35]` | TLOR |
| `[34]` | E2H |
| `[33]` | ID |
| `[32]` | CD |
| `[31]` | RW |
| `[30]` | TRVM |
| `[29]` | HCD |
| `[28]` | TDZ |
| `[27]` | TGE |
| `[26]` | TVM |
| `[25]` | TTLB |
| `[24]` | TPU |
| `[23]` | TPCP |
| `[22]` | TSW |
| `[21]` | TACR |
| `[20]` | TIDCP |
| `[19]` | TSC |
| `[18]` | TID3 |
| `[17]` | TID2 |
| `[16]` | TID1 |
| `[15]` | TID0 |
| `[14]` | TWE |
| `[13]` | TWI |
| `[12]` | DC |
| `[11:10]` | BSU |
| `[9]` | FB |
| `[8]` | VSE |
| `[7]` | VI |
| `[6]` | VF |
| `[5]` | AMO |
| `[4]` | IMO |
| `[3]` | FMO |
| `[2]` | PTW |
| `[1]` | SWIO |
| `[0]` | VM |

#### TWEDEL, bits [63:60] when FEAT_TWED is implemented

TWE Delay. A 4-bit unsigned number that, when HCR_EL2.TWEDEn is 1, encodes the minimum delay in taking a trap of WFE* caused by HCR_EL2.TWE as 2<sup>(TWEDEL + 8)</sup> cycles.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TWEDEL == '1'.

#### Otherwise

Reserved, **RES0**.

#### TWEDEn, bit [59] when FEAT_TWED is implemented

TWE Delay Enable. Enables a configurable delayed trap of the WFE* instruction caused by HCR_EL2.TWE.

| TWEDEn | Meaning |
| --- | --- |
| 0b0 | The delay for taking the trap is **IMPLEMENTATION DEFINED**. |
| 0b1 | The delay for taking the trap is at least the number of cycles defined in HCR_EL2.TWEDEL. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TWEDEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### TID5, bit [58] when FEAT_MTE2 is implemented

Trap ID group 5. Traps the following register accesses to EL2, when EL2 is enabled in the current Security state:

AArch64:

- [GMID_EL1](AArch64-gmid_el1.md).

| TID5 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | The specified EL1 accesses to ID group 5 registers are trapped to EL2. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TID5 == '1'.

#### Otherwise

Reserved, **RES0**.

#### DCT, bit [57] when FEAT_MTE2 is implemented and ID_AA64MMFR2_EL1.HCRMAC == '1111'

Default Cacheability Tagging. When HCR_EL2.DC is in effect, controls whether EL1&0 stage 1 translations have the Tagged attribute.

| DCT | Meaning |
| --- | --- |
| 0b0 | Stage 1 translations do not have the Tagged attribute. |

This field is **RES0**.

#### when FEAT_MTE2 is implemented

Default Cacheability Tagging. When HCR_EL2.DC is in effect, controls whether EL1&0 stage 1 translations have the Tagged attribute.

| DCT | Meaning |
| --- | --- |
| 0b0 | Stage 1 translations do not have the Tagged attribute. |
| 0b1 | Stage 1 translations have the Tagged attribute. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.DCT == '1'.

#### Otherwise

Reserved, **RES0**.

#### ATA, bit [56] when FEAT_MTE2 is implemented

Memory tagging enable override:

- Overrides enabling of Memory tagging at EL1 and EL0.
- If disabled by this control, accesses to the following registers at EL1 are trapped to EL2 and reported using EC syndrome value `0x18`:
  - [GCR_EL1](AArch64-gcr_el1.md).
  - [RGSR_EL1](AArch64-rgsr_el1.md).
  - [TFSRE0_EL1](AArch64-tfsre0_el1.md).
  - [TFSR_EL1](AArch64-tfsr_el1.md).
  - Accesses with the register name [TFSR_EL2](AArch64-tfsr_el2.md) that are not **UNDEFINED**.

| ATA | Meaning |
| --- | --- |
| 0b0 | Disables the use of Memory tagging at EL1 and EL0.<br>The specified registers are trapped to EL2. |
| 0b1 | This field has no effect on the use of Memory tagging at EL1 and EL0.<br>The field does not trap the specified registers to EL2. |

The Effective value of this field is 1 if any of the following are true:

- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.
- EL2 is not implemented or not enabled in the current Security state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.ATA == '1'.

#### Otherwise

Reserved, **RES0**.

#### TTLBOS, bit [55] when FEAT_EVT2 is implemented

Trap TLB maintenance instructions that operate on the Outer Shareable domain. Traps execution of those TLB maintenance instructions at EL1 using AArch64 to EL2, when EL2 is enabled in the current Security state. The following instructions are trapped and reported with EC syndrome value `0x18`:

- [TLBI VMALLE1OS](AArch64-tlbi-vmalle1os.md), [TLBI VAE1OS](AArch64-tlbi-vae1os.md), [TLBI ASIDE1OS](AArch64-tlbi-aside1os.md),[TLBI VAAE1OS](AArch64-tlbi-vaae1os.md), [TLBI VALE1OS](AArch64-tlbi-vale1os.md), and [TLBI VAALE1OS](AArch64-tlbi-vaale1os.md).
- If FEAT_TLBIRANGE is implemented, [TLBI RVAE1OS](AArch64-tlbi-rvae1os.md), [TLBI RVAAE1OS](AArch64-tlbi-rvaae1os.md), [TLBI RVALE1OS](AArch64-tlbi-rvale1os.md), and [TLBI RVAALE1OS](AArch64-tlbi-rvaale1os.md).
- If FEAT_XS is implemented, then the *OSNXS variants are also trapped.

| TTLBOS | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Execution of the specified instructions are trapped to EL2. |

If the Effective value of [NVHCR_EL2](AArch64-nvhcr_el2.md).TGE is 1 and the Effective value of [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLBOS is 1, `TLBI OS` instructions that apply to stage 1 of the EL1&0 translation regime have their architected effect instead of being trapped by HCR_EL2.TTLBOS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TTLBOS == '1'.

#### Otherwise

Reserved, **RES0**.

#### TTLBIS, bit [54] when FEAT_EVT2 is implemented

Trap TLB maintenance instructions that operate on the Inner Shareable domain. Traps execution of those TLB maintenance instructions at EL1 to EL2, when EL2 is enabled in the current Security state, as follows:

- If EL1 is using AArch64, then the following instructions are trapped to EL2 and reported with EC syndrome value `0x18`:
  - [TLBI VMALLE1IS](AArch64-tlbi-vmalle1is.md), [TLBI VAE1IS](AArch64-tlbi-vae1is.md), [TLBI ASIDE1IS](AArch64-tlbi-aside1is.md), [TLBI VAAE1IS](AArch64-tlbi-vaae1is.md), [TLBI VALE1IS](AArch64-tlbi-vale1is.md), [TLBI VAALE1IS](AArch64-tlbi-vaale1is.md), [TLBI RVAE1IS](AArch64-tlbi-rvae1is.md), [TLBI RVAAE1IS](AArch64-tlbi-rvaae1is.md), [TLBI RVALE1IS](AArch64-tlbi-rvale1is.md), and [TLBI RVAALE1IS](AArch64-tlbi-rvaale1is.md).
- If EL1 is using AArch32, then the following instructions are trapped to EL2 and reported with EC syndrome value `0x03`:
  - [TLBIALLIS](AArch32-tlbiallis.md), [TLBIMVAIS](AArch32-tlbimvais.md), [TLBIASIDIS](AArch32-tlbiasidis.md), [TLBIMVAAIS](AArch32-tlbimvaais.md), [TLBIMVALIS](AArch32-tlbimvalis.md), and [TLBIMVAALIS](AArch32-tlbimvaalis.md).
- If FEAT_XS is implemented, then the *ISNXS variants are also trapped.

| TTLBIS | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Execution of the specified instructions are trapped to EL2. |

If the Effective value of [NVHCR_EL2](AArch64-nvhcr_el2.md).TGE is 1 and the Effective value of [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLBIS is 1, `TLBI IS` instructions that apply to stage 1 of the EL1&0 translation regime have their architected effect instead of being trapped by HCR_EL2.TTLBIS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TTLBIS == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnSCXT, bit [53] when FEAT_CSV2_2 is implemented or FEAT_CSV2_1p2 is implemented

Enable Access to the [SCXTNUM_EL1](AArch64-scxtnum_el1.md) and [SCXTNUM_EL0](AArch64-scxtnum_el0.md) registers. The defined values are:

| EnSCXT | Meaning |
| --- | --- |
| 0b0 | When EL2 is enabled in the current Security state, EL1 accesses to [SCXTNUM_EL0](AArch64-scxtnum_el0.md) and [SCXTNUM_EL1](AArch64-scxtnum_el1.md) are disabled, causing an exception to EL2, and the value of the registers to be treated as 0.<br>When the Effective value of HCR_EL2.{E2H, TGE} is not {1, 1} and EL2 is enabled in the current Security state, EL0 access to [SCXTNUM_EL0](AArch64-scxtnum_el0.md) is disabled, causing an exception to EL2, and the value of the register to be treated as 0. |
| 0b1 | This control does not cause accesses to [SCXTNUM_EL0](AArch64-scxtnum_el0.md) or [SCXTNUM_EL1](AArch64-scxtnum_el1.md) to be trapped. |

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1} and the value of this field is 0, accesses at EL0 are not trapped by this control.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.EnSCXT == '1'.

#### Otherwise

Reserved, **RES0**.

#### TOCU, bit [52] when FEAT_EVT is implemented

Trap cache maintenance instructions that operate to the Point of Unification. Traps execution of those cache maintenance instructions at EL0 and EL1 to EL2, when EL2 is enabled in the current Security state, as follows:

- If EL0 is using AArch64, the value of [SCTLR_EL1](AArch64-sctlr_el1.md).UCI is 1, and the Effective value of HCR_EL2.{E2H, TGE} is not {1, 1}, then the following instructions at EL0 are trapped to EL2 and reported with EC syndrome value `0x18`:
  - [IC IVAU](AArch64-ic-ivau.md), and [DC CVAU](AArch64-dc-cvau.md).
- If EL1 is using AArch64, then the following instructions at EL1 are trapped to EL2 and reported with EC syndrome value `0x18`:
  - [IC IVAU](AArch64-ic-ivau.md), [IC IALLU](AArch64-ic-iallu.md), and [DC CVAU](AArch64-dc-cvau.md).
- If EL1 is using AArch32, then the following instructions are trapped at EL1 to EL2 and reported with EC syndrome value `0x03`:
  - [ICIMVAU](AArch32-icimvau.md), [ICIALLU](AArch32-iciallu.md), and [DCCMVAU](AArch32-dccmvau.md).

> When [SCTLR_EL1](AArch64-sctlr_el1.md).UCI is 0, the trap on execution of instructions at EL0 is higher priority than this control.
>
> An exception generated because an instruction is **UNDEFINED** at EL0 is higher priority than this trap to EL2. In addition:
>
> - [IC IALLUIS](AArch64-ic-ialluis.md) and [IC IALLU](AArch64-ic-iallu.md) are always **UNDEFINED** at EL0 using AArch64.
> - [ICIMVAU](AArch32-icimvau.md), [ICIALLU](AArch32-iciallu.md), [ICIALLUIS](AArch32-icialluis.md), and [DCCMVAU](AArch32-dccmvau.md) are always **UNDEFINED** at EL0 using AArch32.

| TOCU | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | For each of the specified instructions, if the execution of the instruction can be trapped, accesses are trapped to EL2. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TOCU == '1'.

#### Otherwise

Reserved, **RES0**.

#### AMVOFFEN, bit [51] when FEAT_AMUv1p1 is implemented

Activity Monitors Virtual Offsets Enable.

| AMVOFFEN | Meaning |
| --- | --- |
| 0b0 | Virtualization of the Activity Monitors is disabled. Indirect reads of the virtual offset registers are zero. |
| 0b1 | Virtualization of the Activity Monitors is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.AMVOFFEN == '1'.

#### Otherwise

Reserved, **RES0**.

#### TICAB, bit [50] when FEAT_EVT is implemented

Trap `ICIALLUIS` and `IC IALLUIS` cache maintenance instructions. Traps execution of those cache maintenance instructions at EL1 to EL2, when EL2 is enabled in the current Security state, as follows:

- If EL1 is using AArch64, then the following instruction is trapped to EL2 and reported with EC syndrome value `0x18`:
  - [IC IALLUIS](AArch64-ic-ialluis.md).
- If EL1 is using AArch32, then the following instruction is trapped to EL2 and reported with EC syndrome value `0x03`:
  - [ICIALLUIS](AArch32-icialluis.md).

| TICAB | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | For each of the specified instructions, if the execution of the instruction can be trapped, EL1 access is trapped to EL2. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TICAB == '1'.

#### Otherwise

Reserved, **RES0**.

#### TID4, bit [49] when FEAT_EVT is implemented

Trap ID group 4. Traps the following register accesses to EL2, when EL2 is enabled in the current Security state:

AArch64:

- EL1 reads of [CCSIDR_EL1](AArch64-ccsidr_el1.md), [CCSIDR2_EL1](AArch64-ccsidr2_el1.md), [CLIDR_EL1](AArch64-clidr_el1.md), and [CSSELR_EL1](AArch64-csselr_el1.md).
- EL1 writes to [CSSELR_EL1](AArch64-csselr_el1.md).

AArch32:

- EL1 reads of [CCSIDR](AArch32-ccsidr.md), [CCSIDR2](AArch32-ccsidr2.md), [CLIDR](AArch32-clidr.md), and [CSSELR](AArch32-csselr.md).
- EL1 writes to [CSSELR](AArch32-csselr.md).

| TID4 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | The specified EL1 accesses to ID group 4 registers are trapped to EL2. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TID4 == '1'.

#### Otherwise

Reserved, **RES0**.

#### GPF, bit [48] when FEAT_RME is implemented

Controls the reporting of Granule protection faults at EL0 and EL1.

| GPF | Meaning |
| --- | --- |
| 0b0 | This control does not cause exceptions to be routed from EL0 and EL1 to EL2. |
| 0b1 | Instruction Abort exceptions and Data Abort exceptions due to GPFs from EL0 and EL1 are routed to EL2. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.GPF == '1'.

#### Otherwise

Reserved, **RES0**.

#### FIEN, bit [47] when FEAT_RASv1p1 is implemented

Fault Injection Enable. Unless this bit is set to 1, accesses to the [ERXPFGCDN_EL1](AArch64-erxpfgcdn_el1.md), [ERXPFGCTL_EL1](AArch64-erxpfgctl_el1.md), and [ERXPFGF_EL1](AArch64-erxpfgf_el1.md) registers from EL1 generate a Trap exception to EL2, when EL2 is enabled in the current Security state, reported using EC syndrome value `0x18`.

| FIEN | Meaning |
| --- | --- |
| 0b0 | Accesses to the specified registers from EL1 are trapped to EL2, when EL2 is enabled in the current Security state. |
| 0b1 | This control does not cause any instructions to be trapped. |

If EL2 is disabled in the current Security state, the Effective value of HCR_EL2.FIEN is 1.

If [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is zero, meaning no error records are implemented, or no error record accessible using System registers is owned by a node that implements the RAS Common Fault Injection Model Extension, then this bit might be **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.FIEN == '1'.

#### Otherwise

Reserved, **RES0**.

#### FWB, bit [46] when FEAT_S2FWB is implemented and ID_AA64MMFR2_EL1.HCRMAC == '1111'

Forced Write-Back. Defines the combined cacheability attributes in a 2 stage translation regime.

| FWB | Meaning |
| --- | --- |
| 0b1 | When this bit is 1, then the encoding of the stage 2 memory type and cacheability attributes in bits[5:2] of the stage 2 Page or Block descriptors are as described in 'Stage 2 memory type and Cacheability attributes when FEAT_S2FWB is enabled'. |

In Secure state, this bit applies to both the Secure stage 2 translation and the Non-secure stage 2 translation.

This field is **RES1**.

#### when FEAT_S2FWB is implemented

Forced Write-Back. Defines the combined cacheability attributes in a 2 stage translation regime.

| FWB | Meaning |
| --- | --- |
| 0b0 | When this bit is 0, then the combination of stage 1 and stage 2 translations on memory type and cacheability attributes are as described in the Armv8.0 architecture. For more information, see 'Combining stage 1 and stage 2 memory type attributes'. |
| 0b1 | When this bit is 1, then the encoding of the stage 2 memory type and cacheability attributes in bits[5:2] of the stage 2 Page or Block descriptors are as described in 'Stage 2 memory type and Cacheability attributes when FEAT_S2FWB is enabled'. |

In Secure state, this bit applies to both the Secure stage 2 translation and the Non-secure stage 2 translation.

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.FWB == '1'.

#### Otherwise

Reserved, **RES0**.

#### NV2, bit [45] when FEAT_NV2 is implemented

Nested Virtualization. Changes the behaviors of HCR_EL2.{NV1, NV} to provide a mechanism for hardware to transform reads and writes from System registers into reads and writes from memory.

| NV2 | Meaning |
| --- | --- |
| 0b0 | This bit has no effect on the behavior of HCR_EL2.{NV1, NV}. The behavior of HCR_EL2.{NV1, NV} is as defined for FEAT_NV. |
| 0b1 | Redefines behavior of HCR_EL2{NV1, NV} to enable:<br>• Transformation of read/writes to registers into read/writes to memory.<br>• Redirection of EL2 registers to EL1 registers.<br>Any exception taken from EL1 and taken to EL1 causes [SPSR_EL1](AArch64-spsr_el1.md).M[3:2] to be set to `0b10` and not `0b01`. |

When the Effective value of HCR_EL2.NV is 0, the Effective value of this field is 0 and this field is treated as 0 for all purposes other than direct reads and writes of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.NV2 == '1'.

#### Otherwise

Reserved, **RES0**.

#### AT, bit [44] when FEAT_NV is implemented

Address Translation. EL1 execution of the following address translation instructions is trapped to EL2, when EL2 is enabled in the current Security state, reported using EC syndrome value `0x18`:

- [AT S1E0R](AArch64-at-s1e0r.md), [AT S1E0W](AArch64-at-s1e0w.md), [AT S1E1R](AArch64-at-s1e1r.md), [AT S1E1W](AArch64-at-s1e1w.md), [AT S1E1RP](AArch64-at-s1e1rp.md), and [AT S1E1WP](AArch64-at-s1e1wp.md).
- If FEAT_ATS1A is implemented, [AT S1E1A](AArch64-at-s1e1a.md).

| AT | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 execution of the specified instructions is trapped to EL2. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.AT == '1'.

#### Otherwise

Reserved, **RES0**.

#### NV1, bit [43] when FEAT_NV2 is implemented

Nested Virtualization.

| NV1 | Meaning |
| --- | --- |
| 0b0 | If the Effective value of HCR_EL2.{NV2, NV} is {1, 1}, accesses executed from EL1 to implemented EL12, EL02, or EL2 registers are transformed to loads and stores.<br>If the Effective value of HCR_EL2.{NV2, NV} is not {1, 1}, this control does not cause any instructions to be trapped. |
| 0b1 | If the Effective value of HCR_EL2.NV2 is 1, accesses executed from EL1 to implemented EL2 registers are transformed to loads and stores.<br>If the Effective value of HCR_EL2.NV2 is 0, EL1 accesses to [VBAR_EL1](AArch64-vbar_el1.md), [ELR_EL1](AArch64-elr_el1.md), [SPSR_EL1](AArch64-spsr_el1.md), and, when FEAT_CSV2_2 or FEAT_CSV2_1p2 is implemented, [SCXTNUM_EL1](AArch64-scxtnum_el1.md), are trapped to EL2, when EL2 is enabled in the current Security state, and are reported using EC syndrome value `0x18`. |

If the Effective value of HCR_EL2.NV2 is 1, the Effective value of HCR_EL2.NV1 defines which EL1 register accesses are transformed to loads and stores.

The trapping of EL1 registers caused by other control bits has priority over the transformation of these accesses.

If a register is specified that is not implemented by an implementation, then access to that register are **UNDEFINED**.

For the list of registers affected, see 'Enhanced support for nested virtualization'.

If the Effective value of HCR_EL2.{NV1, NV} is {0, 1}, any exception taken from EL1, and taken to EL1, causes the [SPSR_EL1](AArch64-spsr_el1.md).M[3:2] to be set to `0b10`, and not `0b01`.

If the Effective value of HCR_EL2.{NV1, NV} is {1, 1}, then:

- The EL1 translation table Block and Page descriptors:
  - Bit[54] holds the PXN instead of the UXN.
  - The Effective value of UXN is 0.
  - Bit[53] is **RES0**.
  - Bit[6] is treated as 0 regardless of the actual value.
- If Hierarchical Permissions are enabled, the EL1 translation table Table descriptors are as follows:
  - Bit[61] is treated as 0 regardless of the actual value.
  - Bit[60] holds the PXNTable instead of the UXNTable.
  - Bit[59] is **RES0**.
- When executing at EL1, the Effective value of PSTATE.PAN is 0 for all purposes except reading the value of the bit.
- When executing at EL1, the Effective value of PSTATE.UAO is 1 for all purposes except reading the value of the bit.

If the Effective value of HCR_EL2.{NV1, NV} are {1, 0}, then the behavior is a **CONSTRAINED UNPREDICTABLE** choice of:

- Behaving as if the Effective value of HCR_EL2.{NV1, NV} is {1, 1} for all purposes other than reading back the value of the HCR_EL2.NV bit.
- Behaving as if the Effective value of HCR_EL2.{NV1, NV} is {0, 0} for all purposes other than reading back the value of the HCR_EL2.NV1 bit.
- Behaving with regard to the Effective value of HCR_EL2.{NV1, NV} behavior as defined in the rest of this description.

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.NV1 == '1'.

#### when FEAT_NV is implemented

Nested Virtualization. EL1 accesses to certain registers are trapped to EL2, when EL2 is enabled in the current Security state.

| NV1 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 accesses to [VBAR_EL1](AArch64-vbar_el1.md), [ELR_EL1](AArch64-elr_el1.md), [SPSR_EL1](AArch64-spsr_el1.md), and, when FEAT_CSV2_2 or FEAT_CSV2_1p2 is implemented, [SCXTNUM_EL1](AArch64-scxtnum_el1.md), are trapped to EL2, when EL2 is enabled in the current Security state, and are reported using EC syndrome value `0x18`. |

If the Effective value of HCR_EL2.{NV1, NV} is {0, 1}, then the following effects also apply:

- Any exception taken from EL1, and taken to EL1, causes the [SPSR_EL1](AArch64-spsr_el1.md).M[3:2] to be set to `0b10`, and not `0b01`.

If the Effective value of HCR_EL2.{NV1, NV} is {1, 1}, then the following effects also apply:

- The EL1 translation table Block and Page descriptors:
  - Bit[54] holds the PXN instead of the UXN.
  - The Effective value of UXN is 0.
  - Bit[53] is **RES0**.
  - Bit[6] is treated as 0 regardless of the actual value.
- If Hierarchical Permissions are enabled, the EL1 translation table Table descriptors are as follows:
  - Bit[61] is treated as 0 regardless of the actual value.
  - Bit[60] holds the PXNTable instead of the UXNTable.
  - Bit[59] is **RES0**.
- When executing at EL1, the Effective value of PSTATE.PAN is 0 for all purposes except reading the value of the bit.
- When executing at EL1, the Effective value of PSTATE.UAO is 1 for all purposes except reading the value of the bit.

If the Effective value of HCR_EL2.{NV1, NV} is {1, 0}, then the behavior is a **CONSTRAINED UNPREDICTABLE** choice of:

- Behaving as if the Effective value of HCR_EL2.{NV1, NV} is {1, 1} for all purposes other than reading back the value of the HCR_EL2.NV bit.
- Behaving as if the Effective value of HCR_EL2.{NV1, NV} is {0, 0} for all purposes other than reading back the value of the HCR_EL2.NV1 bit.
- Behaving with regard to the Effective value of HCR_EL2.{NV1, NV} behavior as defined in the rest of this description.

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.NV1 == '1'.

#### Otherwise

Reserved, **RES0**.

#### NV, bit [42] when FEAT_NV2 is implemented

Nested Virtualization.

When the Effective value of HCR_EL2.NV2 is 1, redefines register accesses so that:

- Instructions accessing the Special purpose registers [SPSR_EL2](AArch64-spsr_el2.md) and [ELR_EL2](AArch64-elr_el2.md) instead access [SPSR_EL1](AArch64-spsr_el1.md) and [ELR_EL1](AArch64-elr_el1.md) respectively.
- Instructions accessing the System registers [ESR_EL2](AArch64-esr_el2.md) and [FAR_EL2](AArch64-far_el2.md) instead access [ESR_EL1](AArch64-esr_el1.md) and [FAR_EL1](AArch64-far_el1.md).

When the Effective value of HCR_EL2.NV2 is 0, traps functionality that is permitted at EL2 and would be **UNDEFINED** at EL1 if this field was 0, when EL2 is enabled in the current Security state. This applies to the following operations:

- EL1 accesses to Special-purpose registers that are not **UNDEFINED** at EL2.
- EL1 accesses to System registers that are not **UNDEFINED** at EL2.
- Execution of EL2 or EL1 translation regime address translation and TLB maintenance instructions for EL2 and above.

| NV | Meaning |
| --- | --- |
| 0b0 | When this bit is set to 0, then the PE behaves as if the Effective value of HCR_EL2.NV2 is 0 for all purposes other than reading this register. This control does not cause any instructions to be trapped. |
| 0b1 | When the Effective value of HCR_EL2.NV2 is 0, EL1 accesses to the specified registers or the execution of the specified instructions are trapped to EL2, when EL2 is enabled in the current Security state. EL1 read accesses to the [CurrentEL](AArch64-currentel.md) register return a value of `0x2`.<br>When the Effective value of HCR_EL2.NV2 is 1, this control redefines EL1 register accesses so that instructions accessing [SPSR_EL2](AArch64-spsr_el2.md), [ELR_EL2](AArch64-elr_el2.md), [ESR_EL2](AArch64-esr_el2.md), and [FAR_EL2](AArch64-far_el2.md) instead access [SPSR_EL1](AArch64-spsr_el1.md), [ELR_EL1](AArch64-elr_el1.md), [ESR_EL1](AArch64-esr_el1.md), and [FAR_EL1](AArch64-far_el1.md) respectively. |

When the Effective value of HCR_EL2.NV2 is 0, then:

- The System or Special-purpose registers for which accesses are trapped and reported using EC syndrome value `0x18` are as follows:
  - Registers accessed using MRS or MSR with a name ending in _EL2, except the following:
    - [SP_EL2](AArch64-sp_el2.md).
    - If FEAT_MEC is implemented, [MECID_A0_EL2](AArch64-mecid_a0_el2.md), [MECID_A1_EL2](AArch64-mecid_a1_el2.md), [MECID_P0_EL2](AArch64-mecid_p0_el2.md), [MECID_P1_EL2](AArch64-mecid_p1_el2.md), [MECIDR_EL2](AArch64-mecidr_el2.md), [VMECID_A_EL2](AArch64-vmecid_a_el2.md), and [VMECID_P_EL2](AArch64-vmecid_p_el2.md).
  - Registers accessed using MRS or MSR with a name ending in _EL12.
  - Registers accessed using MRS or MSR with a name ending in _EL02.
  - Special-purpose registers [SPSR_irq](AArch32-spsr_irq.md), [SPSR_abt](AArch32-spsr_abt.md), [SPSR_und](AArch32-spsr_und.md), and [SPSR_fiq](AArch32-spsr_fiq.md), accessed using MRS or MSR.
  - Special-purpose register [SP_EL1](AArch64-sp_el1.md) accessed using the dedicated MRS or MSR instruction.
- The instructions for which the execution is trapped and reported using EC syndrome value `0x18` are as follows:
  - EL2 translation regime Address Translation instructions and TLB maintenance instructions.
  - EL1 translation regime Address Translation instructions and TLB maintenance instructions that are accessible only from EL2 and EL3.
- The instructions for which the execution is trapped as follows:
  - SMC in an implementation that does not include EL3 and when HCR_EL2.TSC is 1. HCR_EL2.TSC bit is not **RES0** in this case. This is reported using EC syndrome value `0x17`.
  - The ERET, ERETAA, and ERETAB instructions, reported using EC syndrome value `0x1A`.

> The priority of this trap is higher than the priority of the HCR_EL2.API trap. If both of these bits are set so that EL1 execution of an ERETAA or ERETAB instruction is trapped to EL2, then the syndrome reported is `0x1A`.
>
> The value of HCR_EL2.NV has no effect on execution in AArch32 state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.NV == '1'.

#### when FEAT_NV is implemented

Nested Virtualization. Traps functionality that is permitted at EL2 and would be **UNDEFINED** at EL1 if this field was 0, when EL2 is enabled in the current Security state. This applies to the following operations:

- EL1 accesses to Special-purpose registers that are not **UNDEFINED** at EL2.
- EL1 accesses to System registers that are not **UNDEFINED** at EL2.
- Execution of EL2 or EL1 translation regime address translation and TLB maintenance instructions for EL2 and above.

| NV | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 accesses to the specified registers or the execution of the specified instructions are trapped to EL2, when EL2 is enabled in the current Security state. EL1 read accesses to the [CurrentEL](AArch64-currentel.md) register return a value of `0x2`. |

The System or Special-purpose registers for which accesses are trapped and reported using EC syndrome value `0x18` are as follows:

- Registers accessed using MRS or MSR with a name ending in _EL2, except the following:
  - [SP_EL2](AArch64-sp_el2.md).
  - If FEAT_MEC is implemented, [MECID_A0_EL2](AArch64-mecid_a0_el2.md), [MECID_A1_EL2](AArch64-mecid_a1_el2.md), [MECID_P0_EL2](AArch64-mecid_p0_el2.md), [MECID_P1_EL2](AArch64-mecid_p1_el2.md), [MECIDR_EL2](AArch64-mecidr_el2.md), [VMECID_A_EL2](AArch64-vmecid_a_el2.md), and [VMECID_P_EL2](AArch64-vmecid_p_el2.md).
- Registers accessed using MRS or MSR with a name ending in _EL12.
- Registers accessed using MRS or MSR with a name ending in _EL02.
- Special-purpose registers [SPSR_irq](AArch32-spsr_irq.md), [SPSR_abt](AArch32-spsr_abt.md), [SPSR_und](AArch32-spsr_und.md), and [SPSR_fiq](AArch32-spsr_fiq.md), accessed using MRS or MSR.
- Special-purpose register [SP_EL1](AArch64-sp_el1.md) accessed using the dedicated MRS or MSR instruction.

The instructions for which the execution is trapped and reported using EC syndrome value `0x18` are as follows:

- EL2 translation regime Address Translation instructions and TLB maintenance instructions.
- EL1 translation regime Address Translation instructions and TLB maintenance instructions that are accessible only from EL2 and EL3.

The execution of the ERET, ERETAA, and ERETAB instructions are trapped and reported using EC syndrome value `0x1A`.

> The priority of this trap is higher than the priority of the HCR_EL2.API trap. If both of these bits are set so that EL1 execution of an ERETAA or ERETAB instruction is trapped to EL2, then the syndrome reported is `0x1A`.
>
> The value of HCR_EL2.NV has no effect on execution in AArch32 state.

The execution of the SMC instructions in an implementation that does not include EL3 and when HCR_EL2.TSC is 1 are trapped and reported using EC syndrome value `0x17`. HCR_EL2.TSC bit is not **RES0** in this case.

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.NV == '1'.

#### Otherwise

Reserved, **RES0**.

#### API, bit [41] when FEAT_PAuth is implemented

Controls the use of instructions related to Pointer Authentication:

- PACGA.
- AUTDA, AUTDB, AUTDZA, AUTDZB, AUTIA, AUTIA1716, AUTIASP, AUTIAZ, AUTIB, AUTIB1716, AUTIBSP, AUTIBZ, AUTIZA, AUTIZB.
- PACDA, PACDB, PACDZA, PACDZB, PACIA, PACIA1716, PACIASP, PACIAZ, PACIB, PACIB1716, PACIBSP, PACIBZ, PACIZA, PACIZB.
- RETAA, RETAB, BRAA, BRAB, BLRAA, BLRAB, BRAAZ, BRABZ, BLRAAZ, BLRABZ.
- ERETAA, ERETAB, LDRAA, and LDRAB.
- When FEAT_PAuth_LR is implemented, AUTIASPPC, AUTIASPPCR, AUTIA171615, AUTIBSPPC, AUTIBSPPCR, AUTIB171615, PACIASPPC, PACNBIASPPC, PACIA171615, PACIBSPPC, PACNBIBSPPC, PACIB171615, RETAASPPC, RETAASPPCR, RETABSPPC, RETABSPPCR.

This field is ignored if the instruction is disabled as a result of the SCTLR_ELx.{EnIB, EnIA, EnDA, EnDB} fields.

| API | Meaning |
| --- | --- |
| 0b0 | The instructions related to Pointer Authentication are trapped to EL2 and reported using EC syndrome value `0x09`, when EL2 is enabled in the current Security state and the instructions are enabled for the EL1&0 translation regime, from:<br>• When the Effective value of HCR_EL2.{E2H, TGE} is not {1, 1}, EL0.<br>• EL1.<br>If the Effective value of HCR_EL2.NV is 1, the HCR_EL2.NV trap takes precedence over the HCR_EL2.API trap for the `ERETAA` and `ERETAB` instructions.<br>If EL2 is implemented and enabled in the current Security state and the Effective value of [HFGITR_EL2](AArch64-hfgitr_el2.md).ERET is 1, execution at EL1 using AArch64 of `ERETAA` or `ERETAB` instructions is reported with EC syndrome value `0x1A` with its associated ISS field, as the fine-grained trap has higher priority than the trap enabled by HCR_EL2.API == 0. |
| 0b1 | This control does not cause any instructions to be trapped. |

If FEAT_PAuth is implemented but EL2 is not implemented or is disabled in the current Security state, the system behaves as if this bit is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.API == '1'.

#### Otherwise

Reserved, **RES0**.

#### APK, bit [40] when FEAT_PAuth is implemented

Trap registers holding "key" values for Pointer Authentication. Traps accesses to the following registers from EL1 to EL2, when EL2 is enabled in the current Security state, reported using EC syndrome value `0x18`:

- [APIAKeyLo_EL1](AArch64-apiakeylo_el1.md), [APIAKeyHi_EL1](AArch64-apiakeyhi_el1.md), [APIBKeyLo_EL1](AArch64-apibkeylo_el1.md), [APIBKeyHi_EL1](AArch64-apibkeyhi_el1.md), [APDAKeyLo_EL1](AArch64-apdakeylo_el1.md), [APDAKeyHi_EL1](AArch64-apdakeyhi_el1.md), [APDBKeyLo_EL1](AArch64-apdbkeylo_el1.md), [APDBKeyHi_EL1](AArch64-apdbkeyhi_el1.md), [APGAKeyLo_EL1](AArch64-apgakeylo_el1.md), and [APGAKeyHi_EL1](AArch64-apgakeyhi_el1.md).

| APK | Meaning |
| --- | --- |
| 0b0 | Access to the registers holding "key" values for pointer authentication from EL1 are trapped to EL2, when EL2 is enabled in the current Security state. |
| 0b1 | This control does not cause any instructions to be trapped. |

> If FEAT_PAuth is implemented but EL2 is not implemented or is disabled in the current Security state, the system behaves as if this bit is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.APK == '1'.

#### Otherwise

Reserved, **RES0**.

#### Bit [39]

Reserved, **RES0**.

#### Bit [38]

> This bit was previously the MIOCNCE control.

Reserved, **RES0**.

#### TEA, bit [37] when FEAT_RAS is implemented

Route synchronous External abort exceptions to EL2.

| TEA | Meaning |
| --- | --- |
| 0b0 | Synchronous External abort exceptions are unaffected by this mechanism. That is, synchronous External abort exceptions are not taken to EL2 unless routed to EL2 by another control. |
| 0b1 | When executing at Exception levels below EL2, and EL2 is enabled in the current Security state, synchronous External abort exceptions are taken to EL2, unless they are routed to EL3. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TEA == '1'.

#### Otherwise

Reserved, **RES0**.

#### TERR, bit [36] when FEAT_RAS is implemented

Trap accesses of Error Record registers. Enables a trap to EL2 on accesses of Error Record registers.

| TERR | Meaning |
| --- | --- |
| 0b0 | Accesses of the specified Error Record registers are not trapped by this mechanism. |
| 0b1 | Accesses of the specified Error Record registers at EL1 are trapped to EL2, unless the instruction generates a higher priority exception. |

In AArch64 state, the instructions affected by this control are:

- `MRS` and `MSR` accesses to [ERRSELR_EL1](AArch64-errselr_el1.md), [ERXADDR_EL1](AArch64-erxaddr_el1.md), [ERXCTLR_EL1](AArch64-erxctlr_el1.md), [ERXMISC0_EL1](AArch64-erxmisc0_el1.md), [ERXMISC1_EL1](AArch64-erxmisc1_el1.md), and [ERXSTATUS_EL1](AArch64-erxstatus_el1.md).
- `MRS` accesses to [ERRIDR_EL1](AArch64-erridr_el1.md) and [ERXFR_EL1](AArch64-erxfr_el1.md).
- If FEAT_RASv1p1 is implemented, `MRS` and `MSR` accesses to [ERXMISC2_EL1](AArch64-erxmisc2_el1.md) and [ERXMISC3_EL1](AArch64-erxmisc3_el1.md).
- If FEAT_RASv2 is implemented, `MRS` accesses to [ERXGSR_EL1](AArch64-erxgsr_el1.md).

In AArch32 state, the instructions affected by this control are:

- `MRC` and `MCR` accesses to [ERRSELR](AArch32-errselr.md), [ERXADDR](AArch32-erxaddr.md), [ERXADDR2](AArch32-erxaddr2.md), [ERXCTLR](AArch32-erxctlr.md), [ERXCTLR2](AArch32-erxctlr2.md), [ERXMISC0](AArch32-erxmisc0.md), [ERXMISC1](AArch32-erxmisc1.md), [ERXMISC2](AArch32-erxmisc2.md), [ERXMISC3](AArch32-erxmisc3.md), and [ERXSTATUS](AArch32-erxstatus.md).
- `MRC` accesses to [ERRIDR](AArch32-erridr.md), [ERXFR](AArch32-erxfr.md), and [ERXFR2](AArch32-erxfr2.md).
- If FEAT_RASv1p1 is implemented, `MRC` and `MCR` accesses to [ERXMISC4](AArch32-erxmisc4.md), [ERXMISC5](AArch32-erxmisc5.md), [ERXMISC6](AArch32-erxmisc6.md), and [ERXMISC7](AArch32-erxmisc7.md).

Unless the instruction generates a higher priority exception, trapped instructions generate an exception to EL2.

Trapped AArch64 instructions are reported using EC syndrome value `0x18`.

Trapped AArch32 instructions are reported using EC syndrome value `0x03`.

Accessing this field has the following behavior:

- This field is permitted to be **RES0** if all of the following are true:
  - [ERRSELR_EL1](AArch64-errselr_el1.md) and all ERX* registers are implemented as **UNDEFINED** or RAZ/WI.
  - [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is zero.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TERR == '1'.

#### Otherwise

Reserved, **RES0**.

#### TLOR, bit [35] when FEAT_LOR is implemented

Trap LOR registers. Traps Non-secure and Realm EL1 accesses to [LORSA_EL1](AArch64-lorsa_el1.md), [LOREA_EL1](AArch64-lorea_el1.md), [LORN_EL1](AArch64-lorn_el1.md), [LORC_EL1](AArch64-lorc_el1.md), and [LORID_EL1](AArch64-lorid_el1.md) registers to EL2.

| TLOR | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Non-secure and Realm EL1 accesses to the LOR registers are trapped to EL2. |

When HCR_EL2.TGE is 1, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TLOR == '1'.

#### Otherwise

Reserved, **RES0**.

#### E2H, bit [34] when FEAT_VHE is implemented and FEAT_E2H0 is implemented

EL2 Host. Enables a configuration where a Host Operating System is running at EL2, and the Host Operating System's applications are running at EL0.

| E2H | Meaning |
| --- | --- |
| 0b0 | The facilities to support a Host Operating System at EL2 are disabled. |
| 0b1 | The facilities to support a Host Operating System at EL2 are enabled. |

For information on the behavior of this bit see 'Behavior of HCR_EL2.E2H'.

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.E2H == '1'.

#### when FEAT_VHE is implemented

EL2 Host. Enables a configuration where a Host Operating System is running at EL2, and the Host Operating System's applications are running at EL0.

| E2H | Meaning |
| --- | --- |
| 0b1 | The facilities to support a Host Operating System at EL2 are enabled. |

This field is **RES1**, regardless of whether EL2 is enabled in the current Security state.

#### Otherwise

Reserved, **RES0**.

#### ID, bit [33] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Stage 2 Instruction access cacheability disable. For the EL1&0 translation regime, when EL2 is enabled in the current Security state and HCR_EL2.VM==1, this control forces all stage 2 translations for instruction accesses to Normal memory to be Non-cacheable.

| ID | Meaning |
| --- | --- |
| 0b0 | This control has no effect on stage 2 of the EL1&0 translation regime. |

This field is **RES0**.

#### Otherwise

Stage 2 Instruction access cacheability disable. For the EL1&0 translation regime, when EL2 is enabled in the current Security state and HCR_EL2.VM==1, this control forces all stage 2 translations for instruction accesses to Normal memory to be Non-cacheable.

| ID | Meaning |
| --- | --- |
| 0b0 | This control has no effect on stage 2 of the EL1&0 translation regime. |
| 0b1 | Forces all stage 2 translations for instruction accesses to Normal memory to be Non-cacheable.<br>This applies regardless of the value of HCR_EL2.FWB. |

This bit has no effect on the EL2, EL2&0, or EL3 translation regimes.

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.ID == '1'.

#### CD, bit [32] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Stage 2 Data access cacheability disable. For the EL1&0 translation regime, when EL2 is enabled in the current Security state and HCR_EL2.VM==1, this control forces all stage 2 translations for data accesses and translation table walks to Normal memory to be Non-cacheable.

| CD | Meaning |
| --- | --- |
| 0b0 | This control has no effect on stage 2 of the EL1&0 translation regime for data accesses and translation table walks. |

This field is **RES0**.

#### Otherwise

Stage 2 Data access cacheability disable. For the EL1&0 translation regime, when EL2 is enabled in the current Security state and HCR_EL2.VM==1, this control forces all stage 2 translations for data accesses and translation table walks to Normal memory to be Non-cacheable.

| CD | Meaning |
| --- | --- |
| 0b0 | This control has no effect on stage 2 of the EL1&0 translation regime for data accesses and translation table walks. |
| 0b1 | Forces all stage 2 translations for data accesses and translation table walks to Normal memory to be Non-cacheable.<br>This applies regardless of the value of HCR_EL2.FWB. |

This bit has no effect on the EL2, EL2&0, or EL3 translation regimes.

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.CD == '1'.

#### RW, bit [31] when FEAT_AA32EL1 is implemented

Execution state control for Exception levels lower than EL2:

| RW | Meaning |
| --- | --- |
| 0b0 | Exception levels lower than EL2 are all AArch32. |
| 0b1 | The Execution state for EL1 is AArch64. The Execution state for EL0 is determined by the current value of PSTATE.nRW when executing at EL0. |

In an implementation that includes EL3, when EL2 is not enabled in Secure state, the PE behaves as if this bit has the same value as the [SCR_EL3](AArch64-scr_el3.md).RW bit for all purposes other than a direct read or write access of HCR_EL2.

The RW bit is permitted to be cached in a TLB.

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAO/WI.

#### TRVM, bit [30]

Trap Reads of Virtual Memory controls. Traps reads of the virtual memory control registers to EL2, when EL2 is enabled in the current Security state, as follows:

- If EL1 is using AArch64, EL1 accesses to the following registers are trapped to EL2 and reported using EC syndrome value `0x18` for `MRS` and `0x14` for `MRRS`:
  - [SCTLR_EL1](AArch64-sctlr_el1.md), [TTBR0_EL1](AArch64-ttbr0_el1.md), [TTBR1_EL1](AArch64-ttbr1_el1.md), [TCR_EL1](AArch64-tcr_el1.md), [ESR_EL1](AArch64-esr_el1.md), [FAR_EL1](AArch64-far_el1.md), [AFSR0_EL1](AArch64-afsr0_el1.md), [AFSR1_EL1](AArch64-afsr1_el1.md), [MAIR_EL1](AArch64-mair_el1.md), [AMAIR_EL1](AArch64-amair_el1.md), and [CONTEXTIDR_EL1](AArch64-contextidr_el1.md).
  - If FEAT_AIE is implemented, [MAIR2_EL1](AArch64-mair2_el1.md) and [AMAIR2_EL1](AArch64-amair2_el1.md).
  - If FEAT_S1PIE is implemented, [PIRE0_EL1](AArch64-pire0_el1.md) and [PIR_EL1](AArch64-pir_el1.md).
  - If FEAT_S1POE is implemented, [POR_EL0](AArch64-por_el0.md) and [POR_EL1](AArch64-por_el1.md).
  - If FEAT_S2POE is implemented, [S2POR_EL1](AArch64-s2por_el1.md).
  - If FEAT_TCR2 is implemented, [TCR2_EL1](AArch64-tcr2_el1.md).
  - If FEAT_SCTLR2 is implemented, [SCTLR2_EL1](AArch64-sctlr2_el1.md).
- If the Effective value of HCR_EL2.{E2H, TGE} is not {1, 1}, and EL0 is using AArch64, EL0 accesses to the following registers are trapped to EL2 and reported using EC syndrome value `0x18` for `MRS`:
  - If FEAT_S1POE is implemented, [POR_EL0](AArch64-por_el0.md).
- If EL1 is using AArch32, EL1 accesses using MRC to the following registers are trapped to EL2 and reported using EC syndrome value `0x03`, accesses using MRRC are trapped to EL2 and reported using EC syndrome value `0x04`:
  - [SCTLR](AArch32-sctlr.md), [TTBR0](AArch32-ttbr0.md), [TTBR1](AArch32-ttbr1.md), [TTBCR](AArch32-ttbcr.md), [TTBCR2](AArch32-ttbcr2.md), [DACR](AArch32-dacr.md), [DFSR](AArch32-dfsr.md), [IFSR](AArch32-ifsr.md), [DFAR](AArch32-dfar.md), [IFAR](AArch32-ifar.md), [ADFSR](AArch32-adfsr.md), [AIFSR](AArch32-aifsr.md), [PRRR](AArch32-prrr.md), [NMRR](AArch32-nmrr.md), [MAIR0](AArch32-mair0.md), [MAIR1](AArch32-mair1.md), [AMAIR0](AArch32-amair0.md), [AMAIR1](AArch32-amair1.md), and [CONTEXTIDR](AArch32-contextidr.md).

| TRVM | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Read accesses to the specified Virtual Memory control registers are trapped to EL2, when EL2 is enabled in the current Security state. |

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the PE ignores the value of this field for all purposes other than a direct read of this field.

> EL2 provides a second stage of address translation, that a hypervisor can use to remap the address map defined by a Guest OS. In addition, a hypervisor can trap attempts by a Guest OS to write to the registers that control the memory system. A hypervisor might use this trap as part of its virtualization of memory management.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TRVM == '1'.

#### HCD, bit [29] when EL3 is not implemented

HVC instruction disable. Disables EL1 and EL2 execution of HVC instructions, from both Execution states, when EL2 is enabled in the current Security state, reported using EC syndrome value `0x00`.

| HCD | Meaning |
| --- | --- |
| 0b0 | HVC instruction execution is enabled at EL2 and EL1. |
| 0b1 | HVC instructions are **UNDEFINED** at EL2 and EL1. Any resulting exception is taken to the Exception level at which the HVC instruction is executed. |

> HVC instructions are always **UNDEFINED** at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - HCRMASK_EL2.HCD == '1'.

#### Otherwise

Reserved, **RES0**.

#### TDZ, bit [28]

Traps EL0 and EL1 execution of the following instructions to EL2, when EL2 is enabled in the current Security state, from AArch64 state only, reported using EC syndrome value `0x18`:

- [DC ZVA](AArch64-dc-zva.md).
- If FEAT_MTE is implemented, [DC GVA](AArch64-dc-gva.md) and [DC GZVA](AArch64-dc-gzva.md).
- If FEAT_MTETC is implemented, [DC GBVA](AArch64-dc-gbva.md) and [DC ZGBVA](AArch64-dc-zgbva.md).

| TDZ | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | In AArch64 state, any attempt to execute an instruction this trap applies to at EL1, or at EL0 when the instruction is not **UNDEFINED** at EL0, is trapped to EL2 when EL2 is enabled in the current Security state.<br>Reading the [DCZID_EL0](AArch64-dczid_el0.md) returns a value that indicates that the instructions this trap applies to are not supported. |

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TDZ == '1'.

#### TGE, bit [27]

Trap General Exceptions, from EL0.

| TGE | Meaning |
| --- | --- |
| 0b0 | This control has no effect on execution at EL0. |
| 0b1 | When EL2 is not enabled in the current Security state, the Effective value of this field is 0 and this field have no effect on execution at EL0.<br>When EL2 is enabled in the current Security state, in all cases:<br>• All exceptions that would be routed to EL1 are routed to EL2.<br>• If EL1 is using AArch64, the [SCTLR_EL1](AArch64-sctlr_el1.md).M field is treated as being 0 for all purposes other than returning the result of a direct read of [SCTLR_EL1](AArch64-sctlr_el1.md).<br>• If EL1 is using AArch32, the [SCTLR](AArch32-sctlr.md).M field is treated as being 0 for all purposes other than returning the result of a direct read of [SCTLR](AArch32-sctlr.md).<br>• All virtual interrupts and virtual exceptions are disabled.<br>• Any **IMPLEMENTATION DEFINED** mechanisms for signaling virtual interrupts are disabled.<br>• An exception return to EL1 is treated as an illegal exception return.<br>• The [MDCR_EL2](AArch64-mdcr_el2.md).{TDRA, TDOSA, TDA, TDE} fields are treated as being 1 for all purposes other than returning the result of a direct read of [MDCR_EL2](AArch64-mdcr_el2.md).<br>In addition, when EL2 is enabled in the current Security state, if:<br>• The Effective value of HCR_EL2.E2H is not 1, the Effective values of the HCR_EL2.{FMO, IMO, AMO} fields are 1.<br>• The Effective value of HCR_EL2.E2H is 1, the Effective values of the HCR_EL2.{FMO, IMO, AMO} fields are 0.<br>For further information on the behavior of this bit when the Effective value of E2H is 1, see 'Behavior of HCR_EL2.E2H'. |

HCR_EL2.TGE must not be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TGE == '1'.

#### TVM, bit [26]

Trap Virtual Memory controls. Traps writes to the virtual memory control registers to EL2, when EL2 is enabled in the current Security state, as follows:

- If EL1 is using AArch64, the following registers are trapped to EL2 and reported using EC syndrome value `0x18` for `MSR` and `0x14` for `MSRR`:
  - [SCTLR_EL1](AArch64-sctlr_el1.md), [TTBR0_EL1](AArch64-ttbr0_el1.md), [TTBR1_EL1](AArch64-ttbr1_el1.md), [TCR_EL1](AArch64-tcr_el1.md), [ESR_EL1](AArch64-esr_el1.md), [FAR_EL1](AArch64-far_el1.md), [AFSR0_EL1](AArch64-afsr0_el1.md), [AFSR1_EL1](AArch64-afsr1_el1.md), [MAIR_EL1](AArch64-mair_el1.md), [AMAIR_EL1](AArch64-amair_el1.md), and [CONTEXTIDR_EL1](AArch64-contextidr_el1.md).
  - If FEAT_AIE is implemented, [MAIR2_EL1](AArch64-mair2_el1.md) and [AMAIR2_EL1](AArch64-amair2_el1.md).
  - If FEAT_S1PIE is implemented, [PIRE0_EL1](AArch64-pire0_el1.md) and [PIR_EL1](AArch64-pir_el1.md).
  - If FEAT_S1POE is implemented, [POR_EL0](AArch64-por_el0.md) and [POR_EL1](AArch64-por_el1.md).
  - If FEAT_S2POE is implemented, [S2POR_EL1](AArch64-s2por_el1.md).
  - If FEAT_TCR2 is implemented, [TCR2_EL1](AArch64-tcr2_el1.md).
  - If FEAT_SCTLR2 is implemented, [SCTLR2_EL1](AArch64-sctlr2_el1.md).
- If the Effective value of HCR_EL2.{E2H, TGE} is not {1, 1}, and EL0 is using AArch64, EL0 accesses to the following registers are trapped to EL2 and reported using EC syndrome value `0x18` for `MSR`:
  - If FEAT_S1POE is implemented, [POR_EL0](AArch64-por_el0.md).
- If EL1 is using AArch32, EL1 accesses using MCR to the following registers are trapped to EL2 and reported using EC syndrome value `0x03`, accesses using MCRR are trapped to EL2 and reported using EC syndrome value `0x04`:
  - [SCTLR](AArch32-sctlr.md), [TTBR0](AArch32-ttbr0.md), [TTBR1](AArch32-ttbr1.md), [TTBCR](AArch32-ttbcr.md), [TTBCR2](AArch32-ttbcr2.md), [DACR](AArch32-dacr.md), [DFSR](AArch32-dfsr.md), [IFSR](AArch32-ifsr.md), [DFAR](AArch32-dfar.md), [IFAR](AArch32-ifar.md), [ADFSR](AArch32-adfsr.md), [AIFSR](AArch32-aifsr.md), [PRRR](AArch32-prrr.md), [NMRR](AArch32-nmrr.md), [MAIR0](AArch32-mair0.md), [MAIR1](AArch32-mair1.md), [AMAIR0](AArch32-amair0.md), [AMAIR1](AArch32-amair1.md), and [CONTEXTIDR](AArch32-contextidr.md).

| TVM | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Write accesses to the specified Virtual Memory control registers are trapped to EL2, when EL2 is enabled in the current Security state. |

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TVM == '1'.

#### TTLB, bit [25]

Trap TLB maintenance instructions. Traps execution of TLB maintenance instructions at EL1 to EL2, when EL2 is enabled in the current Security state, as follows:

- If EL1 is using AArch64, then the following instructions are trapped to EL2 and reported using EC syndrome value `0x18`:
  - [TLBI VMALLE1](AArch64-tlbi-vmalle1.md), [TLBI VAE1](AArch64-tlbi-vae1.md), [TLBI ASIDE1](AArch64-tlbi-aside1.md), [TLBI VAAE1](AArch64-tlbi-vaae1.md), [TLBI VALE1](AArch64-tlbi-vale1.md), and [TLBI VAALE1](AArch64-tlbi-vaale1.md).
  - [TLBI VMALLE1IS](AArch64-tlbi-vmalle1is.md), [TLBI VAE1IS](AArch64-tlbi-vae1is.md), [TLBI ASIDE1IS](AArch64-tlbi-aside1is.md), [TLBI VAAE1IS](AArch64-tlbi-vaae1is.md), [TLBI VALE1IS](AArch64-tlbi-vale1is.md), and [TLBI VAALE1IS](AArch64-tlbi-vaale1is.md).
  - If FEAT_TLBIOS is implemented, [TLBI VMALLE1OS](AArch64-tlbi-vmalle1os.md), [TLBI VAE1OS](AArch64-tlbi-vae1os.md), [TLBI ASIDE1OS](AArch64-tlbi-aside1os.md), [TLBI VAAE1OS](AArch64-tlbi-vaae1os.md), [TLBI VALE1OS](AArch64-tlbi-vale1os.md), and [TLBI VAALE1OS](AArch64-tlbi-vaale1os.md).
  - If FEAT_TLBIRANGE is implemented, [TLBI RVAE1](AArch64-tlbi-rvae1.md), [TLBI RVAAE1](AArch64-tlbi-rvaae1.md), [TLBI RVALE1](AArch64-tlbi-rvale1.md), [TLBI RVAALE1](AArch64-tlbi-rvaale1.md), [TLBI RVAE1IS](AArch64-tlbi-rvae1is.md), [TLBI RVAAE1IS](AArch64-tlbi-rvaae1is.md), [TLBI RVALE1IS](AArch64-tlbi-rvale1is.md), and [TLBI RVAALE1IS](AArch64-tlbi-rvaale1is.md).
  - If FEAT_TLBIOS and FEAT_TLBIRANGE are implemented, [TLBI RVAE1OS](AArch64-tlbi-rvae1os.md), [TLBI RVAAE1OS](AArch64-tlbi-rvaae1os.md), [TLBI RVALE1OS](AArch64-tlbi-rvale1os.md), and [TLBI RVAALE1OS](AArch64-tlbi-rvaale1os.md).
- If EL1 is using AArch32, then the following instructions are trapped to EL2 and reported using EC syndrome value `0x03`:
  - [TLBIALLIS](AArch32-tlbiallis.md), [TLBIMVAIS](AArch32-tlbimvais.md), [TLBIASIDIS](AArch32-tlbiasidis.md), [TLBIMVAAIS](AArch32-tlbimvaais.md), [TLBIMVALIS](AArch32-tlbimvalis.md), and [TLBIMVAALIS](AArch32-tlbimvaalis.md).
  - [TLBIALL](AArch32-tlbiall.md), [TLBIMVA](AArch32-tlbimva.md), [TLBIASID](AArch32-tlbiasid.md), [TLBIMVAA](AArch32-tlbimvaa.md), [TLBIMVAL](AArch32-tlbimval.md), and [TLBIMVAAL](AArch32-tlbimvaal.md)
  - [ITLBIALL](AArch32-itlbiall.md), [ITLBIMVA](AArch32-itlbimva.md), and [ITLBIASID](AArch32-itlbiasid.md).
  - [DTLBIALL](AArch32-dtlbiall.md), [DTLBIMVA](AArch32-dtlbimva.md), and [DTLBIASID](AArch32-dtlbiasid.md).

| TTLB | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 execution of the specified TLB maintenance instructions are trapped to EL2, when EL2 is enabled in the current Security state. |

When HCR_EL2.TGE is 1, the PE ignores the value of this field for all purposes other than a direct read of this field.

If the Effective value of [NVHCR_EL2](AArch64-nvhcr_el2.md).TGE is 1, TLBI instructions that apply to stage 1 of the EL1&0 translation regime have their architected effect instead of being trapped, in each of the following cases:

- TLBI instructions that do not specify IS or OS, if [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLB is 1.
- TLBI instructions that specify IS, if [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLBIS is 1.
- TLBI instructions that specify OS, if [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLBOS is 1.

> The TLB maintenance instructions are **UNDEFINED** at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TTLB == '1'.

#### TPU, bit [24]

Trap cache maintenance instructions that operate to the Point of Unification. Traps execution of those cache maintenance instructions at EL0 and EL1 to EL2, when EL2 is enabled in the current Security state, as follows:

- If EL0 is using AArch64 and the value of [SCTLR_EL1](AArch64-sctlr_el1.md).UCI is 1, then the following instructions at EL0 are trapped to EL2 and reported with EC syndrome value `0x18`:
  - [IC IVAU](AArch64-ic-ivau.md) and [DC CVAU](AArch64-dc-cvau.md).
- If EL1 is using AArch64, then the following instructions at EL1 are trapped to EL2 and reported with EC syndrome value `0x18`:
  - [IC IVAU](AArch64-ic-ivau.md), [IC IALLU](AArch64-ic-iallu.md), [IC IALLUIS](AArch64-ic-ialluis.md), and [DC CVAU](AArch64-dc-cvau.md).
- If EL1 is using AArch32, then the following instructions are trapped to EL2 and reported with EC syndrome value `0x03`:
  - [ICIMVAU](AArch32-icimvau.md), [ICIALLU](AArch32-iciallu.md), [ICIALLUIS](AArch32-icialluis.md), and [DCCMVAU](AArch32-dccmvau.md).

> When [SCTLR_EL1](AArch64-sctlr_el1.md).UCI is 0, the trap on execution of instructions at EL0 is higher priority than this control.
>
> An exception generated because an instruction is **UNDEFINED** at EL0 is higher priority than this trap to EL2. In addition:
>
> - [IC IALLUIS](AArch64-ic-ialluis.md) and [IC IALLU](AArch64-ic-iallu.md) are always **UNDEFINED** at EL0 using AArch64.
> - [ICIMVAU](AArch32-icimvau.md), [ICIALLU](AArch32-iciallu.md), [ICIALLUIS](AArch32-icialluis.md), and [DCCMVAU](AArch32-dccmvau.md) are always **UNDEFINED** at EL0 using AArch32.

| TPU | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | For each of the specified instructions, if the execution of the instruction can be trapped, access is trapped to EL2, when EL2 is enabled in the current Security state. |

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TPU == '1'.

#### TPCP, bit [23]

Trap data or unified cache maintenance instructions that operate to the Point of Coherency, Persistence, or Physical Storage. When EL2 is enabled in the current Security state, traps execution of cache maintenance instructions at EL0 and EL1 to EL2 as follows:

- If EL0 is using AArch64 and the value of [SCTLR_EL1](AArch64-sctlr_el1.md).UCI is 1, then the following instructions at EL0 are trapped to EL2 and reported using EC syndrome value `0x18`:
  - [DC CIVAC](AArch64-dc-civac.md) and [DC CVAC](AArch64-dc-cvac.md).
  - If FEAT_MTE is implemented, [DC CIGVAC](AArch64-dc-cigvac.md), [DC CIGDVAC](AArch64-dc-cigdvac.md), [DC CGVAC](AArch64-dc-cgvac.md), and [DC CGDVAC](AArch64-dc-cgdvac.md).
  - If FEAT_DPB is implemented, [DC CVAP](AArch64-dc-cvap.md).
  - If FEAT_DPB and FEAT_MTE are implemented, [DC CGVAP](AArch64-dc-cgvap.md) and [DC CGDVAP](AArch64-dc-cgdvap.md).
  - If FEAT_DPB2 is implemented, [DC CVADP](AArch64-dc-cvadp.md).
  - If FEAT_DPB2 and FEAT_MTE are implemented, [DC CGVADP](AArch64-dc-cgvadp.md) and [DC CGDVADP](AArch64-dc-cgdvadp.md).
- If FEAT_OCCMO is implemented, [DC CIVAOC](AArch64-dc-civaoc.md), [DC CIGDVAOC](AArch64-dc-cigdvaoc.md), [DC CVAOC](AArch64-dc-cvaoc.md) and [DC CGDVAOC](AArch64-dc-cgdvaoc.md).
- If EL1 is using AArch64, then the following instructions at EL1 are trapped to EL2 and reported using EC syndrome value `0x18`:
  - [DC IVAC](AArch64-dc-ivac.md), [DC CIVAC](AArch64-dc-civac.md) and [DC CVAC](AArch64-dc-cvac.md).
  - If FEAT_MTE is implemented, [DC CIGVAC](AArch64-dc-cigvac.md), [DC CIGDVAC](AArch64-dc-cigdvac.md), [DC IGVAC](AArch64-dc-igvac.md), [DC IGDVAC](AArch64-dc-igdvac.md), [DC CGVAC](AArch64-dc-cgvac.md), and [DC CGDVAC](AArch64-dc-cgdvac.md).
  - If FEAT_DPB is implemented, [DC CVAP](AArch64-dc-cvap.md).
  - If FEAT_DPB and FEAT_MTE are implemented, [DC CGVAP](AArch64-dc-cgvap.md) and [DC CGDVAP](AArch64-dc-cgdvap.md).
  - If FEAT_DPB2 is implemented, [DC CVADP](AArch64-dc-cvadp.md).
  - If FEAT_DPB2 and FEAT_MTE are implemented, [DC CGVADP](AArch64-dc-cgvadp.md) and [DC CGDVADP](AArch64-dc-cgdvadp.md).
  - If FEAT_PoPS is implemented, [DC CIVAPS](AArch64-dc-civaps.md).
  - If FEAT_PoPS and FEAT_MTE2 are implemented, [DC CIGDVAPS](AArch64-dc-cigdvaps.md).
- If FEAT_OCCMO is implemented, [DC CIVAOC](AArch64-dc-civaoc.md), [DC CIGDVAOC](AArch64-dc-cigdvaoc.md), [DC CVAOC](AArch64-dc-cvaoc.md) and [DC CGDVAOC](AArch64-dc-cgdvaoc.md).
- If EL1 is using AArch32, then the following instructions at EL1 are trapped to EL2 and reported using EC syndrome value `0x03`:
  - [DCIMVAC](AArch32-dcimvac.md), [DCCIMVAC](AArch32-dccimvac.md), and [DCCMVAC](AArch32-dccmvac.md).

> This field was previously named TPC.
>
> When [SCTLR_EL1](AArch64-sctlr_el1.md).UCI is 0, the trap on execution of instructions at EL0 is higher priority than this control.
>
> An exception generated because an instruction is **UNDEFINED** at EL0 is higher priority than this trap to EL2. In addition:
>
> - AArch64 instructions which invalidate by VA to the Point of Coherency or Physical Storage are always **UNDEFINED** at EL0 using AArch64.
> - [DCIMVAC](AArch32-dcimvac.md), [DCCIMVAC](AArch32-dccimvac.md), and [DCCMVAC](AArch32-dccmvac.md) are always **UNDEFINED** at EL0 using AArch32.

| TPCP | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | For each of the specified instructions, if the execution of the instruction can be trapped, it is trapped to EL2, when EL2 is enabled in the current Security state. |

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TPCP == '1'.

#### TSW, bit [22]

Trap data or unified cache maintenance instructions that operate by Set/Way. Traps execution of those cache maintenance instructions at EL1 to EL2, when EL2 is enabled in the current Security state, as follows:

- If EL1 is using AArch64, then the following instructions are trapped to EL2 and reported with EC syndrome value `0x18`:
  - [DC ISW](AArch64-dc-isw.md), [DC CSW](AArch64-dc-csw.md), and [DC CISW](AArch64-dc-cisw.md).
  - If FEAT_MTE2 is implemented, [DC IGSW](AArch64-dc-igsw.md), [DC IGDSW](AArch64-dc-igdsw.md), [DC CGSW](AArch64-dc-cgsw.md), [DC CGDW](AArch64-dc-cgdsw.md), [DC CIGSW](AArch64-dc-cigsw.md), and [DC CIGDSW](AArch64-dc-cigdsw.md).
- If EL1 is using AArch32, then the following instructions are trapped to EL2 and reported with EC syndrome value `0x03`:
  - [DCISW](AArch32-dcisw.md), [DCCSW](AArch32-dccsw.md), and [DCCISW](AArch32-dccisw.md).

> An exception generated because an instruction is **UNDEFINED** at EL0 is higher priority than this trap to EL2, and these instructions are always **UNDEFINED** at EL0.

| TSW | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Execution of the specified instructions is trapped to EL2, when EL2 is enabled in the current Security state. |

When HCR_EL2.TGE is 1, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TSW == '1'.

#### TACR, bit [21]

Trap Auxiliary Control Registers. Traps EL1 accesses to the Auxiliary Control Registers to EL2, when EL2 is enabled in the current Security state, as follows:

- If EL1 is using AArch64, accesses to [ACTLR_EL1](AArch64-actlr_el1.md) to EL2, are trapped to EL2 and reported using EC syndrome value `0x18`.
- If EL1 is using AArch32, accesses to [ACTLR](AArch32-actlr.md) and, if implemented, [ACTLR2](AArch32-actlr2.md) are trapped to EL2 and reported using EC syndrome value `0x03`.

| TACR | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 accesses to the specified registers are trapped to EL2, when EL2 is enabled in the current Security state. |

When HCR_EL2.TGE is 1, the PE ignores the value of this field for all purposes other than a direct read of this field.

> [ACTLR_EL1](AArch64-actlr_el1.md) is not accessible at EL0.
>
> [ACTLR](AArch32-actlr.md) and [ACTLR2](AArch32-actlr2.md) are not accessible at EL0.
>
> The Auxiliary Control Registers are **IMPLEMENTATION DEFINED** registers that might implement global control bits for the PE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TACR == '1'.

#### TIDCP, bit [20]

Trap **IMPLEMENTATION DEFINED** functionality. Traps EL1 accesses to the encodings reserved for **IMPLEMENTATION DEFINED** functionality to EL2, when EL2 is enabled in the current Security state as follows:

- In AArch64 state, EL1 access to the encodings in the following reserved encoding spaces are trapped:
  - **IMPLEMENTATION DEFINED** System instructions, which are accessed using SYS and SYSL, with CRn == {11, 15}, and are reported using EC syndrome value `0x18`.
  - **IMPLEMENTATION DEFINED** System instructions, which are accessed using SYSP, with CRn == {11, 15}, and are reported using EC syndrome value `0x14`.
  - **IMPLEMENTATION DEFINED** System registers, which are accessed using MRS and MSR with the [S3_\<op1\>_\<Cn\>_\<Cm\>_\<op2\>](AArch64-s3_op1_cn_cm_op2.md) register name, and are reported using EC syndrome `0x18`.
  - **IMPLEMENTATION DEFINED** System registers, which are accessed using MRRS and MSRR with the [S3_\<op1\>_\<Cn\>_\<Cm\>_\<op2\>](AArch64-s3_op1_cn_cm_op2.md) register name, and are reported using EC syndrome `0x14`.
- In AArch32 state, MCR and MRC access to instructions with the following encodings are trapped and reported using EC syndrome value `0x03`:
  - All coproc==p15, CRn==c9, opc1 == {0-7}, CRm == {c0-c2, c5-c8}, opc2 == {0-7}.
  - All coproc==p15, CRn==c10, opc1 =={0-7}, CRm == {c0, c1, c4, c8}, opc2 == {0-7}.
  - All coproc==p15, CRn==c11, opc1=={0-7}, CRm == {c0-c8, c15}, opc2 == {0-7}.

For accesses to these regions of encoding space by EL0, all of the following apply:

- If FEAT_TIDCP1 is implemented, traps caused by [SCTLR_EL1](AArch64-sctlr_el1.md).TIDCP and [SCTLR_EL2](AArch64-sctlr_el2.md).TIDCP are reported with higher priority than traps caused by this control.
- If FEAT_TIDCP1 is not implemented, or the access is not trapped by SCTLR_ELx.TIDCP, one of the following applies:
  - If [HCR_EL2](AArch64-hcr_el2.md).TIDCP is 0 then it is **IMPLEMENTATION DEFINED**, for each encoding, whether the access is performed, is **UNDEFINED**, or is trapped by an **IMPLEMENTATION DEFINED** mechanism.
  - If [HCR_EL2](AArch64-hcr_el2.md).TIDCP is 1 then it is **IMPLEMENTATION DEFINED**, for each encoding, whether the access is trapped to EL2. If it is not trapped it is **UNDEFINED**.

| TIDCP | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL1 accesses to or execution of the specified encodings reserved for **IMPLEMENTATION DEFINED** functionality are trapped to EL2, when EL2 is enabled in the current Security state. |

An implementation can also include **IMPLEMENTATION DEFINED** registers that provide additional controls, to give finer-grained control of the trapping of **IMPLEMENTATION DEFINED** features.

> The trapping of accesses to these registers from EL1 is higher priority than an exception resulting from the register access being **UNDEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TIDCP == '1'.

#### TSC, bit [19]

Trap `SMC` instructions. Traps EL1 execution of `SMC` instructions to EL2, when EL2 is enabled in the current Security state.

If execution is in AArch64 state, the trap is reported using EC syndrome value `0x17`.

If execution is in AArch32 state, the trap is reported using EC syndrome value `0x13`.

> HCR_EL2.TSC traps execution of the `SMC` instruction. It is not a routing control for the `SMC` exception. Trap exceptions and `SMC` exceptions have different preferred return addresses.

| TSC | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | If EL3 is implemented, then any attempt to execute an `SMC` instruction at EL1 is trapped to EL2, when EL2 is enabled in the current Security state, regardless of the value of [SCR_EL3](AArch64-scr_el3.md).SMD.<br>If EL3 is not implemented and the Effective value of HCR_EL2.NV is 1, then any attempt to execute an SMC instruction at EL1 using AArch64 is trapped to EL2.<br>If EL3 is not implemented and the Effective value of HCR_EL2.NV is 0, then it is **IMPLEMENTATION DEFINED** whether:<br>• Any attempt to execute an SMC instruction at EL1 is trapped to EL2, when EL2 is enabled in the current Security state.<br>• Any attempt to execute an SMC instruction is **UNDEFINED**. |

In AArch32 state, the Armv8-A architecture permits, but does not require, this trap to apply to conditional `SMC` instructions that fail their condition code check, in the same way as with traps on other conditional instructions.

`SMC` instructions are **UNDEFINED** at EL0.

If EL3 is not implemented and the Effective value of HCR_EL2.NV is 0, then it is **IMPLEMENTATION DEFINED** whether this bit is:

- **RES0**.
- Implemented with the functionality as described in HCR_EL2.TSC.

When HCR_EL2.TGE is 1, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TSC == '1'.

#### TID3, bit [18]

Trap ID group 3. Traps EL1 reads of group 3 ID registers to EL2, when EL2 is enabled in the current Security state, as follows:

In AArch64 state:

- Reads of the following registers are trapped to EL2, reported using EC syndrome value `0x18`:
  - [ID_PFR0_EL1](AArch64-id_pfr0_el1.md), [ID_PFR1_EL1](AArch64-id_pfr1_el1.md), [ID_DFR0_EL1](AArch64-id_dfr0_el1.md), [ID_AFR0_EL1](AArch64-id_afr0_el1.md), [ID_MMFR0_EL1](AArch64-id_mmfr0_el1.md), [ID_MMFR1_EL1](AArch64-id_mmfr1_el1.md), [ID_MMFR2_EL1](AArch64-id_mmfr2_el1.md), [ID_MMFR3_EL1](AArch64-id_mmfr3_el1.md), [ID_ISAR0_EL1](AArch64-id_isar0_el1.md), [ID_ISAR1_EL1](AArch64-id_isar1_el1.md), [ID_ISAR2_EL1](AArch64-id_isar2_el1.md), [ID_ISAR3_EL1](AArch64-id_isar3_el1.md), [ID_ISAR4_EL1](AArch64-id_isar4_el1.md), [ID_ISAR5_EL1](AArch64-id_isar5_el1.md), [MVFR0_EL1](AArch64-mvfr0_el1.md), [MVFR1_EL1](AArch64-mvfr1_el1.md), and [MVFR2_EL1](AArch64-mvfr2_el1.md).
  - [ID_AA64PFR0_EL1](AArch64-id_aa64pfr0_el1.md), [ID_AA64PFR1_EL1](AArch64-id_aa64pfr1_el1.md), [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md), [ID_AA64DFR1_EL1](AArch64-id_aa64dfr1_el1.md), [ID_AA64ISAR0_EL1](AArch64-id_aa64isar0_el1.md), [ID_AA64ISAR1_EL1](AArch64-id_aa64isar1_el1.md), [ID_AA64MMFR0_EL1](AArch64-id_aa64mmfr0_el1.md), [ID_AA64MMFR1_EL1](AArch64-id_aa64mmfr1_el1.md), [ID_AA64AFR0_EL1](AArch64-id_aa64afr0_el1.md), and [ID_AA64AFR1_EL1](AArch64-id_aa64afr1_el1.md).
  - If FEAT_FGT is implemented, reads of the following registers are trapped to EL2. If FEAT_FGT is not implemented, reads of the following registers are trapped to EL2, unless the registers are implemented as RAZ, when it is **IMPLEMENTATION DEFINED** whether accesses are trapped to EL2.
    - [ID_PFR2_EL1](AArch64-id_pfr2_el1.md), [ID_MMFR4_EL1](AArch64-id_mmfr4_el1.md) and [ID_MMFR5_EL1](AArch64-id_mmfr5_el1.md).
    - [ID_AA64MMFR3_EL1](AArch64-id_aa64mmfr3_el1.md).
    - [ID_AA64MMFR4_EL1](AArch64-id_aa64mmfr4_el1.md).
    - [ID_AA64PFR2_EL1](AArch64-id_aa64pfr2_el1.md).
    - [ID_AA64MMFR2_EL1](AArch64-id_aa64mmfr2_el1.md) and [ID_ISAR6_EL1](AArch64-id_isar6_el1.md).
    - [ID_DFR1_EL1](AArch64-id_dfr1_el1.md).
    - [ID_AA64ZFR0_EL1](AArch64-id_aa64zfr0_el1.md).
    - [ID_AA64SMFR0_EL1](AArch64-id_aa64smfr0_el1.md).
    - [ID_AA64ISAR2_EL1](AArch64-id_aa64isar2_el1.md).
  - If FEAT_FGT is implemented, this field traps all MRS accesses to registers in the following range that are not already mentioned in this field description: op0 == 3, op1 == 0, CRn == 0, CRm == {2-7}, op2 == {0-7}. If FEAT_FGT is not implemented, it is **IMPLEMENTATION DEFINED** whether this field traps accesses to registers in the range.

In AArch32 state:

- VMRS access to [MVFR0](AArch32-mvfr0.md), [MVFR1](AArch32-mvfr1.md), and [MVFR2](AArch32-mvfr2.md), are trapped to EL2, reported using EC syndrome value `0x08`, unless access is also trapped by [HCPTR](AArch32-hcptr.md) which takes priority.
- MRC access to the following registers are trapped to EL2, reported using EC syndrome value `0x03`:
  - [ID_PFR0](AArch32-id_pfr0.md), [ID_PFR1](AArch32-id_pfr1.md), [ID_PFR2](AArch32-id_pfr2.md), [ID_DFR0](AArch32-id_dfr0.md), [ID_AFR0](AArch32-id_afr0.md), [ID_MMFR0](AArch32-id_mmfr0.md), [ID_MMFR1](AArch32-id_mmfr1.md), [ID_MMFR2](AArch32-id_mmfr2.md), [ID_MMFR3](AArch32-id_mmfr3.md), [ID_ISAR0](AArch32-id_isar0.md), [ID_ISAR1](AArch32-id_isar1.md), [ID_ISAR2](AArch32-id_isar2.md), [ID_ISAR3](AArch32-id_isar3.md), [ID_ISAR4](AArch32-id_isar4.md), and [ID_ISAR5](AArch32-id_isar5.md).
  - If FEAT_FGT is implemented:
    - [ID_MMFR4](AArch32-id_mmfr4.md) and [ID_MMFR5](AArch32-id_mmfr5.md).
    - [ID_ISAR6](AArch32-id_isar6.md).
    - [ID_DFR1](AArch32-id_dfr1.md).
    - This field traps all MRC accesses to encodings in the following range that are not already mentioned in this field description: coproc == p15, opc1 == 0, CRn == c0, CRm == {c2-c7}, opc2 == {0-7}.
  - If FEAT_FGT is not implemented:
    - [ID_MMFR4](AArch32-id_mmfr4.md) and [ID_MMFR5](AArch32-id_mmfr5.md) are trapped to EL2, unless implemented as RAZ, when it is **IMPLEMENTATION DEFINED** whether accesses to [ID_MMFR4](AArch32-id_mmfr4.md) or [ID_MMFR5](AArch32-id_mmfr5.md) are trapped.
    - [ID_ISAR6](AArch32-id_isar6.md) is trapped to EL2, unless implemented as RAZ, when it is **IMPLEMENTATION DEFINED** whether accesses to [ID_ISAR6](AArch32-id_isar6.md) are trapped to EL2.
    - [ID_DFR1](AArch32-id_dfr1.md) is trapped to EL2, unless implemented as RAZ, when it is **IMPLEMENTATION DEFINED** whether accesses to [ID_DFR1](AArch32-id_dfr1.md) are trapped to EL2.
    - Otherwise, it is **IMPLEMENTATION DEFINED** whether this bit traps all MRC accesses to registers in the following range not already mentioned in this field description with coproc == p15, opc1 == 0, CRn == c0, CRm == {c2-c7}, opc2 == {0-7}.

| TID3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | The specified EL1 read accesses to ID group 3 registers are trapped to EL2, when EL2 is enabled in the current Security state. |

When HCR_EL2.TGE is 1, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TID3 == '1'.

#### TID2, bit [17]

Trap ID group 2. Traps the following register accesses to EL2, when EL2 is enabled in the current Security state, as follows:

- If EL1 is using AArch64, reads of [CTR_EL0](AArch64-ctr_el0.md), [CCSIDR_EL1](AArch64-ccsidr_el1.md), [CCSIDR2_EL1](AArch64-ccsidr2_el1.md), [CLIDR_EL1](AArch64-clidr_el1.md), and [CSSELR_EL1](AArch64-csselr_el1.md) are trapped to EL2, reported using EC syndrome value `0x18`.
- If EL0 is using AArch64 and the value of [SCTLR_EL1](AArch64-sctlr_el1.md).UCT is not 0, reads of [CTR_EL0](AArch64-ctr_el0.md) are trapped to EL2, reported using EC syndrome value `0x18`. If the value of [SCTLR_EL1](AArch64-sctlr_el1.md).UCT is 0, then EL0 reads of [CTR_EL0](AArch64-ctr_el0.md) are trapped to EL1 and the resulting exception takes precedence over this trap.
- If EL1 is using AArch64, writes to [CSSELR_EL1](AArch64-csselr_el1.md) are trapped to EL2, reported using EC syndrome value `0x18`.
- If EL1 is using AArch32, reads of [CTR](AArch32-ctr.md), [CCSIDR](AArch32-ccsidr.md), [CCSIDR2](AArch32-ccsidr2.md), [CLIDR](AArch32-clidr.md), and [CSSELR](AArch32-csselr.md) are trapped to EL2, reported using EC syndrome value `0x03`.
- If EL1 is using AArch32, writes to [CSSELR](AArch32-csselr.md) are trapped to EL2, reported using EC syndrome value `0x03`.

| TID2 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | The specified EL1 and EL0 accesses to ID group 2 registers are trapped to EL2, when EL2 is enabled in the current Security state. |

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TID2 == '1'.

#### TID1, bit [16]

Trap ID group 1. Traps EL1 reads of the following registers to EL2, when EL2 is enabled in the current Security state as follows:

- In AArch64 state, accesses of [REVIDR_EL1](AArch64-revidr_el1.md) and [AIDR_EL1](AArch64-aidr_el1.md), reported using EC syndrome value `0x18`.
- When FEAT_SME is implemented, accesses of [SMIDR_EL1](AArch64-smidr_el1.md), reported using EC syndrome value `0x18`.
- In AArch32 state, accesses of [TCMTR](AArch32-tcmtr.md), [TLBTR](AArch32-tlbtr.md), [REVIDR](AArch32-revidr.md), and [AIDR](AArch32-aidr.md), reported using EC syndrome value `0x03`.

| TID1 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | The specified EL1 read accesses to ID group 1 registers are trapped to EL2, when EL2 is enabled in the current Security state. |

When HCR_EL2.TGE is 1, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TID1 == '1'.

#### TID0, bit [15] when FEAT_AA32 is implemented

Trap ID group 0. Traps the following register accesses to EL2:

- EL1 reads of the [JIDR](AArch32-jidr.md), reported using EC syndrome value `0x05`.
- If the [JIDR](AArch32-jidr.md) is RAZ from EL0, EL0 reads of the [JIDR](AArch32-jidr.md), reported using EC syndrome value `0x05`.
- EL1 accesses using VMRS of the [FPSID](AArch32-fpsid.md), reported using EC syndrome value `0x08`.

> - It is **IMPLEMENTATION DEFINED** whether the [JIDR](AArch32-jidr.md) is RAZ or **UNDEFINED** at EL0. If it is **UNDEFINED** at EL0, then any resulting exception takes precedence over this trap.
> - The [FPSID](AArch32-fpsid.md) is not accessible at EL0 using AArch32.
> - Writes to the [FPSID](AArch32-fpsid.md) are ignored, and not trapped by this control.

| TID0 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | The specified EL1 read accesses to ID group 0 registers are trapped to EL2, when EL2 is enabled in the current Security state. |

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TID0 == '1'.

#### Otherwise

Reserved, **RES0**.

#### TWE, bit [14]

Traps EL0 and EL1 execution of WFE instructions to EL2, when EL2 is enabled in the current Security state, from both Execution states, reported using EC syndrome value `0x01`.

When FEAT_WFxT is implemented, this trap also applies to the WFET instruction.

| TWE | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Any attempt to execute a WFE instruction at EL1 or EL0 is trapped to EL2, when EL2 is enabled in the current Security state, if the instruction would otherwise have caused the PE to enter a low-power state and it is not trapped by [SCTLR](AArch32-sctlr.md).nTWE or [SCTLR_EL1](AArch64-sctlr_el1.md).nTWE. |

In AArch32 state, the attempted execution of a conditional WFE instruction is trapped only if the instruction passes its condition code check.

> Since a WFE can complete at any time, even without a Wakeup event, the traps on WFE are not guaranteed to be taken, even if the WFE is executed when there is no Wakeup event. The only guarantee is that if the instruction does not complete in finite time in the absence of a Wakeup event, the trap will be taken.

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

For more information about when WFE instructions can cause the PE to enter a low-power state, see 'Wait for Event mechanism and Send event'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TWE == '1'.

#### TWI, bit [13]

Traps EL0 and EL1 execution of WFI instructions to EL2, when EL2 is enabled in the current Security state, from both Execution states, reported using EC syndrome value `0x01`.

When FEAT_WFxT is implemented, this trap also applies to the WFIT instruction.

| TWI | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | Any attempt to execute a WFI instruction at EL0 or EL1 is trapped to EL2, when EL2 is enabled in the current Security state, if the instruction would otherwise have caused the PE to enter a low-power state and it is not trapped by [SCTLR](AArch32-sctlr.md).nTWI or [SCTLR_EL1](AArch64-sctlr_el1.md).nTWI. |

In AArch32 state, the attempted execution of a conditional WFI instruction is trapped only if the instruction passes its condition code check.

> Since a WFI can complete at any time, even without a Wakeup event, the traps on WFI are not guaranteed to be taken, even if the WFI is executed when there is no Wakeup event. The only guarantee is that if the instruction does not complete in finite time in the absence of a Wakeup event, the trap will be taken.

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

For more information about when WFI instructions can cause the PE to enter a low-power state, see 'Wait for Interrupt'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.TWI == '1'.

#### DC, bit [12] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Default Cacheability.

| DC | Meaning |
| --- | --- |
| 0b0 | This control has no effect on the EL1&0 translation regime. |

This field is **RES0**.

#### Otherwise

Default Cacheability.

| DC | Meaning |
| --- | --- |
| 0b0 | This control has no effect on the EL1&0 translation regime. |
| 0b1 | In any Security state:<br>• When EL1 is using AArch64, the PE behaves as if the value of the [SCTLR_EL1](AArch64-sctlr_el1.md).M field is 0 for all purposes other than returning the value of a direct read of [SCTLR_EL1](AArch64-sctlr_el1.md).<br>• When EL1 is using AArch32, the PE behaves as if the value of the [SCTLR](AArch32-sctlr.md).M field is 0 for all purposes other than returning the value of a direct read of [SCTLR](AArch32-sctlr.md).<br>• The PE behaves as if the value of the HCR_EL2.VM field is 1 for all purposes other than returning the value of a direct read of HCR_EL2.<br>• The memory type produced by stage 1 of the EL10 translation regime is Normal Non-Shareable, Inner Write-Back Read-Allocate Write-Allocate, Outer Write-Back Read-Allocate Write-Allocate. |

This field has no effect on the EL2, EL2&0, and EL3 translation regimes.

This bit is permitted to be cached in a TLB.

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.DC == '1'.

#### BSU, bits [11:10]

Barrier Shareability upgrade. This field determines the minimum shareability domain that is applied to any barrier instruction executed from EL1 or EL0:

| BSU | Meaning |
| --- | --- |
| 0b00 | No effect. |
| 0b01 | Inner Shareable. |
| 0b10 | Outer Shareable. |
| 0b11 | Full system. |

This value is combined with the specified level of the barrier held in its instruction, using the same principles as combining the shareability attributes from two stages of address translation.

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.BSU == '1'.

#### FB, bit [9] when FEAT_TLBID is implemented

Force broadcast. Configures how TLBI and IC instructions are broadcast when executed from EL1.

The Non-shareable invalidate instructions affected by this bit are:

- In AArch32 state: [BPIALL](AArch32-bpiall.md), [TLBIALL](AArch32-tlbiall.md), [TLBIMVA](AArch32-tlbimva.md), [TLBIASID](AArch32-tlbiasid.md), [DTLBIALL](AArch32-dtlbiall.md), [DTLBIMVA](AArch32-dtlbimva.md), [DTLBIASID](AArch32-dtlbiasid.md), [ITLBIALL](AArch32-itlbiall.md), [ITLBIMVA](AArch32-itlbimva.md), [ITLBIASID](AArch32-itlbiasid.md), [TLBIMVAA](AArch32-tlbimvaa.md), [ICIALLU](AArch32-iciallu.md), [TLBIMVAL](AArch32-tlbimval.md), and [TLBIMVAAL](AArch32-tlbimvaal.md).
- In AArch64 state:
  - All `TLBI` instructions that are executable at EL1 and do not specify IS or OS.
  - All `TLBIP` instructions that are executable at EL1 and do not specify IS or OS.
  - `IC IALLU`.

The Inner-shareable invalidate instructions affected by this bit are:

- In AArch64 state:
  - All `TLBI` instructions that are executable at EL1 and specify IS.
  - All `TLBIP` instructions that are executable at EL1 and specify IS.
  - `IC IALLUIS`.

This field is used in combination with [HCRX_EL2](AArch64-hcrx_el2.md).FNB control, as follows:

| FNB | FB | Meaning |
| --- | --- | --- |
| `0b0` | `0b0` | The specified instructions are not affected by this control. |
| `0b0` | `0b1` | When one of the specified Non-shareable instructions is executed at EL1, the operation is broadcast within the Inner Shareable shareability domain. The specified Inner-shareable instructions are not affected by this control. |
| `0b1` | `0b0` | The specified Non-shareable instructions are not affected by this control. When one of the specified Inner-shareable instructions is executed at EL1, the operation affects only the PE on which the instruction was executed. |
| `0b1` | `0b1` | The specified Non-shareable instructions are not affected by this control. When one of the specified Inner-shareable instructions is executed at EL1, the operation is broadcast only to PEs which would share TLB entries with the current PE if CnP were 1. |

Regardless of the value of [HCRX_EL2](AArch64-hcrx_el2.md).FNB, if HCR_EL2.TGE is 1, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.FB == '1'.

#### Otherwise

Force broadcast. Causes the following Non-shareable invalidate instructions to be broadcast within the Inner Shareable domain when executed from EL1:

- In AArch32 state: [BPIALL](AArch32-bpiall.md), [TLBIALL](AArch32-tlbiall.md), [TLBIMVA](AArch32-tlbimva.md), [TLBIASID](AArch32-tlbiasid.md), [DTLBIALL](AArch32-dtlbiall.md), [DTLBIMVA](AArch32-dtlbimva.md), [DTLBIASID](AArch32-dtlbiasid.md), [ITLBIALL](AArch32-itlbiall.md), [ITLBIMVA](AArch32-itlbimva.md), [ITLBIASID](AArch32-itlbiasid.md), [TLBIMVAA](AArch32-tlbimvaa.md), [ICIALLU](AArch32-iciallu.md), [TLBIMVAL](AArch32-tlbimval.md), and [TLBIMVAAL](AArch32-tlbimvaal.md).
- In AArch64 state:
  - All `TLBI` instructions that are executable at EL1 and do not specify IS or OS.
  - All `TLBIP` instructions that are executable at EL1 and do not specify IS or OS.
  - `IC IALLU`.

For more information, see 'A64 System instructions for TLB maintenance'.

| FB | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not affected by this control. |
| 0b1 | When one of the specified Non-shareable instructions is executed at EL1, the operation is broadcast within the Inner Shareable shareability domain. |

When HCR_EL2.TGE is 1, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.FB == '1'.

#### VSE, bit [8]

Virtual SError exception.

| VSE | Meaning |
| --- | --- |
| 0b0 | This mechanism is not making a virtual SError exception pending. |
| 0b1 | A virtual SError exception is pending because of this mechanism. |

The virtual SError exception is enabled only when HCR_EL2.TGE is 0 and either HCR_EL2.AMO is 1 or FEAT_DoubleFault2 is implemented and the Effective value of [HCRX_EL2](AArch64-hcrx_el2.md).TMEA is 1.

When FEAT_E3DSE is implemented, virtual SError exceptions pended by this field have priority over delegated SError exceptions pended by [SCR_EL3](AArch64-scr_el3.md).DSE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.VSE == '1'.

#### VI, bit [7]

Virtual IRQ Interrupt.

| VI | Meaning |
| --- | --- |
| 0b0 | This mechanism is not making a virtual IRQ pending. |
| 0b1 | A virtual IRQ is pending because of this mechanism. |

The virtual IRQ is enabled only when the value of HCR_EL2.{TGE, IMO} is {0, 1}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.VI == '1'.

#### VF, bit [6]

Virtual FIQ Interrupt.

| VF | Meaning |
| --- | --- |
| 0b0 | This mechanism is not making a virtual FIQ pending. |
| 0b1 | A virtual FIQ is pending because of this mechanism. |

The virtual FIQ is enabled only when the value of HCR_EL2.{TGE, FMO} is {0, 1}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.VF == '1'.

#### AMO, bit [5]

Physical SError exception routing.

| AMO | Meaning |
| --- | --- |
| 0b0 | When executing at Exception levels below EL3 and the Effective value of HCR_EL2.TGE is 0:<br>• The routing of physical SError exceptions is unaffected by this mechanism.<br>• If FEAT_E3DSE is implemented, then delegated SError exceptions enabled by [SCR_EL3](AArch64-scr_el3.md).DSE are not taken to EL2.<br>• Virtual SError exceptions are not enabled by this mechanism. |
| 0b1 | When executing at Exception levels below EL3, EL2 is enabled in the current Security state, and the Effective value of HCR_EL2.TGE is 0:<br>• Physical SError exceptions are taken to EL2, unless they are routed to EL3.<br>• If FEAT_E3DSE is implemented, then delegated SError exceptions enabled by [SCR_EL3](AArch64-scr_el3.md).DSE are taken to EL2.<br>• Virtual SError exceptions are enabled. |

When executing at EL3, the value of HCR_EL2.AMO has no impact on the behavior of the PE.

When executing at Exception levels below EL3, and EL2 is not enabled in the current Security state, the Effective value of HCR_EL2.AMO is 0.

When the Effective value of HCR_EL2.TGE is 1, regardless of the value of the AMO bit, all of the following are true:

- Physical SError exceptions target EL2 unless they are routed to EL3.
- If FEAT_E3DSE is implemented, delegated SError exceptions target EL2.
- Virtual SError exceptions are disabled.

When executing at EL2 and the Effective value of HCR_EL2.{E2H, TGE} is {1, 0}, it is **IMPLEMENTATION DEFINED** whether the Effective value of HCR_EL2.AMO is 1 or the value programmed.

For more information, see 'Asynchronous exception routing'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.AMO == '1'.

#### IMO, bit [4]

Physical IRQ Routing.

| IMO | Meaning |
| --- | --- |
| 0b0 | When executing at Exception levels below EL3 and the Effective value of HCR_EL2.TGE is 0:<br>• Physical IRQ interrupts are not taken to EL2.<br>• Virtual IRQ interrupts are disabled. |
| 0b1 | When executing at Exception levels below EL3, EL2 is enabled in the current Security state, and the Effective value of HCR_EL2.TGE is 0:<br>• Physical IRQ exceptions are taken to EL2, unless they are routed to EL3.<br>• Virtual IRQ interrupts are enabled. |

When executing at EL3, the Effective value of HCR_EL2.IMO has no impact on the behavior of the PE.

When executing at Exception levels below EL3, and EL2 is not enabled in the current Security state, the Effective value of HCR_EL2.IMO is 0.

When the Effective value of HCR_EL2.TGE is 1, regardless of the value of the IMO bit, all of the following are true:

- Physical IRQ Interrupts target EL2 unless they are routed to EL3.
- Virtual IRQ interrupts are disabled.

When executing at EL2 and the Effective value of HCR_EL2.{E2H, TGE} is {1, 0}, it is **IMPLEMENTATION DEFINED** whether the Effective value of HCR_EL2.IMO is 1 or the value programmed.

For more information, see 'Asynchronous exception routing'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.IMO == '1'.

#### FMO, bit [3]

Physical FIQ Routing.

| FMO | Meaning |
| --- | --- |
| 0b0 | When executing at Exception levels below EL3 and the Effective value of HCR_EL2.TGE is 0:<br>• Physical FIQ interrupts are not taken to EL2.<br>• Virtual FIQ interrupts are disabled. |
| 0b1 | When executing at Exception levels below EL3, EL2 is enabled in the current Security state, and the Effective value of HCR_EL2.TGE is 0:<br>• Physical FIQ exceptions are taken to EL2, unless they are routed to EL3.<br>• Virtual FIQ interrupts are enabled. |

When executing at EL3, the Effective value of HCR_EL2.FMO has no impact on the behavior of the PE.

When executing at Exception levels below EL3, and EL2 is not enabled in the current Security state, the Effective value of HCR_EL2.FMO is 0.

When the Effective value of HCR_EL2.TGE is 1, regardless of the value of the FMO bit, all of the following are true:

- Physical FIQ Interrupts target EL2 unless they are routed to EL3.
- Virtual FIQ interrupts are disabled.

When executing at EL2 and the Effective value of HCR_EL2.{E2H, TGE} is {1, 0}, it is **IMPLEMENTATION DEFINED** whether the Effective value of HCR_EL2.FMO is 1 or the value programmed.

For more information, see 'Asynchronous exception routing'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.FMO == '1'.

#### PTW, bit [2] when ID_AA64MMFR2_EL1.HCRMAC == '1111'

Protected Table Walk. In the EL1&0 translation regime, a translation table access made as part of a stage 1 translation table walk is subject to a stage 2 translation. The combining of the memory type attributes from the two stages of translation means the access might be made to a type of Device memory. If this occurs, then the value of this bit determines the behavior:

| PTW | Meaning |
| --- | --- |
| 0b1 | The memory access generates a stage 2 Permission fault. |

This field is **RES1**.

#### Otherwise

Protected Table Walk. In the EL1&0 translation regime, a translation table access made as part of a stage 1 translation table walk is subject to a stage 2 translation. The combining of the memory type attributes from the two stages of translation means the access might be made to a type of Device memory. If this occurs, then the value of this bit determines the behavior:

| PTW | Meaning |
| --- | --- |
| 0b0 | The translation table walk occurs as if it is to Normal Non-cacheable memory. This means it can be made speculatively. |
| 0b1 | The memory access generates a stage 2 Permission fault. |

This bit is permitted to be cached in a TLB.

When HCR_EL2.TGE is 1, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.PTW == '1'.

#### SWIO, bit [1]

Set/Way Invalidation Override. Causes EL1 execution of the data cache invalidate by set/way instructions to perform a data cache clean and invalidate by set/way:

| SWIO | Meaning |
| --- | --- |
| 0b0 | This control has no effect on the operation of data cache invalidate by set/way instructions. |
| 0b1 | Data cache invalidate by set/way instructions perform a data cache clean and invalidate by set/way. |

When the value of this bit is 1:

AArch32: [DCISW](AArch32-dcisw.md) performs the same invalidation as a [DCCISW](AArch32-dccisw.md) instruction.

AArch64: [DC ISW](AArch64-dc-isw.md) performs the same invalidation as a [DC CISW](AArch64-dc-cisw.md) instruction.

This bit can be implemented as **RES1**.

When HCR_EL2.TGE is 1, the PE ignores the value of this field for all purposes other than a direct read of this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.SWIO == '1'.

#### VM, bit [0]

Virtualization enable. Enables stage 2 address translation for the EL1&0 translation regime, when EL2 is enabled in the current Security state.

| VM | Meaning |
| --- | --- |
| 0b0 | EL1&0 stage 2 address translation disabled. |
| 0b1 | EL1&0 stage 2 address translation enabled. |

When the value of this bit is 1, data cache invalidate instructions executed at EL1 perform a data cache clean and invalidate. For the invalidate by set/way instruction this behavior applies regardless of the value of the HCR_EL2.SWIO bit.

This bit is permitted to be cached in a TLB.

When the Effective value of HCR_EL2.{E2H, TGE} is {1, 1}, the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL2 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - HCRMASK_EL2.VM == '1'.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HCR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' then
        X{64}(t) = NVHCR_EL2();
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x078);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = HCR_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = HCR_EL2();
end;
```

```asm
MSR HCR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' then
        NVHCR_EL2() = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x078) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    HCR_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    HCR_EL2() = X{64}(t);
end;
```
