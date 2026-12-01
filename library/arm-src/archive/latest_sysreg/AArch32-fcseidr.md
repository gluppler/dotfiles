# FCSEIDR — FCSE Process ID register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-fcseidr.html)

Identifies whether the Fast Context Switch Extension (FCSE) is implemented.

From Armv8.0, the FCSE is not implemented, so this register is RAZ/WI. Software can access this register to determine that the implementation does not include the FCSE.

### Configuration

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to FCSEIDR are **UNDEFINED**.

### Attributes

FCSEIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RAZ/WI |

#### Bits [31:0]

Reserved, RAZ/WI.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1101, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T13 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T13 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = FCSEIDR();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = FCSEIDR();
elsif PSTATE.EL == EL3 then
    R(t) = FCSEIDR();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1101, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T13 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T13 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        FCSEIDR() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    FCSEIDR() = R(t);
elsif PSTATE.EL == EL3 then
    FCSEIDR() = R(t);
end;
```
