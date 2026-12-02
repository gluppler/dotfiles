# TCR2MASK_EL1 — Extended Translation Control Masking Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tcr2mask_el1.html)

Mask register to prevent updates of fields in [TCR2_EL1](AArch64-tcr2_el1.md) on writes to [TCR2_EL1](AArch64-tcr2_el1.md) or TCR2ALIAS_EL1.

### Configuration

This register is present only when FEAT_SRMASK is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TCR2MASK_EL1 are **UNDEFINED**.

### Attributes

TCR2MASK_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:22]` | RES0 |
| `[21]` | FNGNA1 |
| `[20]` | FNGNA0 |
| `[19]` | RES0 |
| `[18]` | FNG1 |
| `[17]` | FNG0 |
| `[16]` | A2 |
| `[15]` | DisCH1 |
| `[14]` | DisCH0 |
| `[13:12]` | RES0 |
| `[11]` | HAFT |
| `[10]` | PTTWI |
| `[9:6]` | RES0 |
| `[5]` | D128 |
| `[4]` | AIE |
| `[3]` | POE |
| `[2]` | E0POE |
| `[1]` | PIE |
| `[0]` | PnCH |

#### Bits [63:22]

Reserved, **RES0**.

#### FNGNA1, bit [21] when FEAT_THE is implemented

Mask bit for FNGNA1.

| FNGNA1 | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).FNGNA1 is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).FNGNA1 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FNGNA0, bit [20] when FEAT_THE is implemented

Mask bit for FNGNA0.

| FNGNA0 | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).FNGNA0 is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).FNGNA0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [19]

Reserved, **RES0**.

#### FNG1, bit [18] when FEAT_ASID2 is implemented

Mask bit for FNG1.

| FNG1 | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).FNG1 is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).FNG1 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FNG0, bit [17] when FEAT_ASID2 is implemented

Mask bit for FNG0.

| FNG0 | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).FNG0 is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).FNG0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### A2, bit [16] when FEAT_ASID2 is implemented

Mask bit for A2.

| A2 | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).A2 is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).A2 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DisCH1, bit [15] when FEAT_D128 is implemented

Mask bit for DisCH1.

| DisCH1 | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).DisCH1 is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).DisCH1 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DisCH0, bit [14] when FEAT_D128 is implemented

Mask bit for DisCH0.

| DisCH0 | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).DisCH0 is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).DisCH0 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [13:12]

Reserved, **RES0**.

#### HAFT, bit [11] when FEAT_HAFT is implemented

Mask bit for HAFT.

| HAFT | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).HAFT is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).HAFT is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PTTWI, bit [10] when FEAT_THE is implemented

Mask bit for PTTWI.

| PTTWI | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).PTTWI is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).PTTWI is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [9:6]

Reserved, **RES0**.

#### D128, bit [5] when FEAT_D128 is implemented

Mask bit for D128.

| D128 | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).D128 is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).D128 is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### AIE, bit [4] when FEAT_AIE is implemented

Mask bit for AIE.

| AIE | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).AIE is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).AIE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### POE, bit [3] when FEAT_S1POE is implemented

Mask bit for POE.

| POE | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).POE is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).POE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### E0POE, bit [2] when FEAT_S1POE is implemented

Mask bit for E0POE.

| E0POE | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).E0POE is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).E0POE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PIE, bit [1] when FEAT_S1PIE is implemented

Mask bit for PIE.

| PIE | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).PIE is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).PIE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PnCH, bit [0] when FEAT_THE is implemented

Mask bit for PnCH.

| PnCH | Meaning |
| --- | --- |
| 0b0 | [TCR2_EL1](AArch64-tcr2_el1.md).PnCH is writable. |
| 0b1 | [TCR2_EL1](AArch64-tcr2_el1.md).PnCH is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name TCR2MASK_EL1 or TCR2MASK_EL12 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TCR2MASK_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0010, CRm = 0b0111, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGRTR2_EL2().nTCR2MASK_EL1 == '0') then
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
        X{64}(t) = NVMem(0x338);
    else
        X{64}(t) = TCR2MASK_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = TCR2MASK_EL2();
    else
        X{64}(t) = TCR2MASK_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = TCR2MASK_EL1();
end;
```

```asm
MSR TCR2MASK_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0010, CRm = 0b0111, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGWTR2_EL2().nTCR2MASK_EL1 == '0') then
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
        NVMem(0x338) = X{64}(t);
    elsif !IsZero(TCR2MASK_EL1()) then
        Undefined();
    else
        TCR2MASK_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        if !IsZero(TCR2MASK_EL2()) then
            Undefined();
        else
            TCR2MASK_EL2() = X{64}(t);
        end;
    else
        TCR2MASK_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    TCR2MASK_EL1() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, TCR2MASK_EL12
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b0010, CRm = 0b0111, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        X{64}(t) = NVMem(0x338);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = TCR2MASK_EL1();
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        X{64}(t) = TCR2MASK_EL1();
    else
        Undefined();
    end;
end;
```

#### When FEAT_VHE is implemented

```asm
MSR TCR2MASK_EL12, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b0010, CRm = 0b0111, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        NVMem(0x338) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            TCR2MASK_EL1() = X{64}(t);
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        TCR2MASK_EL1() = X{64}(t);
    else
        Undefined();
    end;
end;
```
