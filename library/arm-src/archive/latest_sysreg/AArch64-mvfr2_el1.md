# MVFR2_EL1 — AArch32 Media and VFP Feature Register 2

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mvfr2_el1.html)

Describes the features provided by the AArch32 Advanced SIMD and floating-point implementation.

Must be interpreted with [MVFR0_EL1](AArch64-mvfr0_el1.md) and [MVFR1_EL1](AArch64-mvfr1_el1.md).

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register MVFR2_EL1 bits [31:0] are architecturally mapped to AArch32 System register [MVFR2[31:0]](AArch32-mvfr2.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to MVFR2_EL1 are **UNDEFINED**.

In an implementation where at least one Exception level supports execution in AArch32 state, but there is no support for Advanced SIMD and floating-point operation, this register is RAZ.

### Attributes

MVFR2_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:8]` | RES0 |
| `[7:4]` | FPMisc |
| `[3:0]` | SIMDMisc |

#### Bits [63:8]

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

In Armv8-A, the permitted values are `0b0000` and `0b0100`.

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

In Armv8-A, the permitted values are `0b0000` and `0b0011`.

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63:0]` | UNKNOWN |

#### Bits [63:0]

Reserved, **UNKNOWN**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MVFR2_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0011, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    UnimplementedIDRegister();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_IDST) then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = MVFR2_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = MVFR2_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = MVFR2_EL1();
end;
```
