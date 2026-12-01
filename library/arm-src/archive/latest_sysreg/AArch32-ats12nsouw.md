# ATS12NSOUW — Address Translate Stages 1 and 2 Non-secure Only Unprivileged Write

[Archive index](../README.md) · [AArch32 system instructions](AArch32-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ats12nsouw.html)

Performs stage 1 and 2 address translations as defined for PL0 and the Non-secure state, with permissions as if writing to the given virtual address.

### Configuration

This instruction is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to ATS12NSOUW are **UNDEFINED**.

### Attributes

ATS12NSOUW is a 32-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | IA |

#### IA, bits [31:0]

Input address for translation. The resulting address can be read from the [PAR](AArch32-par.md).

This System instruction takes a VA as input. The resulting address is the PA that is the output address of the stage 2 translation.

## Executing ATS12NSOUW

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0111, CRm = 0b1000, opc2 = 0b111)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsCurrentSecurityState(SS_Secure) then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsCurrentSecurityState(SS_Secure) then
        AArch64_AArch32SystemAccessTrap(EL3, 0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    AArch32_AT(R(t), TranslationStage_12, EL0, ATAccess_Write);
elsif PSTATE.EL == EL3 then
    AArch32_AT(R(t), TranslationStage_12, EL0, ATAccess_Write);
end;
```
