# AFSR0_EL1 — Auxiliary Fault Status Register 0 (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-afsr0_el1.html)

Provides additional **IMPLEMENTATION DEFINED** fault status information for exceptions taken to EL1.

### Configuration

AArch64 System register AFSR0_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ADFSR[31:0]](AArch32-adfsr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to AFSR0_EL1 are **UNDEFINED**.

### Attributes

AFSR0_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name AFSR0_EL1 or AFSR0_EL12 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AFSR0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0101, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TRVM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().AFSR0_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x128);
    else
        X{64}(t) = AFSR0_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        X{64}(t) = AFSR0_EL2();
    else
        X{64}(t) = AFSR0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = AFSR0_EL1();
end;
```

```asm
MSR AFSR0_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0101, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TVM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().AFSR0_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x128) = X{64}(t);
    else
        AFSR0_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        AFSR0_EL2() = X{64}(t);
    else
        AFSR0_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    AFSR0_EL1() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, AFSR0_EL12
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b0101, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        X{64}(t) = NVMem(0x128);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        X{64}(t) = AFSR0_EL1();
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        X{64}(t) = AFSR0_EL1();
    else
        Undefined();
    end;
end;
```

#### When FEAT_VHE is implemented

```asm
MSR AFSR0_EL12, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b0101, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        NVMem(0x128) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        AFSR0_EL1() = X{64}(t);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        AFSR0_EL1() = X{64}(t);
    else
        Undefined();
    end;
end;
```
