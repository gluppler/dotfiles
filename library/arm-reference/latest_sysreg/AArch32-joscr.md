# JOSCR — Jazelle OS Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-joscr.html)

A Jazelle register, which provides operating system control of the Jazelle Extension.

### Configuration

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to JOSCR are **UNDEFINED**.

### Attributes

JOSCR is a 32-bit register.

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

Encoding: `(coproc = 0b1110, opc1 = 0b111, CRn = 0b0001, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if ImpDefBool("JOSCR UNDEFINED at EL0") then
        Undefined();
    else
        R(t) = JOSCR();
    end;
elsif PSTATE.EL == EL1 then
    R(t) = JOSCR();
elsif PSTATE.EL == EL2 then
    R(t) = JOSCR();
elsif PSTATE.EL == EL3 then
    R(t) = JOSCR();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b111, CRn = 0b0001, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if ImpDefBool("JOSCR UNDEFINED at EL0") then
        Undefined();
    else
        return;
    end;
elsif PSTATE.EL == EL1 then
    return;
elsif PSTATE.EL == EL2 then
    return;
elsif PSTATE.EL == EL3 then
    return;
end;
```
