# ID_DFR1 — Debug Feature Register 1

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-id_dfr1.html)

Provides top-level information about the debug system in AArch32.

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch32 System register ID_DFR1 bits [31:0] are architecturally mapped to AArch64 System register [ID_DFR1_EL1[31:0]](AArch64-id_dfr1_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_DFR1 are **UNDEFINED**.

> Prior to the introduction of the features described by this register, this register was unnamed and reserved, **RES0** from EL1, EL2, and EL3.

### Attributes

ID_DFR1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | HPMN0 |
| `[3:0]` | MTPMU |

#### Bits [31:8]

Reserved, **RES0**.

#### HPMN0, bits [7:4]

Zero PMU event counters for a Guest operating system.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HPMN0 | Meaning |
| --- | --- |
| 0b0000 | Setting [HDCR](AArch32-hdcr.md).HPMN to zero has **CONSTRAINED UNPREDICTABLE** behavior. |
| 0b0001 | Setting [HDCR](AArch32-hdcr.md).HPMN to zero has defined behavior. |

All other values are reserved.

If FEAT_PMUv3 is not implemented, FEAT_FGT is not implemented, or EL2 is not implemented, the only permitted value is `0b0000`.

FEAT_HPMN0 implements the functionality identified by the value `0b0001`.

From Armv8.8, in an implementation that includes FEAT_PMUv3, FEAT_FGT, and EL2, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### MTPMU, bits [3:0]

Multi-threaded PMU extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MTPMU | Meaning |
| --- | --- |
| 0b0000 | FEAT_MTPMU not implemented. If FEAT_PMUv3 is implemented, it is **IMPLEMENTATION DEFINED** whether [PMEVTYPER\<n\>](AArch32-pmevtypern.md).MT are read/write or **RES0**. |
| 0b0001 | FEAT_MTPMU and FEAT_PMUv3 implemented. [PMEVTYPER\<n\>](AArch32-pmevtypern.md).MT are read/write. When FEAT_MTPMU is disabled, the Effective values of [PMEVTYPER\<n\>](AArch32-pmevtypern.md).MT are 0. |
| 0b1111 | FEAT_MTPMU not implemented. If FEAT_PMUv3 is implemented, [PMEVTYPER\<n\>](AArch32-pmevtypern.md).MT are **RES0**. |

All other values are reserved.

FEAT_MTPMU implements the functionality identified by the value `0b0001`.

From Armv8.6, in an implementation that includes FEAT_PMUv3, the value `0b0000` is not permitted.

In an implementation that does not include FEAT_PMUv3, the value `0b0001` is not permitted.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0011, opc2 = 0b101)`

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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_DFR1()) || ImpDefBool("ID_DFR1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_DFR1()) || ImpDefBool("ID_DFR1 trapped by HCR.TID3")) && HCR().TID3 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = ID_DFR1();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = ID_DFR1();
elsif PSTATE.EL == EL3 then
    R(t) = ID_DFR1();
end;
```
