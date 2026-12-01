# HCRXMASK_EL2 — Extended Hypervisor Configuration Masking Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hcrxmask_el2.html)

Mask register to prevent updates of fields in HCRX_EL2 on direct writes to HCRX_EL2.

### Configuration

This register is present only when FEAT_SRMASK2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HCRXMASK_EL2 are **UNDEFINED**.

### Attributes

HCRXMASK_EL2 is a 64-bit register.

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

Mask bit for FNB.

| FNB | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).FNB is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).FNB is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VTLBIDOSEn, bit [35] when FEAT_TLBID is implemented

Mask bit for VTLBIDOSEn.

| VTLBIDOSEn | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).VTLBIDOSEn is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).VTLBIDOSEn is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NVnTTLBOS, bit [34] when FEAT_NV3 is implemented

Mask bit for NVnTTLBOS.

| NVnTTLBOS | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLBOS is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLBOS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NVnTTLBIS, bit [33] when FEAT_NV3 is implemented

Mask bit for NVnTTLBIS.

| NVnTTLBIS | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLBIS is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLBIS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NVnTTLB, bit [32] when FEAT_NV3 is implemented

Mask bit for NVnTTLB.

| NVnTTLB | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLB is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLB is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FDIT, bit [31] when FEAT_FDIT is implemented

Mask bit for FDIT.

| FDIT | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).FDIT is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).FDIT is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [30:28]

Reserved, **RES0**.

#### NVTGE, bit [27] when FEAT_NV3 is implemented

Mask bit for NVTGE.

| NVTGE | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).NVTGE is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).NVTGE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SRMASKEn, bit [26] when FEAT_SRMASK is implemented

Mask bit for SRMASKEn.

| SRMASKEn | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).SRMASKEn is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).SRMASKEn is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VTLBIDEn, bit [25] when FEAT_TLBID is implemented

Mask bit for VTLBIDEn.

| VTLBIDEn | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).VTLBIDEn is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).VTLBIDEn is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PACMEn, bit [24] when FEAT_PAuth_LR is implemented

Mask bit for PACMEn.

| PACMEn | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).PACMEn is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).PACMEn is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnFPM, bit [23] when FEAT_FPMR is implemented

Mask bit for EnFPM.

| EnFPM | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).EnFPM is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).EnFPM is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### GCSEn, bit [22] when FEAT_GCS is implemented

Mask bit for GCSEn.

| GCSEn | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).GCSEn is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).GCSEn is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnIDCP128, bit [21] when FEAT_SYSREG128 is implemented

Mask bit for EnIDCP128.

| EnIDCP128 | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).EnIDCP128 is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).EnIDCP128 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnSDERR, bit [20] when FEAT_ADERR is implemented

Mask bit for EnSDERR.

| EnSDERR | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TMEA, bit [19] when FEAT_DoubleFault2 is implemented

Mask bit for TMEA.

| TMEA | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).TMEA is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).TMEA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnSNERR, bit [18] when FEAT_ANERR is implemented

Mask bit for EnSNERR.

| EnSNERR | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### D128En, bit [17] when FEAT_D128 is implemented

Mask bit for D128En.

| D128En | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).D128En is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).D128En is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PTTWI, bit [16] when FEAT_THE is implemented

Mask bit for PTTWI.

| PTTWI | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).PTTWI is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).PTTWI is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SCTLR2En, bit [15] when FEAT_SCTLR2 is implemented

Mask bit for SCTLR2En.

| SCTLR2En | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).SCTLR2En is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).SCTLR2En is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TCR2En, bit [14] when FEAT_TCR2 is implemented

Mask bit for TCR2En.

| TCR2En | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).TCR2En is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).TCR2En is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [13:12]

Reserved, **RES0**.

#### MSCEn, bit [11] when FEAT_MOPS is implemented

Mask bit for MSCEn.

| MSCEn | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).MSCEn is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).MSCEn is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### MCE2, bit [10] when FEAT_MOPS is implemented

Mask bit for MCE2.

| MCE2 | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).MCE2 is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).MCE2 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CMOW, bit [9] when FEAT_CMOW is implemented

Mask bit for CMOW.

| CMOW | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).CMOW is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).CMOW is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VFNMI, bit [8] when FEAT_NMI is implemented

Mask bit for VFNMI.

| VFNMI | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).VFNMI is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).VFNMI is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VINMI, bit [7] when FEAT_NMI is implemented

Mask bit for VINMI.

| VINMI | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).VINMI is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).VINMI is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TALLINT, bit [6] when FEAT_NMI is implemented

Mask bit for TALLINT.

| TALLINT | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).TALLINT is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).TALLINT is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SMPME, bit [5] when FEAT_SME is implemented

Mask bit for SMPME.

| SMPME | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).SMPME is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).SMPME is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FGTnXS, bit [4] when FEAT_XS is implemented

Mask bit for FGTnXS.

| FGTnXS | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FnXS, bit [3] when FEAT_XS is implemented

Mask bit for FnXS.

| FnXS | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).FnXS is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).FnXS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnASR, bit [2] when FEAT_LS64_V is implemented

Mask bit for EnASR.

| EnASR | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).EnASR is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).EnASR is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnALS, bit [1] when FEAT_LS64 is implemented

Mask bit for EnALS.

| EnALS | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).EnALS is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).EnALS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnAS0, bit [0] when FEAT_LS64_ACCDATA is implemented

Mask bit for EnAS0.

| EnAS0 | Meaning |
| --- | --- |
| 0b0 | [HCRX_EL2](AArch64-hcrx_el2.md).EnAS0 is writable. |
| 0b1 | [HCRX_EL2](AArch64-hcrx_el2.md).EnAS0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HCRXMASK_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0101, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().SRMASK2En == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCRX_EL2_NVTGE() == '1' && (!HaveEL(EL3) || SCR2_EL3().SRMASK2En == '1') then
        X{64}(t) = NVHCRXMASK_EL2();
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().SRMASK2En == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = HCRXMASK_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HCRXMASK_EL2();
end;
```

```asm
MSR HCRXMASK_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0101, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().SRMASK2En == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCRX_EL2_NVTGE() == '1' && (!HaveEL(EL3) || SCR2_EL3().SRMASK2En == '1') then
        if !IsZero(NVHCRXMASK_EL2()) then
            Undefined();
        else
            NVHCRXMASK_EL2() = X{64}(t);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_SCR2) && SCR2_EL3().SRMASK2En == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif !IsZero(HCRXMASK_EL2()) then
        Undefined();
    else
        HCRXMASK_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HCRXMASK_EL2() = X{64}(t);
end;
```
