# ID_AA64SMFR0_EL1 — SME Feature ID Register 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64smfr0_el1.html)

Provides information about the implemented features of the AArch64 Scalable Matrix Extension.

The fields in this register do not follow the standard ID scheme. See Alternative ID scheme used for ID_AA64SMFR0_EL1 and ID_AA64FPFR0_EL1.

### Configuration

> Prior to the introduction of the features described by this register, this register was unnamed and reserved, **RES0** from EL1, EL2, and EL3.

### Attributes

ID_AA64SMFR0_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | FA64 |
| `[62]` | RES0 |
| `[61]` | LUT6 |
| `[60]` | LUTv2 |
| `[59:56]` | SMEver |
| `[55:52]` | I16I64 |
| `[51:49]` | RES0 |
| `[48]` | F64F64 |
| `[47:44]` | I16I32 |
| `[43]` | B16B16 |
| `[42]` | F16F16 |
| `[41]` | F8F16 |
| `[40]` | F8F32 |
| `[39:36]` | I8I32 |
| `[35]` | F16F32 |
| `[34]` | B16F32 |
| `[33]` | BI32I32 |
| `[32]` | F32F32 |
| `[31]` | RES0 |
| `[30]` | SF8FMA |
| `[29]` | SF8DP4 |
| `[28]` | SF8DP2 |
| `[27:26]` | RES0 |
| `[25]` | SBitPerm |
| `[24]` | AES |
| `[23]` | SFEXPA |
| `[22:17]` | RES0 |
| `[16]` | STMOP |
| `[15:1]` | RES0 |
| `[0]` | SMOP4 |

#### FA64, bit [63]

Indicates support at each Exception Level for execution of the full AArch64 Advanced SIMD and SVE instruction sets when the PE is in Streaming SVE mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FA64 | Meaning |
| --- | --- |
| 0b0 | Only those AArch64 instructions defined as being legal can be executed in streaming SVE mode. |
| 0b1 | All implemented AArch64 instructions are legal for execution in Streaming SVE mode, when enabled by [SMCR_EL1](AArch64-smcr_el1.md).FA64, [SMCR_EL2](AArch64-smcr_el2.md).FA64, and [SMCR_EL3](AArch64-smcr_el3.md).FA64. |

FEAT_SME_FA64 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### Bit [62]

Reserved, **RES0**.

#### LUT6, bit [61] when FEAT_SME2p3 is implemented

Indicates support for SME lookup table instructions with 6-bit indices.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LUT6 | Meaning |
| --- | --- |
| 0b0 | SME `LUTI6` instructions with 6-bit indices are not implemented. |
| 0b1 | SME `LUTI6` instructions with 6-bit indices are implemented. |

If FEAT_SME2p3 is implemented, the value 0 is not permitted.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### LUTv2, bit [60]

Indicates support for the following additional variants of SME2 lookup table `LUTI4` and `MOVT` instructions:

- A `LUTI4` instruction with 8-bit result elements, two consecutively numbered source vectors, and four consecutively numbered destination vectors.
- If FEAT_SME2p1 is implemented, a `LUTI4` instruction with 8-bit result elements, two consecutively numbered source vectors, and four destination vectors with strided register numbering.
- A `MOVT` instruction that copies a single Z source vector to ZT0.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LUTv2 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented. |

All other values are reserved.

FEAT_SME_LUTv2 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### SMEver, bits [59:56] when FEAT_SME is implemented

Indicates support for SME instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SMEver | Meaning |
| --- | --- |
| 0b0000 | The mandatory SME instructions are implemented. |
| 0b0001 | As `0b0000`, and adds the mandatory SME2 instructions. |
| 0b0010 | As `0b0001`, and adds the mandatory SME2.1 instructions. |
| 0b0011 | As `0b0010`, and adds the mandatory SME2.2 instructions. |
| 0b0100 | As `0b0011`, and adds the mandatory SME2.3 instructions. |

All other values are reserved.

FEAT_SME2 implements the functionality identified by the value `0b0001`.

FEAT_SME2p1 implements the functionality identified by the value `0b0010`.

From Armv9.4, the value `0b0001` is not permitted.

FEAT_SME2p2 implements the functionality identified by `0b0011`.

From Armv9.6, the values `0b0000` and `0b0010` are not permitted.

FEAT_SME2p3 implements the functionality identified by `0b0100`.

From Armv9.7, the value `0b0011` is not permitted.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### I16I64, bits [55:52]

Indicates support for the following SME instructions that accumulate into 64-bit integer elements in the ZA array:

- The variants of the `ADDHA`, `ADDVA`, `SMOPA`, `SMOPS`, `SUMOPA`, `SUMOPS`, `UMOPA`, `UMOPS`, `USMOPA`, and `USMOPS` instructions that accumulate into 64-bit integer tiles.
- When FEAT_SME2 is implemented, the variants of the `ADD`, `ADDA`, `SDOT`, `SMLALL`, `SMLSLL`, `SUB`, `SUBA`, `SVDOT`, `UDOT`, `UMLALL`, `UMLSLL`, and `UVDOT` instructions that accumulate into 64-bit integer elements in ZA array vectors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| I16I64 | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented by this control. |
| 0b1111 | The specified instructions are implemented. |

All other values are reserved.

FEAT_SME_I16I64 implements the functionality identified by the value `0b1111`.

Access to this field is **RO**.

#### Bits [51:49]

Reserved, **RES0**.

#### F64F64, bit [48]

Indicates support for the following SME instructions that accumulate into double-precision floating-point elements in the ZA array:

- The variants of the `FMOPA` and `FMOPS` instructions that accumulate into double-precision tiles.
- When FEAT_SME2 is implemented, the variants of the `FADD`, `FMLA`, `FMLS`, and `FSUB` instructions that accumulate into double-precision elements in ZA array vectors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F64F64 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented . |

FEAT_SME_F64F64 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### I16I32, bits [47:44] when FEAT_SME2 is implemented

Indicates support for SME2 `SMOPA` (2-way), `SMOPS` (2-way), `UMOPA` (2-way), and `UMOPS` (2-way) instructions that accumulate 16-bit outer products into 32-bit integer tiles.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| I16I32 | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented by this control. |
| 0b0101 | The specified instructions are implemented. |

All other values are reserved.

If FEAT_SME2 is implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### B16B16, bit [43]

Indicates support for the SME ZA-targeting non-widening BFloat16 `BFADD`, `BFMLA`, `BFMLS`, `BFMOPA`, `BFMOPS`, and `BFSUB` instructions with BFloat16 operands and results.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| B16B16 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented. |

FEAT_SME_B16B16 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### F16F16, bit [42]

Indicates support for the following SME2 half-precision floating-point instructions:

- `FMOPA` and `FMOPS` instructions that accumulate half-precision outer-products into half-precision tiles.
- Multi-vector `FADD`, `FMLA`, `FMLS`, and `FSUB` instructions with half-precision operands and results.
- Multi-vector `FCVT` and `FCVTL` instructions that convert half-precision inputs to single-precision results.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F16F16 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented. |

FEAT_SME_F16F16 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### F8F16, bit [41]

Indicates support for the following SME2 instructions:

- The ZA-targeting FP8 instructions `FDOT` (2-way), `FMLAL`, `FMOPA` (2-way), and `FVDOT` that accumulate into half-precision floating-point elements.
- ZA-targeting non-widening half-precision `FADD` and `FSUB` instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F8F16 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented. |

FEAT_SME_F8F16 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### F8F32, bit [40]

Indicates support for the SME2 ZA-targeting FP8 `FDOT` (4-way), `FMLALL`, `FMOPA` (4-way), `FVDOTB`, and `FVDOTT` instructions that accumulate into single-precision floating-point elements.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F8F32 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented. |

FEAT_SME_F8F32 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### I8I32, bits [39:36] when FEAT_SME is implemented

Indicates support for SME `SMOPA`, `SMOPS`, `SUMOPA`, `SUMOPS`, `UMOPA`, `UMOPS`, `USMOPA`, and `USMOPS` instructions that accumulate 8-bit outer products into 32-bit tiles

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| I8I32 | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented by this control. |
| 0b1111 | The specified instructions are implemented. |

All other values are reserved.

If FEAT_SME is implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### F16F32, bit [35] when FEAT_SME is implemented

Indicates support for SME `FMOPA` and `FMOPS` instructions that accumulate half-precision floating-point outer products into single-precision floating-point tiles.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F16F32 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented. |

If FEAT_SME is implemented, the value 0 is not permitted.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### B16F32, bit [34] when FEAT_SME is implemented

Indicates support for SME `BFMOPA` and `BFMOPS` instructions that accumulate BFloat16 outer products into single-precision floating-point tiles.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| B16F32 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented. |

If FEAT_SME is implemented, the value 0 is not permitted.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### BI32I32, bit [33] when FEAT_SME2 is implemented

Indicates support for SME `BMOPA` and `BMOPS` instructions that accumulate thirty-two 1-bit binary outer products into 32-bit integer tiles.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BI32I32 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented. |

If FEAT_SME2 is implemented, the value 0 is not permitted.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### F32F32, bit [32] when FEAT_SME is implemented

Indicates support for SME `FMOPA` and `FMOPS` instructions that accumulate single-precision floating-point outer products into single-precision floating-point tiles.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F32F32 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented. |

If FEAT_SME is implemented, the value 0 is not permitted.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bit [31]

Reserved, **RES0**.

#### SF8FMA, bit [30]

Indicates support for the SVE2 FP8 to single-precision and half-precision multiply-accumulate `FMLALB`, `FMLALT`, `FMLALLBB`, `FMLALLBT`, `FMLALLTB`, and `FMLALLTT` instructions when the PE is in Streaming SVE mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SF8FMA | Meaning |
| --- | --- |
| 0b0 | This control has no effect on Streaming SVE mode behavior. |
| 0b1 | The specified instructions are supported in Streaming SVE mode. |

> Other features may support some of the specified instructions in Non-streaming SVE mode.

If FEAT_SME2 and FEAT_FP8FMA are implemented, the value 0 is not permitted.

FEAT_SSVE_FP8FMA implements the functionality identified by the value 1.

Access to this field is **RO**.

#### SF8DP4, bit [29]

Indicates support for the SVE2 FP8 to single-precision 4-way dot product `FDOT` (4-way) instructions when the PE is in Streaming SVE mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SF8DP4 | Meaning |
| --- | --- |
| 0b0 | This control has no effect on Streaming SVE mode behavior. |
| 0b1 | The specified instructions are supported in Streaming SVE mode. |

> Other features may support some of the specified instructions in Non-streaming SVE mode.

If FEAT_SME2 and FEAT_FP8DOT4 are implemented, the value 0 is not permitted.

FEAT_SSVE_FP8DOT4 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### SF8DP2, bit [28]

Indicates support for the SVE2 FP8 to half-precision 2-way dot product `FDOT` (2-way) instructions when the PE is in Streaming SVE mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SF8DP2 | Meaning |
| --- | --- |
| 0b0 | This control has no effect on Streaming SVE mode behavior. |
| 0b1 | The specified instructions are supported in Streaming SVE mode. |

> Other features may support some of the specified instructions in Non-streaming SVE mode.

If FEAT_SME2 and FEAT_FP8DOT2 are implemented, the value 0 is not permitted.

FEAT_SSVE_FP8DOT2 implements the functionality identified by the value 1.

Access to this field is **RO**.

#### Bits [27:26]

Reserved, **RES0**.

#### SBitPerm, bit [25]

Indicates support for the SVE bit permute instructions identified as implemented by [ID_AA64ZFR0_EL1](AArch64-id_aa64zfr0_el1.md).BitPerm, when the PE is in Streaming SVE mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SBitPerm | Meaning |
| --- | --- |
| 0b0 | This control has no effect on Streaming SVE mode behavior. |
| 0b1 | The specified instructions are implemented when the PE is in Streaming SVE mode. |

> Other features may support some of the specified instructions in Non-streaming SVE mode.

FEAT_SSVE_BitPerm implements the functionality identified by the value 1.

Access to this field is **RO**.

#### AES, bit [24]

Indicates support for the SVE AES and 128-bit polynomial multiply long instructions identified as implemented by [ID_AA64ZFR0_EL1](AArch64-id_aa64zfr0_el1.md).AES, when the PE is in Streaming SVE mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| AES | Meaning |
| --- | --- |
| 0b0 | This control has no effect on Streaming SVE mode behavior. |
| 0b1 | The specified instructions are supported when the PE is in Streaming SVE mode. |

> Other features may support some of the specified instructions in Non-streaming SVE mode.

FEAT_SSVE_AES implements the functionality identified by the value 1.

Access to this field is **RO**.

#### SFEXPA, bit [23]

Indicates support for the SVE `FEXPA` instruction when the PE is in Streaming SVE mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SFEXPA | Meaning |
| --- | --- |
| 0b0 | This control has no effect on Streaming SVE mode behavior. |
| 0b1 | The specified instruction is supported when the PE is in Streaming SVE mode. |

> Other features may support some of the specified instructions in Non-streaming SVE mode.

FEAT_SSVE_FEXPA implements the functionality identified by the value 1.

Access to this field is **RO**.

#### Bits [22:17]

Reserved, **RES0**.

#### STMOP, bit [16]

Indicates support for the following SME Structured sparsity outer product instructions:

- `BFTMOPA` (non-widening), if FEAT_SME_B16B16 is implemented.
- `BFTMOPA` (widening).
- `FTMOPA` (non-widening), if FEAT_SME_F16F16 is implemented.
- `FTMOPA` (non-widening, FP32).
- `FTMOPA` (widening, 2-way, FP16 to FP32).
- `FTMOPA` (widening, 2-way, FP8 to FP16), if FEAT_SME_F8F16 is implemented.
- `FTMOPA` (widening, 4-way) if FEAT_SME_F8F32 is implemented.
- `STMOPA`, `SUTMOPA`, `USTMOPA`, `UTMOPA` (4-way). `STMOPA`, `UTMOPA` (2-way).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| STMOP | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented. |

FEAT_SME_TMOP implements the functionality identified by the value 1.

Access to this field is **RO**.

#### Bits [15:1]

Reserved, **RES0**.

#### SMOP4, bit [0]

Indicates support for the following SME Quarter-tile outer product instructions:

- `BFMOP4A`, `BFMOP4S` (non-widening, BFloat16), if FEAT_SME_B16B16 is implemented.
- `BFMOP4A`, `BFMOP4S` (widening, 2-way, BFloat16 to FP32).
- `FMOP4A`, `FMOP4S` (non-widening, FP16), if FEAT_SME_F16F16 is implemented.
- `FMOP4A`, `FMOP4S` (non-widening, FP32).
- `FMOP4A`, `FMOP4S` (non-widening, FP64), if FEAT_SME_F64F64 is implemented.
- `FMOP4A`, `FMOP4S` (widening, 2-way, FP16 to FP32).
- `FMOP4A`(widening, 2-way, FP8 to FP16), if FEAT_SME_F8F16 is implemented.
- `FMOP4A`(widening, 4-way, FP8 to FP32) instruction, if FEAT_SME_F8F32 is implemented.
- `SMOP4A`, `SMOP4S`, `SUMOP4A`, `SUMOP4S`, `UMOP4A`, `UMOP4S`, `USMOP4A`, `USMOP4S` (4-way, Int8 to Int32).
- `SMOP4A`, `SMOP4S`, `SUMOP4A`, `SUMOP4S`, `UMOP4A`, `UMOP4S`, `USMOP4A`, `USMOP4S` (4-way, Int16 to Int64), if FEAT_SME_I16I64 is implemented.
- `SMOP4A`, `SMOP4S`, `UMOP4A`, `UMOP4S` (2-way, Int16 to Int32).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SMOP4 | Meaning |
| --- | --- |
| 0b0 | The specified instructions are not implemented by this control. |
| 0b1 | The specified instructions are implemented. |

FEAT_SME_MOP4 implements the functionality identified by the value 1.

Access to this field is **RO**.

## Access Instructions

This register is read-only and can be accessed from EL1 and higher.

This register is only accessible from the AArch64 state.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64SMFR0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0100, op2 = 0b101)`

```asl
if HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_IDST) then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_AA64SMFR0_EL1()) || ImpDefBool("ID_AA64SMFR0_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64SMFR0_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64SMFR0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64SMFR0_EL1();
end;
```
