# AT S1E2A — Address Translate Stage 1 EL2 Without Permission checks

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-at-s1e2a.html)

Performs stage 1 address translation as defined for EL2, while ignoring permissions checks from the given virtual address.

When FEAT_RME is implemented, if the Effective value of [SCR_EL3](AArch64-scr_el3.md).{NSE, NS} is a reserved value, this instruction is **UNDEFINED** at EL3.

### Configuration

This instruction is present only when FEAT_ATS1A is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to AT S1E2A are **UNDEFINED**.

### Attributes

AT S1E2A is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IA |

#### IA, bits [63:0]

Input address for translation. The resulting address can be read from the [PAR_EL1](AArch64-par_el1.md).

## Executing AT S1E2A

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
AT S1E2A, <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b100, CRn = 0b0111, CRm = 0b1001, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_ATS1A) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    AArch64_AT(X{64}(t), TranslationStage_1, EL2, ATAccess_Any);
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_RME) && EffectiveSCR_EL3_NS() == '0' && EffectiveSCR_EL3_NSE() == '1' then
        Undefined();
    elsif !EL2Enabled() then
        Undefined();
    else
        AArch64_AT(X{64}(t), TranslationStage_1, EL2, ATAccess_Any);
    end;
end;
```
