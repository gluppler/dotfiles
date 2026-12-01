# AIDR — Auxiliary ID Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-aidr.html)

Provides **IMPLEMENTATION DEFINED** identification information.

The value of this register must be used in conjunction with the value of [MIDR](AArch32-midr.md).

### Configuration

AArch32 System register AIDR bits [31:0] are architecturally mapped to AArch64 System register [AIDR_EL1[31:0]](AArch64-aidr_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to AIDR are **UNDEFINED**.

### Attributes

AIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b001, CRn = 0b0000, CRm = 0b0000, opc2 = 0b111)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = AIDR();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = AIDR();
elsif PSTATE.EL == EL3 then
    R(t) = AIDR();
end;
```
