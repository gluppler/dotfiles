# CPTRMASK_EL2 — Architectural Feature Trap Masking Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-cptrmask_el2.html)

Mask register to prevent updates of fields in [CPTR_EL2](AArch64-cptr_el2.md) on writes.

### Configuration

This register is present only when FEAT_SRMASK is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to CPTRMASK_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

CPTRMASK_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | TCPAC |
| `[30]` | TAM |
| `[29]` | E0POE |
| `[28]` | TTA |
| `[27:25]` | RES0 |
| `[24]` | SMEN |
| `[23:21]` | RES0 |
| `[20]` | FPEN |
| `[19:17]` | RES0 |
| `[16]` | ZEN |
| `[15:0]` | RES0 |

#### Bits [63:32]

Reserved, **RES0**.

#### TCPAC, bit [31]

Mask bit for TCPAC.

| TCPAC | Meaning |
| --- | --- |
| 0b0 | [CPTR_EL2](AArch64-cptr_el2.md).TCPAC is writable. |
| 0b1 | [CPTR_EL2](AArch64-cptr_el2.md).TCPAC is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### TAM, bit [30] when FEAT_AMUv1 is implemented

Mask bit for TAM.

| TAM | Meaning |
| --- | --- |
| 0b0 | [CPTR_EL2](AArch64-cptr_el2.md).TAM is writable. |
| 0b1 | [CPTR_EL2](AArch64-cptr_el2.md).TAM is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### E0POE, bit [29] when FEAT_S1POE is implemented

Mask bit for E0POE.

| E0POE | Meaning |
| --- | --- |
| 0b0 | [CPTR_EL2](AArch64-cptr_el2.md).E0POE is writable. |
| 0b1 | [CPTR_EL2](AArch64-cptr_el2.md).E0POE is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TTA, bit [28] when System register access to the trace unit registers is implemented

Mask bit for TTA.

| TTA | Meaning |
| --- | --- |
| 0b0 | [CPTR_EL2](AArch64-cptr_el2.md).TTA is writable. |
| 0b1 | [CPTR_EL2](AArch64-cptr_el2.md).TTA is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [27:25]

Reserved, **RES0**.

#### SMEN, bit [24] when FEAT_SME is implemented

Mask bit for SMEN.

| SMEN | Meaning |
| --- | --- |
| 0b0 | [CPTR_EL2](AArch64-cptr_el2.md).SMEN is writable. |
| 0b1 | [CPTR_EL2](AArch64-cptr_el2.md).SMEN is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [23:21]

Reserved, **RES0**.

#### FPEN, bit [20]

Mask bit for FPEN.

| FPEN | Meaning |
| --- | --- |
| 0b0 | [CPTR_EL2](AArch64-cptr_el2.md).FPEN is writable. |
| 0b1 | [CPTR_EL2](AArch64-cptr_el2.md).FPEN is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Bits [19:17]

Reserved, **RES0**.

#### ZEN, bit [16] when FEAT_SVE is implemented

Mask bit for ZEN.

| ZEN | Meaning |
| --- | --- |
| 0b0 | [CPTR_EL2](AArch64-cptr_el2.md).ZEN is writable. |
| 0b1 | [CPTR_EL2](AArch64-cptr_el2.md).ZEN is not writable. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [15:0]

Reserved, **RES0**.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name CPTRMASK_EL2 or CPACRMASK_EL1 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CPTRMASK_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0100, op2 = 0b010)`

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
        X{64}(t) = CPTRMASK_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = CPTRMASK_EL2();
end;
```

```asm
MSR CPTRMASK_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0100, op2 = 0b010)`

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
    elsif !IsZero(CPTRMASK_EL2()) then
        Undefined();
    else
        CPTRMASK_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    CPTRMASK_EL2() = X{64}(t);
end;
```

```asm
MRS <Xt>, CPACRMASK_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0100, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGRTR2_EL2().nCPACRMASK_EL1 == '0') then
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
        X{64}(t) = NVMem(0x320);
    else
        X{64}(t) = CPACRMASK_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = CPTRMASK_EL2();
    else
        X{64}(t) = CPACRMASK_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = CPACRMASK_EL1();
end;
```

```asm
MSR CPACRMASK_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0100, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_SRMASK) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().SRMASKEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HFGWTR2_EL2().nCPACRMASK_EL1 == '0') then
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
        NVMem(0x320) = X{64}(t);
    elsif !IsZero(CPACRMASK_EL1()) then
        Undefined();
    else
        CPACRMASK_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().SRMASKEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        if !IsZero(CPTRMASK_EL2()) then
            Undefined();
        else
            CPTRMASK_EL2() = X{64}(t);
        end;
    else
        CPACRMASK_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    CPACRMASK_EL1() = X{64}(t);
end;
```
