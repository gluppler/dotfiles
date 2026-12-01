# ID_AFR0 — Auxiliary Feature Register 0

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-id_afr0.html)

Provides information about the **IMPLEMENTATION DEFINED** features of the PE in AArch32 state.

Must be interpreted with the Main ID Register, [MIDR](AArch32-midr.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch32 System register ID_AFR0 bits [31:0] are architecturally mapped to AArch64 System register [ID_AFR0_EL1[31:0]](AArch64-id_afr0_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_AFR0 are **UNDEFINED**.

### Attributes

ID_AFR0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | IMPLEMENTATION DEFINED |

#### Bits [31:16]

Reserved, **RES0**.

#### IMPLEMENTATION DEFINED, bits [15:12]

**IMPLEMENTATION DEFINED**.

#### IMPLEMENTATION DEFINED, bits [11:8]

**IMPLEMENTATION DEFINED**.

#### IMPLEMENTATION DEFINED, bits [7:4]

**IMPLEMENTATION DEFINED**.

#### IMPLEMENTATION DEFINED, bits [3:0]

**IMPLEMENTATION DEFINED**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0001, opc2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = ID_AFR0();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = ID_AFR0();
elsif PSTATE.EL == EL3 then
    R(t) = ID_AFR0();
end;
```
