# TPIDRRO_EL0 — EL0 Read-Only Software Thread ID Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tpidrro_el0.html)

Provides a location where software executing at EL1 or higher can store thread identifying information that is visible to software executing at EL0, for OS management purposes.

The PE makes no use of this register.

### Configuration

AArch64 System register TPIDRRO_EL0 bits [31:0] are architecturally mapped to AArch32 System register [TPIDRURO[31:0]](AArch32-tpidruro.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to TPIDRRO_EL0 are **UNDEFINED**.

### Attributes

TPIDRRO_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | ThreadID |

#### ThreadID, bits [63:0]

Thread ID. Thread identifying information stored by software running at this Exception level.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TPIDRRO_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b0000, op2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif EffectivelyAtEL0NotInHost() then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().TPIDRRO_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = TPIDRRO_EL0();
    end;
elsif EffectivelyAtEL0InHost() then
    X{64}(t) = TPIDRRO_EL0();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().TPIDRRO_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = TPIDRRO_EL0();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = TPIDRRO_EL0();
elsif PSTATE.EL == EL3 then
    X{64}(t) = TPIDRRO_EL0();
end;
```

```asm
MSR TPIDRRO_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1101, CRm = 0b0000, op2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().TPIDRRO_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        TPIDRRO_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    TPIDRRO_EL0() = X{64}(t);
elsif PSTATE.EL == EL3 then
    TPIDRRO_EL0() = X{64}(t);
end;
```
