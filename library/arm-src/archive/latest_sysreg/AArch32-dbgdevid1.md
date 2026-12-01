# DBGDEVID1 — Debug Device ID register 1

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dbgdevid1.html)

Adds to the information given by the [DBGDIDR](AArch32-dbgdidr.md) by describing other features of the debug implementation.

### Configuration

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGDEVID1 are **UNDEFINED**.

This register is required in all implementations.

### Attributes

DBGDEVID1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:4]` | RES0 |
| `[3:0]` | PCSROffset |

#### Bits [31:4]

Reserved, **RES0**.

#### PCSROffset, bits [3:0]

This field indicates the offset applied to PC samples returned by reads of [EDPCSR](ext-edpcsr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PCSROffset | Meaning |
| --- | --- |
| 0b0000 | [EDPCSR](ext-edpcsr.md) is not implemented. |
| 0b0010 | [EDPCSR](ext-edpcsr.md) implemented. Samples have no offset applied and do not sample the instruction set state in AArch32 state. |

When FEAT_PCSRv8p2 is implemented, the only permitted value is `0b0000`.

> FEAT_PCSRv8p2 implements the PC Sample-based Profiling Extension in the Performance Monitors register space, as indicated by the value of [PMDEVID](pmu.pmdevid.md).PCSample.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0111, CRm = 0b0001, opc2 = 0b111)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x05);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
        AArch32_TakeHypTrapException(0x05);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    else
        R(t) = DBGDEVID1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    else
        R(t) = DBGDEVID1();
    end;
elsif PSTATE.EL == EL3 then
    R(t) = DBGDEVID1();
end;
```
