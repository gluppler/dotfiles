# NVHCRX_EL2 — Nested Virtual Extended Hypervisor Configuration Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-nvhcrx_el2.html)

Provides storage for a virtual view of [HCRX_EL2](AArch64-hcrx_el2.md) under nested virtualization.

### Configuration

This register is present only when FEAT_NV3 is implemented, FEAT_SRMASK2 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to NVHCRX_EL2 are **UNDEFINED**.

### Attributes

NVHCRX_EL2 is a 64-bit register.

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

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).FNB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.FNB == '1'.

#### Otherwise

Reserved, **RES0**.

#### VTLBIDOSEn, bit [35] when FEAT_TLBID is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).VTLBIDOSEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.VTLBIDOSEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### NVnTTLBOS, bit [34] when FEAT_NV3 is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLBOS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.NVnTTLBOS == '1'.

#### Otherwise

Reserved, **RES0**.

#### NVnTTLBIS, bit [33] when FEAT_NV3 is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLBIS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.NVnTTLBIS == '1'.

#### Otherwise

Reserved, **RES0**.

#### NVnTTLB, bit [32] when FEAT_NV3 is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).NVnTTLB under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.NVnTTLB == '1'.

#### Otherwise

Reserved, **RES0**.

#### FDIT, bit [31] when FEAT_FDIT is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).FDIT under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.FDIT == '1'.

#### Otherwise

Reserved, **RES0**.

#### Bits [30:28]

Reserved, **RES0**.

#### NVTGE, bit [27] when FEAT_NV3 is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).NVTGE under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.NVTGE == '1'.

#### Otherwise

Reserved, **RES0**.

#### SRMASKEn, bit [26] when FEAT_SRMASK is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).SRMASKEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.SRMASKEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### VTLBIDEn, bit [25] when FEAT_TLBID is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).VTLBIDEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.VTLBIDEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### PACMEn, bit [24] when FEAT_PAuth_LR is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).PACMEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.PACMEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnFPM, bit [23] when FEAT_FPMR is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).EnFPM under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.EnFPM == '1'.

#### Otherwise

Reserved, **RES0**.

#### GCSEn, bit [22] when FEAT_GCS is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).GCSEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.GCSEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnIDCP128, bit [21] when FEAT_SYSREG128 is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).EnIDCP128 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.EnIDCP128 == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnSDERR, bit [20] when FEAT_ADERR is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.EnSDERR == '1'.

#### Otherwise

Reserved, **RES0**.

#### TMEA, bit [19] when FEAT_DoubleFault2 is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).TMEA under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.TMEA == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnSNERR, bit [18] when FEAT_ANERR is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.EnSNERR == '1'.

#### Otherwise

Reserved, **RES0**.

#### D128En, bit [17] when FEAT_D128 is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).D128En under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.D128En == '1'.

#### Otherwise

Reserved, **RES0**.

#### PTTWI, bit [16] when FEAT_THE is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).PTTWI under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.PTTWI == '1'.

#### Otherwise

Reserved, **RES0**.

#### SCTLR2En, bit [15] when FEAT_SCTLR2 is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).SCTLR2En under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.SCTLR2En == '1'.

#### Otherwise

Reserved, **RES0**.

#### TCR2En, bit [14] when FEAT_TCR2 is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).TCR2En under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.TCR2En == '1'.

#### Otherwise

Reserved, **RES0**.

#### Bits [13:12]

Reserved, **RES0**.

#### MSCEn, bit [11] when FEAT_MOPS is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).MSCEn under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.MSCEn == '1'.

#### Otherwise

Reserved, **RES0**.

#### MCE2, bit [10] when FEAT_MOPS is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).MCE2 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.MCE2 == '1'.

#### Otherwise

Reserved, **RES0**.

#### CMOW, bit [9] when FEAT_CMOW is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).CMOW under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.CMOW == '1'.

#### Otherwise

Reserved, **RES0**.

#### VFNMI, bit [8] when FEAT_NMI is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).VFNMI under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.VFNMI == '1'.

#### Otherwise

Reserved, **RES0**.

#### VINMI, bit [7] when FEAT_NMI is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).VINMI under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.VINMI == '1'.

#### Otherwise

Reserved, **RES0**.

#### TALLINT, bit [6] when FEAT_NMI is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).TALLINT under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.TALLINT == '1'.

#### Otherwise

Reserved, **RES0**.

#### SMPME, bit [5] when FEAT_SME is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).SMPME under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.SMPME == '1'.

#### Otherwise

Reserved, **RES0**.

#### FGTnXS, bit [4] when FEAT_XS is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).FGTnXS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.FGTnXS == '1'.

#### Otherwise

Reserved, **RES0**.

#### FnXS, bit [3] when FEAT_XS is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).FnXS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.FnXS == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnASR, bit [2] when FEAT_LS64_V is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).EnASR under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.EnASR == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnALS, bit [1] when FEAT_LS64 is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).EnALS under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.EnALS == '1'.

#### Otherwise

Reserved, **RES0**.

#### EnAS0, bit [0] when FEAT_LS64_ACCDATA is implemented

Storage for the virtual view of [HCRX_EL2](AArch64-hcrx_el2.md).EnAS0 under nested virtualization.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - FEAT_SRMASK2 is implemented.
  - EL1 is the current Exception level.
  - EL3 is not implemented or SCR2_EL3.SRMASK2En == '1'.
  - NVHCRXMASK_EL2.EnAS0 == '1'.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, NVHCRX_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0101, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_SRMASK2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().SRMASK2En == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' then
        X{64}(t) = NVMem(0x0A0);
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
        X{64}(t) = NVHCRX_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = NVHCRX_EL2();
end;
```

```asm
MSR NVHCRX_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0101, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_NV3) && IsFeatureImplemented(FEAT_SRMASK2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR2_EL3().SRMASK2En == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' then
        NVMem(0x0A0) = X{64}(t);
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
        NVHCRX_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    NVHCRX_EL2() = X{64}(t);
end;
```
