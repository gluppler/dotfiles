# MVFR0_EL1 — AArch32 Media and VFP Feature Register 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mvfr0_el1.html)

Describes the features provided by the AArch32 Advanced SIMD and floating-point implementation.

Must be interpreted with [MVFR1_EL1](AArch64-mvfr1_el1.md) and [MVFR2_EL1](AArch64-mvfr2_el1.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register MVFR0_EL1 bits [31:0] are architecturally mapped to AArch32 System register [MVFR0[31:0]](AArch32-mvfr0.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to MVFR0_EL1 are **UNDEFINED**.

In an implementation where at least one Exception level supports execution in AArch32 state, but there is no support for Advanced SIMD and floating-point operation, this register is RAZ.

### Attributes

MVFR0_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | FPRound |
| `[27:24]` | FPShVec |
| `[23:20]` | FPSqrt |
| `[19:16]` | FPDivide |
| `[15:12]` | FPTrap |
| `[11:8]` | FPDP |
| `[7:4]` | FPSP |
| `[3:0]` | SIMDReg |

#### Bits [63:32]

Reserved, **RES0**.

#### FPRound, bits [31:28]

Floating-Point Rounding modes. Indicates whether the floating-point implementation provides support for rounding modes.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FPRound | Meaning |
| --- | --- |
| 0b0000 | Not implemented, or only Round to Nearest mode supported, except that Round towards Zero mode is supported for VCVT instructions that always use that rounding mode regardless of the [FPSCR](AArch32-fpscr.md) setting. |
| 0b0001 | All rounding modes supported. |

All other values are reserved.

In Armv8-A the permitted values are `0b0000` and `0b0001`.

Access to this field is **RO**.

#### FPShVec, bits [27:24]

Short Vectors. Indicates whether the floating-point implementation provides support for the use of short vectors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FPShVec | Meaning |
| --- | --- |
| 0b0000 | Short vectors not supported. |
| 0b0001 | Short vector operation supported. |

All other values are reserved.

In Armv8-A the only permitted value is `0b0000`.

Access to this field is **RO**.

#### FPSqrt, bits [23:20]

Square Root. Indicates whether the floating-point implementation provides support for the ARMv6 VFP square root operations.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FPSqrt | Meaning |
| --- | --- |
| 0b0000 | Not supported in hardware. |
| 0b0001 | Supported. |

All other values are reserved.

In Armv8-A the permitted values are `0b0000` and `0b0001`.

The VSQRT.F32 instruction also requires the single-precision floating-point attribute, bits [7:4], and the VSQRT.F64 instruction also requires the double-precision floating-point attribute, bits [11:8].

Access to this field is **RO**.

#### FPDivide, bits [19:16]

Indicates whether the floating-point implementation provides support for VFP divide operations.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FPDivide | Meaning |
| --- | --- |
| 0b0000 | Not supported in hardware. |
| 0b0001 | Supported. |

All other values are reserved.

In Armv8-A the permitted values are `0b0000` and `0b0001`.

The VDIV.F32 instruction also requires the single-precision floating-point attribute, bits [7:4], and the VDIV.F64 instruction also requires the double-precision floating-point attribute, bits [11:8].

Access to this field is **RO**.

#### FPTrap, bits [15:12]

Floating-Point Exception Trapping. Indicates whether the floating-point implementation provides support for exception trapping.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FPTrap | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0001 | Supported. |

All other values are reserved.

A value of `0b0001` indicates that, when the corresponding trap is enabled, a floating-point exception generates an exception.

Access to this field is **RO**.

#### FPDP, bits [11:8]

Floating-Point Double-Precision. Indicates whether the floating-point implementation provides support for double-precision operations.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FPDP | Meaning |
| --- | --- |
| 0b0000 | Not supported in hardware. |
| 0b0001 | Supported, VFPv2. |
| 0b0010 | Supported, VFPv3, VFPv4, or Armv8. VFPv3 and Armv8 add an instruction to load a double-precision floating-point constant, and conversions between double-precision and fixed-point values. |

All other values are reserved.

In Armv8-A the permitted values are `0b0000` and `0b0010`.

A value of `0b0001` or `0b0010` indicates support for all VFP double-precision instructions in the supported version of VFP, except that, in addition to this field being nonzero:

- VSQRT.F64 is only available if the Square root field is `0b0001`.
- VDIV.F64 is only available if the Divide field is `0b0001`.
- Conversion between double-precision and single-precision is only available if the single-precision field is nonzero.

Access to this field is **RO**.

#### FPSP, bits [7:4]

Floating-Point Single-Precision. Indicates whether the floating-point implementation provides support for single-precision operations.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FPSP | Meaning |
| --- | --- |
| 0b0000 | Not supported in hardware. |
| 0b0001 | Supported, VFPv2. |
| 0b0010 | Supported, VFPv3 or VFPv4. VFPv3 adds an instruction to load a single-precision floating-point constant, and conversions between single-precision and fixed-point values. |

All other values are reserved.

In Armv8-A the permitted values are `0b0000` and `0b0010`.

A value of `0b0001` or `0b0010` indicates support for all VFP single-precision instructions in the supported version of VFP, except that, in addition to this field being nonzero:

- VSQRT.F32 is only available if the Square root field is `0b0001`.
- VDIV.F32 is only available if the Divide field is `0b0001`.
- Conversion between double-precision and single-precision is only available if the double-precision field is nonzero.

Access to this field is **RO**.

#### SIMDReg, bits [3:0]

Advanced SIMD registers. Indicates whether the Advanced SIMD and floating-point implementation provides support for the Advanced SIMD and floating-point register bank.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SIMDReg | Meaning |
| --- | --- |
| 0b0000 | The implementation has no Advanced SIMD and floating-point support. |
| 0b0001 | The implementation includes floating-point support with 16 x 64-bit registers. |
| 0b0010 | The implementation includes Advanced SIMD and floating-point support with 32 x 64-bit registers. |

All other values are reserved.

In Armv8-A the permitted values are `0b0000` and `0b0010`.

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
MRS <Xt>, MVFR0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0011, op2 = 0b000)`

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
        X{64}(t) = MVFR0_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = MVFR0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = MVFR0_EL1();
end;
```
