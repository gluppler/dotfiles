# BPIALLIS — Branch Predictor Invalidate All, Inner Shareable

[Archive index](../README.md) · [AArch32 system instructions](AArch32-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-bpiallis.html)

Invalidate all entries from branch predictors Inner Shareable.

### Configuration

This instruction is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to BPIALLIS are **UNDEFINED**.

In an implementation where the branch predictors are architecturally invisible, this instruction can execute as a NOP.

### Attributes

BPIALLIS is a 32-bit System instruction.

## Field descriptions

This instruction has no applicable fields.

The value in the register specified by \<Rt\> is ignored.

## Executing BPIALLIS

The PE ignores the value of \<Rt\>. Software does not have to write a value to this register before issuing this instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0111, CRm = 0b0001, opc2 = 0b110)`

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
        BPIALLIS();
    end;
elsif PSTATE.EL == EL2 then
    BPIALLIS();
elsif PSTATE.EL == EL3 then
    BPIALLIS();
end;
```
