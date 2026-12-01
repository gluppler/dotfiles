# ID_AA64FPFR0_EL1 — AArch64 Floating-point Feature Register 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64fpfr0_el1.html)

Provides information about floating-point formats and instructions implemented in AArch64 state.

The fields in this register do not follow the standard ID scheme. See Alternative ID scheme used for ID_AA64SMFR0_EL1 and ID_AA64FPFR0_EL1.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64FPFR0_EL1 are **UNDEFINED**.

> Prior to the introduction of the features described by this register, this register was unnamed and reserved, **RES0** from EL1, EL2, and EL3.

### Attributes

ID_AA64FPFR0_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | F8CVT |
| `[30]` | F8FMA |
| `[29]` | F8DP4 |
| `[28]` | F8DP2 |
| `[27]` | F8MM8 |
| `[26]` | F8MM4 |
| `[25:16]` | RES0 |
| `[15]` | F16MM2 |
| `[14:8]` | RES0 |
| `[7:2]` | RAZ |
| `[1]` | F8E4M3 |
| `[0]` | F8E5M2 |

#### Bits [63:32]

Reserved, **RES0**.

#### F8CVT, bit [31]

Indicates support for the following instructions:

- The Advanced SIMD floating-point scaling instruction `FSCALE`.
- The Advanced SIMD FP8 convert instructions `BF1CVTL`, `BF1CVTL2`, `BF2CVTL`, `BF2CVTL2`, `F1CVTL`, `F1CVTL2`, `F2CVTL`, `F2CVTL2`, `FCVTN`, and `FCVTN2`.
- When FEAT_SVE2 or FEAT_SME2 is implemented, the SVE2 FP8 convert instructions `BF1CVT`, `BF1CVTLT`, `BF2CVT`, `BF2CVTLT`, `F1CVT`, `F1CVTLT`, `F2CVT`, `F2CVTLT`, `BFCVTN`, `FCVTN`, `FCVTNB`, and `FCVTNT`.
- When FEAT_SME2 is implemented, the SME2 multi-vector floating-point scaling instruction `FSCALE` and the SME2 FP8 convert instructions `BF1CVT`, `BF1CVTL`, `BF2CVT`, `BF2CVTL`, `F1CVT`, `F1CVTL`, `F2CVT`, `F2CVTL`, `BFCVT`, `FCVT`, and `FCVTN`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F8CVT | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented. |
| 0b1 | The specified instructions are implemented. |

FEAT_FP8 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### F8FMA, bit [30]

Indicates support for the following instructions:

- The Advanced SIMD FP8 to single-precision and half-precision multiply-accumulate instructions `FMLALB`, `FMLALT`, `FMLALLBB`, `FMLALLBT`, `FMLALLTB`, and `FMLALLTT`.
- When FEAT_SVE2 is implemented and the PE is not in Streaming SVE mode, the SVE2 FP8 to single-precision and half-precision multiply-accumulate instructions `FMLALB`, `FMLALT`, `FMLALLBB`, `FMLALLBT`, `FMLALLTB`, and `FMLALLTT`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F8FMA | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented. |
| 0b1 | The specified instructions are implemented. |

FEAT_FP8FMA implements the functionality identified by the value 1.

Access to this field is **RO**.

#### F8DP4, bit [29]

Indicates support for the following instructions:

- Advanced SIMD FP8 to single-precision 4-way dot product `FDOT` (4-way) instructions.
- When FEAT_SVE2 is implemented and the PE is not in Streaming SVE mode, SVE FP8 to single-precision 4-way dot product `FDOT` (4-way) instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F8DP4 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this feature. |
| 0b1 | The specified instructions are implemented. |

> Other features may implement some of the specified instructions.

All other values are reserved.

FEAT_FP8DOT4 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### F8DP2, bit [28]

Indicates support for the following instructions:

- Advanced SIMD FP8 to half-precision 2-way dot product `FDOT` (2-way) instructions.
- When FEAT_SVE2 is implemented and the PE is not in Streaming SVE mode, SVE FP8 to half-precision 2-way dot product `FDOT` (2-way) instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F8DP2 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this feature. |
| 0b1 | The specified instructions are implemented. |

> Other features may implement some of the specified instructions.

FEAT_FP8DOT2 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### F8MM8, bit [27]

Indicates support for the following instructions:

- Advanced SIMD FP8 to single-precision matrix multiply `FMMLA` (8-way, FP8 to FP32) instruction.
- If FEAT_SVE2 is implemented, SVE FP8 to single-precision matrix multiply `FMMLA` (widening, FP8 to FP32) instruction is implemented when the PE is not in Streaming SVE mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F8MM8 | Meaning |
| --- | --- |
| 0b0 | Advanced SIMD and SVE FP8 to single-precision matrix multiply instructions are not implemented by this feature. |
| 0b1 | The specified Advanced SIMD and SVE FP8 to single-precision matrix multiply instructions are implemented. |

FEAT_F8F32MM implements the functionality identified by the value `0b0001`

Access to this field is **RO**.

#### F8MM4, bit [26]

Indicates support for the following instructions:

- Advanced SIMD FP8 to half-precision matrix multiply `FMMLA` (4-way, FP8 to FP16) instruction.
- If FEAT_SVE2 is implemented, SVE FP8 to half-precision matrix multiply `FMMLA` (widening, FP8 to FP16) instruction is implemented when the PE is not in Streaming SVE mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F8MM4 | Meaning |
| --- | --- |
| 0b0 | Advanced SIMD and SVE FP8 to half-precision matrix multiply instructions are not implemented by this feature. |
| 0b1 | The specified Advanced SIMD and SVE FP8 to half-precision matrix multiply instructions are implemented. |

FEAT_F8F16MM implements the functionality identified by the value `0b0001`

Access to this field is **RO**.

#### Bits [25:16]

Reserved, **RES0**.

#### F16MM2, bit [15]

Indicates support for the following instructions:

- Advanced SIMD half-precision matrix multiply-accumulate instruction `FMMLA`.
- If FEAT_SVE2p2 is implemented, the SVE half-precision matrix multiply-accumulate instruction `FMMLA`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F16MM2 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented. |
| 0b1 | The specified instructions are implemented. |

FEAT_F16MM implements the functionality identified by the value 1.

SVE `FMMLA` instructions might not be legal when the PE is in Streaming SVE mode.

Access to this field is **RO**.

#### Bits [14:8]

Reserved, **RES0**.

#### Bits [7:2]

Reserved for data formats 2 to 7.

Reserved, RAZ.

#### F8E4M3, bit [1]

Indicates support for OFP8 E4M3 format and behavior for FP8 instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F8E4M3 | Meaning |
| --- | --- |
| 0b0 | OFP8 E4M3 format is not supported. |
| 0b1 | OFP8 E4M3 format is supported. |

If FEAT_FP8 is implemented, the only permitted value is 1.

Otherwise, the only permitted value is 0.

For more information on OFP8 formats, see the Open Compute Project, OCP 8-bit Floating Point Specification (OFP8).

Access to this field is **RO**.

#### F8E5M2, bit [0]

Indicates support for OFP8 E5M2 format and behavior for FP8 instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F8E5M2 | Meaning |
| --- | --- |
| 0b0 | OFP8 E5M2 format is not supported. |
| 0b1 | OFP8 E5M2 format is supported. |

If FEAT_FP8 is implemented, the only permitted value is 1.

Otherwise, the only permitted value is 0.

For more information on OFP8 formats, see the Open Compute Project, OCP 8-bit Floating Point Specification (OFP8).

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64FPFR0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0100, op2 = 0b111)`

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
    if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_AA64FPFR0_EL1()) || ImpDefBool("ID_AA64FPFR0_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64FPFR0_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64FPFR0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64FPFR0_EL1();
end;
```
