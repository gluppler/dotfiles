# ACTLR_EL2 — Auxiliary Control Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-actlr_el2.html)

Provides **IMPLEMENTATION DEFINED** configuration and control options for EL2.

> Arm recommends the contents of this register are updated to apply to EL0 when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, gaining configuration and control fields from the [ACTLR_EL1](AArch64-actlr_el1.md). This avoids the need for software to manage the contents of these register when switching between a Guest OS and a Host OS.

### Configuration

AArch64 System register ACTLR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [HACTLR[31:0]](AArch32-hactlr.md).

AArch64 System register ACTLR_EL2 bits [63:32] are architecturally mapped to AArch32 System register [HACTLR2[31:0]](AArch32-hactlr2.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ACTLR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

ACTLR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

If FEAT_SRMASK is implemented, MSR to [ACTLR_EL2](AArch64-actlr_el2.md) at EL2 are masked by [ACTLRMASK_EL2](AArch64-actlrmask_el2.md).

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ACTLR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0000, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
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
    X{64}(t) = ACTLR_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = ACTLR_EL2();
end;
```

```asm
MSR ACTLR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0001, CRm = 0b0000, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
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
    ACTLR_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    ACTLR_EL2() = X{64}(t);
end;
```

#### When an implementation implements ACTLR_ELx accessor behavior

```asm
MRS <Xt>, ACTLR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0000, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TACR == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && (!HaveEL(EL3) || SCR_EL3().FGTEn2 == '1') && HFGRTR2_EL2().ACTLR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} && (!ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") || EffectiveHCR_EL2_NVx() == '111') then
        X{64}(t) = NVMem(0x118);
    else
        X{64}(t) = ACTLR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") && ELIsInHost(EL2) then
        X{64}(t) = ACTLR_EL2();
    else
        X{64}(t) = ACTLR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ACTLR_EL1();
end;
```

#### When an implementation implements ACTLR_ELx accessor behavior

```asm
MSR ACTLR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0001, CRm = 0b0000, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TACR == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && (!HaveEL(EL3) || SCR_EL3().FGTEn2 == '1') && HFGWTR2_EL2().ACTLR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} && (!ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") || EffectiveHCR_EL2_NVx() == '111') then
        NVMem(0x118) = X{64}(t);
    else
        ACTLR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if ImpDefBool("IMPLEMENTED_ACTLR_ELx accessor behavior") && ELIsInHost(EL2) then
        ACTLR_EL2() = X{64}(t);
    else
        ACTLR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    ACTLR_EL1() = X{64}(t);
end;
```
