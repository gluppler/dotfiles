# JMCR — Jazelle Main Configuration Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-jmcr.html)

A Jazelle register, which provides control of the Jazelle extension.

### Configuration

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to JMCR are **UNDEFINED**.

### Attributes

JMCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RAZ/WI |

#### Bits [31:0]

Reserved, RAZ/WI.

## Access Instructions

For accesses from EL0 it is **IMPLEMENTATION DEFINED** whether the register is RW or **UNDEFINED**.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b111, CRn = 0b0010, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if ImpDefBool("JMCR UNDEFINED at EL0") then
        Undefined();
    else
        R(t) = JMCR();
    end;
elsif PSTATE.EL == EL1 then
    R(t) = JMCR();
elsif PSTATE.EL == EL2 then
    R(t) = JMCR();
elsif PSTATE.EL == EL3 then
    R(t) = JMCR();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b111, CRn = 0b0010, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if ImpDefBool("JMCR UNDEFINED at EL0") then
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
