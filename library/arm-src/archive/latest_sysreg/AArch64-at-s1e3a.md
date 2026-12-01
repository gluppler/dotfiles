# AT S1E3A — Address Translate Stage 1 EL3 Without Permission checks

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-at-s1e3a.html)

Performs stage 1 address translation as defined for EL3, while ignoring permissions checks from the given virtual address.

### Configuration

This instruction is present only when FEAT_ATS1A is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to AT S1E3A are **UNDEFINED**.

### Attributes

AT S1E3A is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IA |

#### IA, bits [63:0]

Input address for translation. The resulting address can be read from the [PAR_EL1](AArch64-par_el1.md).

## Executing AT S1E3A

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
AT S1E3A, <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b110, CRn = 0b0111, CRm = 0b1001, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_ATS1A) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    AArch64_AT(X{64}(t), TranslationStage_1, EL3, ATAccess_Any);
end;
```
