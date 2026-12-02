# ID_AA64ISAR1_EL1 — AArch64 Instruction Set Attribute Register 1

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64isar1_el1.html)

Provides information about the features and instructions implemented in AArch64 state.

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64ISAR1_EL1 are **UNDEFINED**.

### Attributes

ID_AA64ISAR1_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | LS64 |
| `[59:56]` | XS |
| `[55:52]` | I8MM |
| `[51:48]` | DGH |
| `[47:44]` | BF16 |
| `[43:40]` | SPECRES |
| `[39:36]` | SB |
| `[35:32]` | FRINTTS |
| `[31:28]` | GPI |
| `[27:24]` | GPA |
| `[23:20]` | LRCPC |
| `[19:16]` | FCMA |
| `[15:12]` | JSCVT |
| `[11:8]` | API |
| `[7:4]` | APA |
| `[3:0]` | DPB |

#### LS64, bits [63:60]

Indicates support for `LD64B` and `ST64B*` instructions, and the [ACCDATA_EL1](AArch64-accdata_el1.md) register.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LS64 | Meaning |
| --- | --- |
| 0b0000 | No `LD64B` or `ST64B` instructions are supported. |
| 0b0001 | The `LD64B` and `ST64B` instructions are supported. |
| 0b0010 | As `0b0001`, and adds the `ST64BV` instruction and traps. |
| 0b0011 | As `0b0010`, and adds the `ST64BV0` instruction, [ACCDATA_EL1](AArch64-accdata_el1.md) register, and traps. |
| 0b0100 | As `0b0011`, and adds support for atomic accesses to Write-back Cacheable, Shareable memory using one of the following:<br>• `LD64B` and `ST64B` instructions.<br>• SIMD&FP instructions that load or store a pair of 128-bit registers by generating 32-byte single-copy atomic accesses. |

All other values are reserved.

FEAT_LS64 implements the functionality identified by `0b0001`.

FEAT_LS64_V implements the functionality identified by `0b0010`.

FEAT_LS64_ACCDATA implements the functionality identified by `0b0011`.

FEAT_LS64WB implements the functionality identified by `0b0100`.

Access to this field is **RO**.

#### XS, bits [59:56]

Indicates support for the XS attribute, the TLBI and DSB instructions with the nXS qualifier, and the [HCRX_EL2](AArch64-hcrx_el2.md).{FGTnXS, FnXS} fields in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| XS | Meaning |
| --- | --- |
| 0b0000 | The XS attribute, the TLBI and DSB instructions with the nXS qualifier, and the [HCRX_EL2](AArch64-hcrx_el2.md).{FGTnXS, FnXS} fields are not supported. |
| 0b0001 | The XS attribute, the TLBI and DSB instructions with the nXS qualifier, and the [HCRX_EL2](AArch64-hcrx_el2.md).{FGTnXS, FnXS} fields are supported. |

All other values are reserved.

FEAT_XS implements the functionality identified by `0b0001`.

From Armv8.7, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### I8MM, bits [55:52]

Indicates support for the following Advanced SIMD Int8 matrix multiplication instructions `SMMLA`, `SUDOT`, `UMMLA`, `USMMLA`, and `USDOT` in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| I8MM | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_I8MM implements the functionality identified by `0b0001`.

When Advanced SIMD and SVE are both implemented, this field must return the same value as [ID_AA64ZFR0_EL1](AArch64-id_aa64zfr0_el1.md).I8MM.

From Armv8.6, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### DGH, bits [51:48]

Indicates support for the Data Gathering Hint instruction.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DGH | Meaning |
| --- | --- |
| 0b0000 | Data Gathering Hint is not implemented. |
| 0b0001 | Data Gathering Hint is implemented. |

All other values are reserved.

FEAT_DGH implements the functionality identified by `0b0001`.

If the `DGH` instruction has no effect in preventing the merging of memory accesses, the value of this field is `0b0000`.

Access to this field is **RO**.

#### BF16, bits [47:44]

Indicates support for Advanced SIMD and floating-point BFloat16 instructions in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BF16 | Meaning |
| --- | --- |
| 0b0000 | BFloat16 instructions are not implemented. |
| 0b0001 | `BFCVT`, `BFCVTN, BFCVTN2`, `BFDOT`, `BFMLALB`, `BFMLALT`, and `BFMMLA` instructions are implemented. |
| 0b0010 | As `0b0001`, but the [FPCR](AArch64-fpcr.md).EBF field is also supported. |

All other values are reserved.

FEAT_BF16 implements the functionality identified by `0b0001`.

FEAT_EBF16 implements the functionality identified by `0b0010`.

When FEAT_SVE or FEAT_SME is implemented, this field must return the same value as [ID_AA64ZFR0_EL1](AArch64-id_aa64zfr0_el1.md).BF16.

From Armv8.6 and Armv9.1, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### SPECRES, bits [43:40]

Indicates support for prediction invalidation instructions in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SPECRES | Meaning |
| --- | --- |
| 0b0000 | Prediction invalidation instructions are not implemented. |
| 0b0001 | [CFP RCTX](AArch64-cfp-rctx.md), [DVP RCTX](AArch64-dvp-rctx.md) and [CPP RCTX](AArch64-cpp-rctx.md) instructions are implemented. |
| 0b0010 | As `0b0001`, and [COSP RCTX](AArch64-cosp-rctx.md) instruction is implemented. |

All other values are reserved.

FEAT_SPECRES implements the functionality identified by `0b0001`.

FEAT_SPECRES2 implements the functionality identified by `0b0010`.

From Armv8.5, the value `0b0000` is not permitted.

From Armv8.9, the value `0b0001` is not permitted.

Access to this field is **RO**.

#### SB, bits [39:36]

Indicates support for `SB` instruction in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SB | Meaning |
| --- | --- |
| 0b0000 | `SB` instruction is not implemented. |
| 0b0001 | `SB` instruction is implemented. |

All other values are reserved.

FEAT_SB implements the functionality identified by `0b0001`.

From Armv8.5, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### FRINTTS, bits [35:32]

Indicates support for `FRINT32Z`, `FRINT32X`, `FRINT64Z`, and `FRINT64X` instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FRINTTS | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_FRINTTS implements the functionality identified by `0b0001`.

From Armv8.5, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### GPI, bits [31:28]

Indicates support for an **IMPLEMENTATION DEFINED** algorithm is implemented in the PE for generic code authentication in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| GPI | Meaning |
| --- | --- |
| 0b0000 | Generic Authentication using an **IMPLEMENTATION DEFINED** algorithm is not implemented. |
| 0b0001 | Generic Authentication using an **IMPLEMENTATION DEFINED** algorithm is implemented. This includes the `PACGA` instruction. |

All other values are reserved.

When this field is nonzero, FEAT_PACIMP is implemented.

If the value of ID_AA64ISAR1_EL1.GPA is nonzero, or the value of [ID_AA64ISAR2_EL1](AArch64-id_aa64isar2_el1.md).GPA3 is nonzero, this field must have the value `0b0000`.

Access to this field is **RO**.

#### GPA, bits [27:24]

Indicates whether the QARMA5 algorithm is implemented in the PE for generic code authentication in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| GPA | Meaning |
| --- | --- |
| 0b0000 | Generic Authentication using the QARMA5 algorithm is not implemented. |
| 0b0001 | Generic Authentication using the QARMA5 algorithm is implemented. This includes the `PACGA` instruction. |

All other values are reserved.

FEAT_PACQARMA5 implements the functionality identified by `0b0001`.

When this field is nonzero, FEAT_PACQARMA5 is implemented.

If the value of ID_AA64ISAR1_EL1.GPI is nonzero, or the value of [ID_AA64ISAR2_EL1](AArch64-id_aa64isar2_el1.md).GPA3 is nonzero, this field must have the value `0b0000`.

Access to this field is **RO**.

#### LRCPC, bits [23:20]

Indicates support for weaker release consistency, RCpc, based model.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LRCPC | Meaning |
| --- | --- |
| 0b0000 | RCpc instructions are not implemented. |
| 0b0001 | The no offset `LDAPR`, `LDAPRB`, and `LDAPRH` instructions are implemented. |
| 0b0010 | As `0b0001`, and the `LDAPUR` (unscaled), `LDAPURB` (unscaled), `LDAPURSB` (unscaled), `LDAPURH` (unscaled), `LDAPURSH` (unscaled), `LDAPURSW` (unscaled), `STLUR` (unscaled), `STLURB` (unscaled) and `STLURH` (unscaled) instructions are implemented. |
| 0b0011 | As `0b0010`, and the post-index `LDAPR`, `LDIAPP`, `STILP`, and pre-index `STLR` instructions are implemented.<br>If Advanced SIMD and floating-point is implemented, then the `LDAPUR` (SIMD&FP), `LDAP1` (SIMD&FP), `STLUR` (SIMD&FP), and `STL1` (SIMD&FP) instructions are implemented in Advanced SIMD and floating-point. |
| 0b0100 | If FEAT_SVE2p3 is implemented, as `0b0011`, and adds SVE `LDAPRO` and `STLRO` instructions. |

All other values are reserved.

FEAT_LRCPC implements the functionality identified by the value `0b0001`.

FEAT_LRCPC2 implements the functionality identified by the value `0b0010`.

FEAT_LRCPC3 implements the functionality identified by the value `0b0011`.

If FEAT_SVE2p3 is implemented, FEAT_SVE_LRCPC implements the functionality identified by the value `0b0100`.

From Armv8.3, the value `0b0000` is not permitted.

From Armv8.4, the value `0b0001` is not permitted.

Access to this field is **RO**.

#### FCMA, bits [19:16]

Indicates support for complex number addition and multiplication, where numbers are stored in vectors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FCMA | Meaning |
| --- | --- |
| 0b0000 | The `FCMLA` and `FCADD` instructions are not implemented. |
| 0b0001 | The `FCMLA` and `FCADD` instructions are implemented. |

All other values are reserved.

FEAT_FCMA implements the functionality identified by the value `0b0001`.

If FEAT_AdvSIMD or FEAT_FP are implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### JSCVT, bits [15:12]

Indicates support for JavaScript conversion from double-precision floating-point values to integers in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| JSCVT | Meaning |
| --- | --- |
| 0b0000 | The `FJCVTZS` instruction is not implemented. |
| 0b0001 | The `FJCVTZS` instruction is implemented. |

All other values are reserved.

FEAT_JSCVT implements the functionality identified by `0b0001`.

If FEAT_AdvSIMD or FEAT_FP are implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### API, bits [11:8]

Indicates whether an **IMPLEMENTATION DEFINED** algorithm is implemented in the PE for address authentication, in AArch64 state. This applies to all Pointer Authentication instructions other than the `PACGA` instruction.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| API | Meaning |
| --- | --- |
| 0b0000 | Address Authentication using an **IMPLEMENTATION DEFINED** algorithm is not implemented. |
| 0b0001 | Address Authentication using an **IMPLEMENTATION DEFINED** algorithm is implemented, FEAT_EPAC and FEAT_PAuth2 are not implemented. |
| 0b0010 | Address Authentication using an **IMPLEMENTATION DEFINED** algorithm is implemented, FEAT_EPAC is implemented, and FEAT_PAuth2 is not implemented. |
| 0b0011 | Address Authentication using an **IMPLEMENTATION DEFINED** algorithm is implemented, FEAT_EPAC is not implemented, and FEAT_PAuth2 is implemented. |
| 0b0100 | Address Authentication using an **IMPLEMENTATION DEFINED** algorithm is implemented, FEAT_EPAC is not implemented, FEAT_PAuth2 and FEAT_FPAC are implemented. |
| 0b0101 | Address Authentication using an **IMPLEMENTATION DEFINED** algorithm is implemented, FEAT_EPAC is not implemented, FEAT_PAuth2, FEAT_FPAC, and FEAT_FPACCOMBINE are implemented. |
| 0b0110 | Address Authentication using an **IMPLEMENTATION DEFINED** algorithm is implemented, including instructions that allow signing of LR using SP and PC as diversifiers, FEAT_EPAC is not implemented, FEAT_PAuth2, FEAT_FPAC, FEAT_FPACCOMBINE, and FEAT_PAuth_LR are implemented. |

All other values are reserved.

FEAT_PAuth implements the functionality identified by `0b0001`.

FEAT_EPAC implements the functionality identified by `0b0010`.

FEAT_PAuth2 implements the functionality identified by `0b0011`.

FEAT_FPAC implements the functionality identified by `0b0100`.

FEAT_FPACCOMBINE implements the functionality identified by `0b0101`.

FEAT_PAuth_LR implements the functionality identified by `0b0110`.

When this field is nonzero, FEAT_PACIMP is implemented.

From Armv8.6, the values `0b0001` and `0b0010` are not permitted.

If the value of ID_AA64ISAR1_EL1.APA is nonzero, or the value of [ID_AA64ISAR2_EL1](AArch64-id_aa64isar2_el1.md).APA3 is nonzero, this field must have the value `0b0000`.

Access to this field is **RO**.

#### APA, bits [7:4]

Indicates whether the QARMA5 algorithm is implemented in the PE for address authentication, in AArch64 state. This applies to all Pointer Authentication instructions other than the `PACGA` instruction.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| APA | Meaning |
| --- | --- |
| 0b0000 | Address Authentication using the QARMA5 algorithm is not implemented. |
| 0b0001 | Address Authentication using the QARMA5 algorithm is implemented, FEAT_EPAC and FEAT_PAuth2 are not implemented. |
| 0b0010 | Address Authentication using the QARMA5 algorithm is implemented, FEAT_EPAC is implemented, and FEAT_PAuth2 is not implemented. |
| 0b0011 | Address Authentication using the QARMA5 algorithm is implemented, FEAT_EPAC is not implemented, and FEAT_PAuth2 is implemented. |
| 0b0100 | Address Authentication using the QARMA5 algorithm is implemented, FEAT_EPAC is not implemented, FEAT_PAuth2 and FEAT_FPAC are implemented. |
| 0b0101 | Address Authentication using the QARMA5 algorithm is implemented, FEAT_EPAC is not implemented, FEAT_PAuth2, FEAT_FPAC, and FEAT_FPACCOMBINE are implemented. |
| 0b0110 | Address Authentication using the QARMA5 algorithm is implemented, including instructions that allow signing of LR using SP and PC as diversifiers, FEAT_EPAC is not implemented, FEAT_PAuth2, FEAT_FPAC, FEAT_FPACCOMBINE, and FEAT_PAuth_LR are implemented. |

All other values are reserved.

FEAT_PAuth implements the functionality identified by `0b0001`.

FEAT_EPAC implements the functionality identified by `0b0010`.

FEAT_PAuth2 implements the functionality identified by `0b0011`.

FEAT_FPAC implements the functionality identified by `0b0100`.

FEAT_FPACCOMBINE implements the functionality identified by `0b0101`.

FEAT_PAuth_LR implements the functionality identified by `0b0110`.

When this field is nonzero, FEAT_PACQARMA5 is implemented.

From Armv8.6, the values `0b0001` and `0b0010` are not permitted.

If the value of ID_AA64ISAR1_EL1.API is nonzero, or the value of [ID_AA64ISAR2_EL1](AArch64-id_aa64isar2_el1.md).APA3 is nonzero, this field must have the value `0b0000`.

Access to this field is **RO**.

#### DPB, bits [3:0]

Data Persistence writeback. Indicates support for the [DC CVAP](AArch64-dc-cvap.md) and [DC CVADP](AArch64-dc-cvadp.md) instructions in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DPB | Meaning |
| --- | --- |
| 0b0000 | [DC CVAP](AArch64-dc-cvap.md) not supported. |
| 0b0001 | [DC CVAP](AArch64-dc-cvap.md) supported. |
| 0b0010 | [DC CVAP](AArch64-dc-cvap.md) and [DC CVADP](AArch64-dc-cvadp.md) supported. |

All other values are reserved.

FEAT_DPB implements the functionality identified by the value `0b0001`.

FEAT_DPB2 implements the functionality identified by the value `0b0010`.

From Armv8.2, the value `0b0000` is not permitted.

From Armv8.5, the value `0b0001` is not permitted.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64ISAR1_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0110, op2 = 0b001)`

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
        X{64}(t) = ID_AA64ISAR1_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64ISAR1_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64ISAR1_EL1();
end;
```
