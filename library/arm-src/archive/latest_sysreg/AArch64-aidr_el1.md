# AIDR_EL1 — Auxiliary ID Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-aidr_el1.html)

Provides **IMPLEMENTATION DEFINED** identification information.

The value of this register must be interpreted in conjunction with the value of [MIDR_EL1](AArch64-midr_el1.md).

### Configuration

AArch64 System register AIDR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [AIDR[31:0]](AArch32-aidr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to AIDR_EL1 are **UNDEFINED**.

### Attributes

AIDR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, AIDR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b001, CRn = 0b0000, CRm = 0b0000, op2 = 0b111)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    UnimplementedIDRegister();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_IDST) then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TID1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().AIDR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = AIDR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = AIDR_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = AIDR_EL1();
end;
```
