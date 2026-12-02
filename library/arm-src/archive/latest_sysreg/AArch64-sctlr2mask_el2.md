# SCTLR2MASK_EL2 — Extended System Control Masking Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-sctlr2mask_el2.html)

Mask register to prevent updates of fields in [SCTLR2_EL2](AArch64-sctlr2_el2.md) on writes.

### Configuration

This register is present only when FEAT_SRMASK is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SCTLR2MASK_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

SCTLR2MASK_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:30]` | RES0 |
| `[29]` | EnCF0 |
| `[28]` | RES0 |
| `[27]` | GM0 |
| `[26]` | TLBOSNIS |
| `[25]` | FDIT |
| `[24]` | BTD |
| `[23]` | BTD0 |
| `[22]` | EnIA2 |
| `[21]` | EnIB2 |
| `[20]` | EnDA2 |
| `[19]` | EnDB2 |
| `[18:13]` | RES0 |
| `[12]` | CPTM0 |
| `[11]` | CPTM |
| `[10]` | CPTA0 |
| `[9]` | CPTA |
| `[8]` | EnPACM0 |
| `[7]` | EnPACM |
| `[6]` | EnIDCP128 |
| `[5]` | EASE |
| `[4]` | EnANERR |
| `[3]` | EnADERR |
| `[2]` | NMEA |
| `[1]` | EMEC |
| `[0]` | RES0 |

#### Bits [63:30]

Reserved, **RES0**.

#### EnCF0, bit [29] when FEAT_CFLT is implemented

Mask bit for EnCF0.

| EnCF0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnCF0 is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnCF0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [28]

Reserved, **RES0**.

#### GM0, bit [27] when FEAT_MTE_GM0 is implemented

Mask bit for GM0.

| GM0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).GM0 is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).GM0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLBOSNIS, bit [26] when FEAT_TLBID is implemented

Mask bit for TLBOSNIS.

| TLBOSNIS | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).TLBOSNIS is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).TLBOSNIS is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FDIT, bit [25] when FEAT_FDIT is implemented

Mask bit for FDIT.

| FDIT | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).FDIT is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).FDIT is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### BTD, bit [24] when FEAT_PAuth_EnhCtl is implemented

Mask bit for BTD.

| BTD | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).BTD is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).BTD is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### BTD0, bit [23] when FEAT_PAuth_EnhCtl is implemented

Mask bit for BTD0.

| BTD0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).BTD0 is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).BTD0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnIA2, bit [22] when FEAT_PAuth_EnhCtl is implemented

Mask bit for EnIA2.

| EnIA2 | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnIA2 is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnIA2 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnIB2, bit [21] when FEAT_PAuth_EnhCtl is implemented

Mask bit for EnIB2.

| EnIB2 | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnIB2 is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnIB2 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnDA2, bit [20] when FEAT_PAuth_EnhCtl is implemented

Mask bit for EnDA2.

| EnDA2 | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnDA2 is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnDA2 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnDB2, bit [19] when FEAT_PAuth_EnhCtl is implemented

Mask bit for EnDB2.

| EnDB2 | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnDB2 is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnDB2 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [18:13]

Reserved, **RES0**.

#### CPTM0, bit [12] when FEAT_CPA2 is implemented

Mask bit for CPTM0.

| CPTM0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).CPTM0 is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).CPTM0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CPTM, bit [11] when FEAT_CPA2 is implemented

Mask bit for CPTM.

| CPTM | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).CPTM is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).CPTM is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CPTA0, bit [10] when FEAT_CPA2 is implemented

Mask bit for CPTA0.

| CPTA0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).CPTA0 is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).CPTA0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CPTA, bit [9] when FEAT_CPA2 is implemented

Mask bit for CPTA.

| CPTA | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).CPTA is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).CPTA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnPACM0, bit [8] when FEAT_PAuth_LR is implemented

Mask bit for EnPACM0.

| EnPACM0 | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnPACM0 is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnPACM0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnPACM, bit [7] when FEAT_PAuth_LR is implemented

Mask bit for EnPACM.

| EnPACM | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnPACM is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnPACM is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnIDCP128, bit [6] when FEAT_SYSREG128 is implemented

Mask bit for EnIDCP128.

| EnIDCP128 | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnIDCP128 is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnIDCP128 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EASE, bit [5] when FEAT_DoubleFault2 is implemented

Mask bit for EASE.

| EASE | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EASE is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EASE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnANERR, bit [4] when FEAT_ANERR is implemented

Mask bit for EnANERR.

| EnANERR | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnANERR is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnANERR is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EnADERR, bit [3] when FEAT_ADERR is implemented

Mask bit for EnADERR.

| EnADERR | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnADERR is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EnADERR is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NMEA, bit [2] when FEAT_DoubleFault2 is implemented

Mask bit for NMEA.

| NMEA | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).NMEA is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).NMEA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EMEC, bit [1] when FEAT_MEC is implemented

Mask bit for EMEC.

| EMEC | Meaning |
| --- | --- |
| 0b0 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EMEC is writable. |
| 0b1 | [SCTLR2_EL2](AArch64-sctlr2_el2.md).EMEC is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [0]

Reserved, **RES0**.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name SCTLR2MASK_EL2 or SCTLR2MASK_EL1 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SCTLR2MASK_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0100, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = SCTLR2MASK_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = SCTLR2MASK_EL2();
end;
```

```asm
MSR SCTLR2MASK_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0100, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif !IsZero(SCTLR2MASK_EL2()) then
        Undefined();
    else
        SCTLR2MASK_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    SCTLR2MASK_EL2() = X{64}(t);
end;
```

```asm
MRS <Xt>, SCTLR2MASK_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0100, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGRTR2_EL2().nSCTLR2MASK_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().SRMASKEn == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x328);
    else
        X{64}(t) = SCTLR2MASK_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = SCTLR2MASK_EL2();
    else
        X{64}(t) = SCTLR2MASK_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = SCTLR2MASK_EL1();
end;
```

```asm
MSR SCTLR2MASK_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0100, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGWTR2_EL2().nSCTLR2MASK_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().SRMASKEn == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x328) = X{64}(t);
    elsif !IsZero(SCTLR2MASK_EL1()) then
        Undefined();
    else
        SCTLR2MASK_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        if !IsZero(SCTLR2MASK_EL2()) then
            Undefined();
        else
            SCTLR2MASK_EL2() = X{64}(t);
        end;
    else
        SCTLR2MASK_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    SCTLR2MASK_EL1() = X{64}(t);
end;
```
