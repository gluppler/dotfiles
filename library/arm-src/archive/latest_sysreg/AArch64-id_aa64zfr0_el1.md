# ID_AA64ZFR0_EL1 — SVE Feature ID Register 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64zfr0_el1.html)

Provides additional information about the implemented features of the AArch64 Scalable Vector Extension instruction set, when FEAT_SVE or FEAT_SME is implemented.

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

> Prior to the introduction of the features described by this register, this register was unnamed and reserved, **RES0** from EL1, EL2, and EL3.
>
> If FEAT_SME is implemented and FEAT_SVE is not implemented, then SVE instructions can only be executed when the PE is in Streaming SVE mode and the instructions are legal for execution in Streaming SVE mode.

### Attributes

ID_AA64ZFR0_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | RES0 |
| `[59:56]` | F64MM |
| `[55:52]` | F32MM |
| `[51:48]` | F16MM |
| `[47:44]` | I8MM |
| `[43:40]` | SM4 |
| `[39:36]` | RES0 |
| `[35:32]` | SHA3 |
| `[31:28]` | RES0 |
| `[27:24]` | B16B16 |
| `[23:20]` | BF16 |
| `[19:16]` | BitPerm |
| `[15:12]` | EltPerm |
| `[11:8]` | RES0 |
| `[7:4]` | AES |
| `[3:0]` | SVEver |

#### Bits [63:60]

Reserved, **RES0**.

#### F64MM, bits [59:56]

Indicates support for the SVE double-precision floating-point matrix multiply-accumulate instruction `FMMLA`, the `LD1RO*` instructions, the 128-bit element variants of the SVE `TRN1`, `TRN2`, `UZP1`, `UZP2`, `ZIP1`, and `ZIP2` instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F64MM | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate support for the specified instructions. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_F64MM implements the functionality identified by `0b0001`.

The instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is **RO**.

#### F32MM, bits [55:52]

Indicates support for the SVE single-precision floating-point matrix multiply-accumulate instruction `FMMLA`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F32MM | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate support for the specified instruction. |
| 0b0001 | The specified instruction is implemented. |

All other values are reserved.

FEAT_F32MM implements the functionality identified by `0b0001`.

The instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is **RO**.

#### F16MM, bits [51:48]

Indicates support for the SVE half-precision floating-point matrix multiply-accumulate to single-precision instruction `FMMLA` (widening, FP16 to FP32).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F16MM | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate support for the specified instruction. |
| 0b0001 | The specified instruction is implemented. |

FEAT_SVE_F16F32MM implements the functionality identified by `0b0001`.

The instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is **RO**.

#### I8MM, bits [47:44]

Indicates support for the following SVE 8-bit integer sum-of-products and accumulate to 32-bit integer instructions `SMMLA`, `SUDOT`, `UMMLA`, `USMMLA`, and `USDOT`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| I8MM | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate support for the specified instructions. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_I8MM implements the functionality identified by `0b0001`.

When Advanced SIMD and SVE are both implemented, this field must return the same value as [ID_AA64ISAR1_EL1](AArch64-id_aa64isar1_el1.md).I8MM.

From Armv8.6, if SVE is implemented, the value `0b0000` is not permitted.

SVE `SMMLA`, `UMMLA`, and `USMMLA` instructions might not be legal when the PE is in Streaming SVE mode.

Access to this field is **RO**.

#### SM4, bits [43:40]

Indicates support for SVE SM4 instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SM4 | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate support for the specified instructions. |
| 0b0001 | SVE `SM4E` and `SM4EKEY` instructions are implemented. |

All other values are reserved.

FEAT_SVE_SM4 implements the functionality identified by `0b0001`.

The instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is **RO**.

#### Bits [39:36]

Reserved, **RES0**.

#### SHA3, bits [35:32]

Indicates support for the SVE SHA3 instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SHA3 | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate support for the specified instructions. |
| 0b0001 | SVE `RAX1` instruction is implemented. |

All other values are reserved.

FEAT_SVE_SHA3 implements the functionality identified by `0b0001`.

If FEAT_SME2p1 is not implemented, then the instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is **RO**.

#### Bits [31:28]

Reserved, **RES0**.

#### B16B16, bits [27:24]

Indicates support for SVE non-widening BFloat16 instructions and SME multi-vector Z-targeting non-widening BFloat16 instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| B16B16 | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate support for the specified instructions. |
| 0b0001 | The following non-widening BFloat16 instructions are implemented:<br>• SVE instructions: `BFADD`, `BFCLAMP`, `BFMAX`, `BFMAXNM`, `BFMIN`, `BFMINNM`, `BFMLA`, `BFMLS`, `BFMUL`, and `BFSUB`.<br>• If FEAT_SME2 is implemented, SME multi-vector Z-targeting instructions: `BFCLAMP`, `BFMAX`, `BFMAXNM`, `BFMIN`, and `BFMINNM`. |
| 0b0010 | As `0b0001`, and adds the following non-widening BFloat16 instructions:<br>• SVE instruction `BFSCALE`.<br>• If FEAT_SME2 is implemented, SME multi-vector Z-targeting instructions `BFMUL` and `BFSCALE`. |
| 0b0011 | As `0b0010`, and adds the SVE BFloat16 matrix multiply-accumulate instruction `BFMMLA`. |

FEAT_SVE_B16B16 implements the functionality identified by `0b0001`.

FEAT_SVE_BFSCALE implements the functionality identified by `0b0010`.

FEAT_SVE_B16MM implements the functionality identified by value `0b0011`.

SVE `BFMMLA` instructions might not be legal when the PE is in Streaming SVE mode.

Access to this field is **RO**.

#### BF16, bits [23:20]

Indicates support for SVE BFloat16 instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BF16 | Meaning |
| --- | --- |
| 0b0000 | SVE BFloat16 instructions are not implemented. |
| 0b0001 | SVE `BFCVT`, `BFCVTNT`, `BFDOT`, `BFMLALB`, `BFMLALT`, and `BFMMLA` instructions are implemented. |
| 0b0010 | As `0b0001`, but the [FPCR](AArch64-fpcr.md).EBF field is also supported. |

All other values are reserved.

FEAT_BF16 implements the functionality identified by `0b0001`.

FEAT_EBF16 implements the functionality identified by `0b0010`.

This field must return the same value as [ID_AA64ISAR1_EL1](AArch64-id_aa64isar1_el1.md).BF16.

SVE `BFMMLA` instructions might not be legal when the PE is in Streaming SVE mode.

From Armv8.6 and Armv9.1, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### BitPerm, bits [19:16]

Indicates support for the SVE bit permute instructions `BDEP`, `BEXT`, and `BGRP`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BitPerm | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate support for the specified instructions. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_SVE_BitPerm implements the functionality identified by `0b0001` when the PE is not in Streaming SVE mode.

FEAT_SSVE_BitPerm which is identified in [ID_AA64SMFR0_EL1](AArch64-id_aa64smfr0_el1.md).SBitPerm, indicates whether the FEAT_SVE_BitPerm functionality is implemented when the PE is in Streaming SVE mode.

Access to this field is **RO**.

#### EltPerm, bits [15:12] when FEAT_SVE2p2 is implemented or FEAT_SME2p2 is implemented

Indicates support for the SVE element permute instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EltPerm | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate support for the specified instructions. |
| 0b0001 | If FEAT_SVE2p2 is implemented, the following SVE instructions are implemented when the PE is not in Streaming SVE mode:<br>• 8-bit and 16-bit element `COMPACT`.<br>• 8-bit, 16-bit, 32-bit, and 64-bit element `EXPAND`.<br>If FEAT_SME2p2 is implemented, all variants of the SVE `COMPACT` and `EXPAND` instructions are implemented when the PE is in Streaming SVE mode. |
| 0b0010 | As `0b0001`, and adds the SVE 128-bit element `ZIP1` (vectors), `ZIP2` (vectors), `UZP1` (vectors), `UZP2` (vectors), `TRN1` (vectors), and `TRN2` (vectors) instructions. |

If FEAT_SVE2p2 or FEAT_SME2p2 is implemented, the value `0b0000` is not permitted.

FEAT_SVE_PERM256 implements the functionality identified by the value `0b0010`.

From Armv9.8, the values `0b0000` and `0b0001` are not permitted.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [11:8]

Reserved, **RES0**.

#### AES, bits [7:4]

Indicates support for SVE Advanced Encryption Standard instructions and 128-bit polynomial multiply long instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| AES | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate support for the specified instructions. |
| 0b0001 | The following instructions are implemented:<br>• SVE single-vector `AESD`, `AESE`, `AESIMC`, and `AESMC` instructions.<br>• The 128-bit destination element variant of the SVE single-vector `PMULLB` and `PMULLT` instructions. |
| 0b0010 | As `0b0001`. |
| 0b0011 | As `0b0010`, and adds the following SVE instructions:<br>• Multi-vector `AESD`, `AESDIMC`, `AESE` and `AESEMC` instructions.<br>• Multi-vector 128-bit destination element `PMULL` and `PMLAL` instructions. |

All other values are reserved.

FEAT_SVE_AES implements the functionality identified by the value `0b0001`.

FEAT_SVE_PMULL128 implements the functionality identified by the value `0b0010`.

FEAT_SVE_AES2 implements the functionality identified by `0b0011`.

If FEAT_SSVE_AES is not implemented, then the instructions described by nonzero values of this field might not be legal when the PE is in Streaming SVE mode.

Access to this field is **RO**.

#### SVEver, bits [3:0] when FEAT_SVE is implemented or FEAT_SME is implemented

Indicates support for SVE instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SVEver | Meaning |
| --- | --- |
| 0b0000 | The SVE instructions are implemented. |
| 0b0001 | As `0b0000`, and adds the mandatory SVE2 instructions. |
| 0b0010 | As `0b0001`, and adds the mandatory SVE2.1 instructions. |
| 0b0011 | As `0b0010`, and adds the mandatory SVE2.2 instructions. |
| 0b0100 | As `0b0011`, and adds the mandatory SVE2.3 instructions. |

All other values are reserved.

FEAT_SVE2 implements the functionality identified by `0b0001` when the PE is not in Streaming SVE mode.

FEAT_SME implements the functionality identified by `0b0001` when the PE is in Streaming SVE mode.

FEAT_SME2p1 implements the functionality identified by `0b0010` when the PE is in Streaming SVE mode.

FEAT_SVE2p1 implements the functionality identified by `0b0010` when the PE is not in Streaming SVE mode.

FEAT_SVE2p2 implements the functionality identified by `0b0011` when the PE is not in Streaming SVE mode.

FEAT_SME2p2 implements the functionality identified by `0b0011` when the PE is in Streaming SVE mode.

FEAT_SVE2p3 implements the functionality identified by `0b0100` when the PE is not in Streaming SVE mode.

FEAT_SME2p3 implements the functionality identified by `0b0100` when the PE is in Streaming SVE mode.

From Armv9, the value `0b0000` is not permitted.

From Armv9.4, the value `0b0001` is not permitted.

From Armv9.6, the value `0b0010` is not permitted.

From Armv9.7, the value `0b0011` is not permitted.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64ZFR0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0100, op2 = 0b100)`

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
    if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_AA64ZFR0_EL1()) || ImpDefBool("ID_AA64ZFR0_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64ZFR0_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64ZFR0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64ZFR0_EL1();
end;
```
