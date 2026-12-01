# SCXTNUM_EL3 — EL3 Read/Write Software Context Number

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-scxtnum_el3.html)

Provides a number that can be used to separate out different context numbers with the EL3 exception level, for the purpose of protecting against side-channels using branch prediction and similar resources.

### Configuration

This register is present only when EL3 is implemented, (FEAT_CSV2_2 is implemented or FEAT_CSV2_1p2 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to SCXTNUM_EL3 are **UNDEFINED**.

### Attributes

SCXTNUM_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | SCXTNUM |

#### SCXTNUM, bits [63:0]

Software Context Number. A number to identify the context within the EL3 exception level.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SCXTNUM_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1101, CRm = 0b0000, op2 = 0b111)`

```asl
if !(HaveEL(EL3) && (IsFeatureImplemented(FEAT_CSV2_2) || IsFeatureImplemented(FEAT_CSV2_1p2)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = SCXTNUM_EL3();
end;
```

```asm
MSR SCXTNUM_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1101, CRm = 0b0000, op2 = 0b111)`

```asl
if !(HaveEL(EL3) && (IsFeatureImplemented(FEAT_CSV2_2) || IsFeatureImplemented(FEAT_CSV2_1p2)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    SCXTNUM_EL3() = X{64}(t);
end;
```
