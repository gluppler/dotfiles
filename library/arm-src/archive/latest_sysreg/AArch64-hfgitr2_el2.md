# HFGITR2_EL2 — Hypervisor Fine-Grained Instruction Trap Register 2

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hfgitr2_el2.html)

Provides instruction trap controls.

### Configuration

This register is present only when FEAT_FGT2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HFGITR2_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

HFGITR2_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:15]` | RES0 |
| `[14]` | DCGBVA |
| `[13:2]` | RES0 |
| `[1]` | nDCCIVAPS |
| `[0]` | TSBCSYNC |

#### Bits [63:15]

Reserved, **RES0**.

#### DCGBVA, bit [14] when FEAT_MTETC is implemented

Trap execution of any of the following AArch64 instructions at EL1 and EL0 to EL2:

- [DC GBVA](AArch64-dc-gbva.md).
- [DC ZGBVA](AArch64-dc-zgbva.md).

| DCGBVA | Meaning |
| --- | --- |
| 0b0 | Execution of the specified instructions is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then execution at EL1 and EL0 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [13:2]

Reserved, **RES0**.

#### nDCCIVAPS, bit [1] when FEAT_PoPS is implemented

Trap execution of any of the following AArch64 instructions at EL1 to EL2:

- [DC CIVAPS](AArch64-dc-civaps.md).
- [DC CIGDVAPS](AArch64-dc-cigdvaps.md), if FEAT_MTE2 is implemented.

If the Point of Physical Storage is before any level of data cache, it is **IMPLEMENTATION DEFINED** whether the execution of the affected instruction is trapped when the value of this control is 1.

| nDCCIVAPS | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then execution at EL1 using AArch64 of any of the specified instructions is trapped to EL2 and reported with EC syndrome value `0x18`, unless the instruction generates a higher priority exception. |
| 0b1 | Execution of the specified instructions is not trapped by this mechanism. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TSBCSYNC, bit [0] when FEAT_TRBEv1p1 is implemented

Trap execution of TSB CSYNC at EL1 and EL0 using AArch64 to EL2.

| TSBCSYNC | Meaning |
| --- | --- |
| 0b0 | Execution of TSB CSYNC is not trapped by this mechanism. |
| 0b1 | If EL2 is implemented and enabled in the current Security state, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, then execution of TSB CSYNC at EL1 and EL0 using AArch64 is trapped to EL2 and reported with EC syndrome value `0x0A`, unless the instruction generates a higher priority exception. |

This field is ignored by the PE and treated as zero when all of the following are true:

- EL3 is implemented.
- [SCR_EL3](AArch64-scr_el3.md).FGTEn2 == 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HFGITR2_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0001, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_FGT2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x310);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().FGTEn2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = HFGITR2_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HFGITR2_EL2();
end;
```

```asm
MSR HFGITR2_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0011, CRm = 0b0001, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_FGT2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().FGTEn2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x310) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().FGTEn2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        HFGITR2_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HFGITR2_EL2() = X{64}(t);
end;
```
