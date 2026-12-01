# JIDR — Jazelle ID Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-jidr.html)

A Jazelle register, which identified the Jazelle architecture version.

### Configuration

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to JIDR are **UNDEFINED**.

### Attributes

JIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RAZ |

#### Bits [31:0]

Reserved, RAZ.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b111, CRn = 0b0000, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if ImpDefBool("JIDR UNDEFINED at EL0") then
        Undefined();
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && EffectivelyAtEL0NotInHost() && HCR_EL2().TID0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x05);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HCR().TID0 == '1' then
        AArch32_TakeHypTrapException(0x05);
    else
        R(t) = JIDR();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x05);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID0 == '1' then
        AArch32_TakeHypTrapException(0x05);
    else
        R(t) = JIDR();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = JIDR();
elsif PSTATE.EL == EL3 then
    R(t) = JIDR();
end;
```
