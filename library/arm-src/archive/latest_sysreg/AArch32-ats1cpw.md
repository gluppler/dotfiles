# ATS1CPW — Address Translate Stage 1 Current state PL1 Write

[Archive index](../README.md) · [AArch32 system instructions](AArch32-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ats1cpw.html)

Performs stage 1 address translation as defined for PL1 and the current Security state, with permissions as if writing to the given virtual address.

### Configuration

This instruction is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ATS1CPW are **UNDEFINED**.

### Attributes

ATS1CPW is a 32-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | IA |

#### IA, bits [31:0]

Input address for translation. The resulting address can be read from the [PAR](AArch32-par.md).

This System instruction takes a VA as input. If EL2 is implemented and enabled in the current Security state, the resulting address is the IPA that is the output address of the stage 1 translation. Otherwise, the resulting address is a PA.

## Executing ATS1CPW

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0111, CRm = 0b1000, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T7 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T7 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        AArch32_AT(R(t), TranslationStage_1, EL1, ATAccess_Write);
    end;
elsif PSTATE.EL == EL2 then
    AArch32_AT(R(t), TranslationStage_1, EL1, ATAccess_Write);
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        AArch32_AT(R(t), TranslationStage_1, EL3, ATAccess_Write);
    else
        AArch32_AT(R(t), TranslationStage_1, EL1, ATAccess_Write);
    end;
end;
```
