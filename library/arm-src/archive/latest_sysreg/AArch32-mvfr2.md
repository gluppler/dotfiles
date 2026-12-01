# MVFR2 — Media and VFP Feature Register 2

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-mvfr2.html)

Describes the features provided by the AArch32 Advanced SIMD and floating-point implementation.

Must be interpreted with [MVFR0](AArch32-mvfr0.md) and [MVFR1](AArch32-mvfr1.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch32 System register MVFR2 bits [31:0] are architecturally mapped to AArch64 System register [MVFR2_EL1[31:0]](AArch64-mvfr2_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to MVFR2 are **UNDEFINED**.

Implemented only if the implementation includes Advanced SIMD and floating-point instructions.

### Attributes

MVFR2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | FPMisc |
| `[3:0]` | SIMDMisc |

#### Bits [31:8]

Reserved, **RES0**.

#### FPMisc, bits [7:4]

Indicates whether the floating-point implementation provides support for miscellaneous VFP features.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FPMisc | Meaning |
| --- | --- |
| 0b0000 | Not implemented, or no support for miscellaneous features. |
| 0b0001 | Support for Floating-point selection. |
| 0b0010 | As `0b0001`, and Floating-point Conversion to Integer with Directed Rounding modes. |
| 0b0011 | As `0b0010`, and Floating-point Round to Integer Floating-point. |
| 0b0100 | As `0b0011`, and Floating-point MaxNum and MinNum. |

All other values are reserved.

In Armv8, the permitted values are `0b0000` and `0b0100`.

Access to this field is **RO**.

#### SIMDMisc, bits [3:0]

Indicates whether the Advanced SIMD implementation provides support for miscellaneous Advanced SIMD features.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SIMDMisc | Meaning |
| --- | --- |
| 0b0000 | Not implemented, or no support for miscellaneous features. |
| 0b0001 | Floating-point Conversion to Integer with Directed Rounding modes. |
| 0b0010 | As `0b0001`, and Floating-point Round to Integer Floating-point. |
| 0b0011 | As `0b0010`, and Floating-point MaxNum and MinNum. |

All other values are reserved.

In Armv8, the permitted values are `0b0000` and `0b0011`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
VMRS{<c>}{<q>} <Rt>, <spec_reg>
```

Encoding: `(reg = 0b0101)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if (IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || CPACR().cp10 == '00' then
        Undefined();
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x07);
    elsif ELIsInHost(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CPTR_EL2().FPEN IN {'x0'} then
        AArch64_AArch32SystemAccessTrap(EL2, 0x07);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && ((IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || HCPTR().TCP10 == '1') then
        AArch32_TakeHypTrapException(0x08);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x08);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
        AArch32_TakeHypTrapException(0x08);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x07);
        end;
    else
        R(t) = MVFR2();
    end;
elsif PSTATE.EL == EL2 then
    if EL2Enabled() && ((ELUsingAArch32(EL3) && SCR().NS == '1' && NSACR().cp10 == '0') || HCPTR().TCP10 == '1') then
        AArch32_TakeHypTrapException(0x00);
    elsif HaveEL(EL3) && !ELUsingAArch32(EL3) && CPTR_EL3().TFP == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x07);
        end;
    else
        R(t) = MVFR2();
    end;
elsif PSTATE.EL == EL3 then
    if CPACR().cp10 == '00' then
        Undefined();
    else
        R(t) = MVFR2();
    end;
end;
```
