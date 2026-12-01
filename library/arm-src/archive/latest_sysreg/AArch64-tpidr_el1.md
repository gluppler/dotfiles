# TPIDR_EL1 — EL1 Software Thread ID Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tpidr_el1.html)

Provides a location where software executing at EL1 can store thread identifying information, for OS management purposes.

The PE makes no use of this register.

### Configuration

AArch64 System register TPIDR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [TPIDRPRW[31:0]](AArch32-tpidrprw.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to TPIDR_EL1 are **UNDEFINED**.

### Attributes

TPIDR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | ThreadID |

#### ThreadID, bits [63:0]

Thread ID. Thread identifying information stored by software running at this Exception level.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TPIDR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1101, CRm = 0b0000, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().TPIDR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = TPIDR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = TPIDR_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = TPIDR_EL1();
end;
```

```asm
MSR TPIDR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1101, CRm = 0b0000, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().TPIDR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        TPIDR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    TPIDR_EL1() = X{64}(t);
elsif PSTATE.EL == EL3 then
    TPIDR_EL1() = X{64}(t);
end;
```
