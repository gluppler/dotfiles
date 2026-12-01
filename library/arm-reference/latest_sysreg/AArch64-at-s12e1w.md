# AT S12E1W — Address Translate Stages 1 and 2 EL1 Write

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-at-s12e1w.html)

Performs stage 1 and 2 address translation, with permissions as if writing to the given virtual address from EL1, or from EL2 if the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, using the following translation regime:

- When EL2 is implemented and enabled in the Security state described by the current Effective value of [SCR_EL3](AArch64-scr_el3.md).{NSE, NS}:
  - If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, the EL1&0 translation regime, accessed from EL1.
  - If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, the EL2&0 translation regime, accessed from EL2.
- Otherwise, the EL1&0 translation regime, accessed from EL1.

When FEAT_RME is implemented, if the Effective value of [SCR_EL3](AArch64-scr_el3.md).{NSE, NS} is a reserved value, this instruction is **UNDEFINED** at EL3.

### Configuration

This instruction is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to AT S12E1W are **UNDEFINED**.

### Attributes

AT S12E1W is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IA |

#### IA, bits [63:0]

Input address for translation. The resulting address can be read from the [PAR_EL1](AArch64-par_el1.md).

If the address translation instructions are targeting a translation regime that is using AArch32, and so has a VA of only 32 bits, then VA[63:32] is **RES0**.

## Executing AT S12E1W

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
AT S12E1W, <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b100, CRn = 0b0111, CRm = 0b1000, op2 = 0b101)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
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
    if ELIsInHost(EL0) || HCR_EL2().[DC,VM] == '00' then
        AArch64_AT(X{64}(t), TranslationStage_1, EL1, ATAccess_Write);
    else
        AArch64_AT(X{64}(t), TranslationStage_12, EL1, ATAccess_Write);
    end;
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_RME) && EffectiveSCR_EL3_NS() == '0' && EffectiveSCR_EL3_NSE() == '1' then
        Undefined();
    elsif !EL2Enabled() then
        AArch64_AT(X{64}(t), TranslationStage_1, EL1, ATAccess_Write);
    elsif EL2Enabled() && (ELIsInHost(EL0) || HCR_EL2().[DC,VM] == '00') then
        AArch64_AT(X{64}(t), TranslationStage_1, EL1, ATAccess_Write);
    else
        AArch64_AT(X{64}(t), TranslationStage_12, EL1, ATAccess_Write);
    end;
end;
```
