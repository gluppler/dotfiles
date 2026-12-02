# ID_AA64ISAR3_EL1 — AArch64 Instruction Set Attribute Register 3

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64isar3_el1.html)

Provides information about the features and instructions implemented in AArch64 state.

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64ISAR3_EL1 are **UNDEFINED**.

> Prior to the introduction of the features described by this register, this register was unnamed and reserved, **RES0** from EL1, EL2, and EL3.

### Attributes

ID_AA64ISAR3_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | RLCS |
| `[59:56]` | HINTE |
| `[55:52]` | CFLT |
| `[51:48]` | MTEGM0 |
| `[47:44]` | LSCP |
| `[43:40]` | LSCSHINT |
| `[39:36]` | MTETC |
| `[35:32]` | PAC_frac2 |
| `[31:28]` | FPRCVT |
| `[27:24]` | LSUI |
| `[23:20]` | OCCMO |
| `[19:16]` | LSFE |
| `[15:12]` | PACM |
| `[11:8]` | TLBIW |
| `[7:4]` | FAMINMAX |
| `[3:0]` | CPA |

#### RLCS, bits [63:60]

Indicates support for the following Release Consistency Scoping instructions:

- `SLBND`.
- `SRLS`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RLCS | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_RLCS implements the functionality identified by `0b0001`.

Access to this field is **RO**.

#### HINTE, bits [59:56]

Indicates support for the A64 extended hint space.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HINTE | Meaning |
| --- | --- |
| 0b0000 | The A64 extended hint space is not implemented. |
| 0b0001 | The A64 base `HINTE` is implemented. |

FEAT_HINTE implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### CFLT, bits [55:52]

Indicates support for the following conditional exception generating instructions:

- `FLT.cond`.
- `CFLT<cc>`.
- `CFLT[N]Z`.
- `TFLT[N]Z`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CFLT | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_CFLT implements the functionality identified by `0b0001`.

Access to this field is **RO**.

#### MTEGM0, bits [51:48]

Indicates support for configurable use of `LDGM`, `STGM` and `STZGM` instructions at EL0.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MTEGM0 | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are **UNDEFINED** at EL0. |
| 0b0001 | The specified instructions can be configured as not **UNDEFINED** at EL0. |

All other values are reserved.

FEAT_MTE_GM0 implements the functionality identified by `0b0001`.

Access to this field is **RO**.

#### LSCP, bits [47:44]

Indicates support for Load and Store Consistency Pair instructions.

Additionally indicates support for the consistency variants of supported single-copy atomic 64-byte loads and stores.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LSCP | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The following instructions are implemented:<br>• `LDAP`.<br>• `LDAPP`.<br>• `STLP`. |
| 0b0010 | As `0b0001`, and the following instructions are implemented:<br>• If FEAT_LS64 is implemented, `LDA64B` and `STL64B`.<br>• If FEAT_LS64_V is implemented, `STL64BV`.<br>• If FEAT_LS64_ACCDATA is implemented, `STL64BV0`. |

All other values are reserved.

FEAT_LSCP implements the functionality identified by the value `0b0001`.

FEAT_LSC64B implements the functionality identified by the value `0b0010`.

Access to this field is **RO**.

#### LSCSHINT, bits [43:40]

Indicates support for the following hint instructions:

- `SHUH`.
- `STCPH`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LSCSHINT | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

FEAT_CMH implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### MTETC, bits [39:36]

Indicates support for the following store instructions:

- DC ZGBVA.
- DC GBVA.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MTETC | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

FEAT_MTETC implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### PAC_frac2, bits [35:32]

Indicates support for the following pointer authentication controls:

- To independently control pointer authentication at EL0.
- To disable BTI landing pad behavior on pointer authentication instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PAC_frac2 | Meaning |
| --- | --- |
| 0b0000 | The enhanced pointer authentication controls are not implemented. |
| 0b0001 | The enhanced pointer authentication controls are implemented. |

FEAT_PAuth_EnhCtl implements the functionality identified by the value `0b0001`.

From Armv9.7, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### FPRCVT, bits [31:28]

Indicates support for the following conversion between floating-point and integer instructions with only scalar SIMD&FP register operands and results, and with different input and output register sizes, when the PE is not in Streaming SVE mode:

- `FCVTAS` (scalar SIMD&FP), `FCVTAU` (scalar SIMD&FP).
- `FCVTMS` (scalar SIMD&FP), `FCVTMU` (scalar SIMD&FP).
- `FCVTNS` (scalar SIMD&FP), `FCVTNU` (scalar SIMD&FP).
- `FCVTPS` (scalar SIMD&FP), `FCVTPU` (scalar SIMD&FP).
- `FCVTZS` (scalar SIMD&FP), `FCVTZU` (scalar SIMD&FP).
- `SCVTF` (scalar SIMD&FP), `UCVTF` (scalar SIMD&FP).

If FEAT_SME is implemented, indicates support for the above instructions, as well as the following conversion between floating-point and integer instructions with only scalar SIMD&FP register operands and results, and with the same input and output register sizes, when the PE is in Streaming SVE mode:

- `FCVTAS` (vector), `FCVTAU` (vector).
- `FCVTMS` (vector), `FCVTMU` (vector).
- `FCVTNS` (vector), `FCVTNU` (vector).
- `FCVTPS` (vector), `FCVTPU` (vector).
- `FCVTZS` (vector), `FCVTZU` (vector).
- `SCVTF` (vector), `UCVTF` (vector).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FPRCVT | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

FEAT_FPRCVT implements the functionality identified by the value `0b0001`.

From Armv9.6, if FEAT_FP is implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### LSUI, bits [27:24]

Support for the following load and store unprivileged instructions:

- `LDTXR`, `STTXR`.
- `LDATXR`, `STLTXR`.
- `CAST`, `CASAT`, `CASALT`, `CASLT`.
- `CASPT`, `CASPAT`, `CASPALT`, `CASPLT`.
- `LDTP`, `STTP`.
- `LDTP (SIMD&FP)`, `STTP (SIMD&FP)`.
- `LDTNP`, `STTNP`.
- `LDTNP (SIMD&FP)`, `STTNP (SIMD&FP)`.
- `SWPT`, `SWPTA`, `SWPTL`, `SWPTAL`.
- `LDTADD`, `LDTADDA`, `LDTADDAL`, `LDTADDL`.
- `LDTSET`, `LDTSETA`, `LDTSETAL`, `LDTSETL`.
- `LDTCLR`, `LDTCLRA`, `LDTCLRAL`, `LDTCLRL`.
- `STTADD`, `STTADDL`.
- `STTSET`, `STTSETL`.
- `STTCLR`, `STTCLRL`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LSUI | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

FEAT_LSUI implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### OCCMO, bits [23:20]

Indicates support for the following cache maintenance operation to the Outer cache level instructions:

- `DC CIVAOC`.
- `DC CVAOC`.

If FEAT_MTE is implemented:

- `DC CIGDVAOC`.
- `DC CGDVAOC`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| OCCMO | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

FEAT_OCCMO implements the functionality identified by the value `0b0001`.

From Armv9.6, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### LSFE, bits [19:16]

Indicates support for the following A64 Base atomic floating-point in-memory instructions:

- Floating-point atomic add in memory: `LDFADD`, `LDFADDA`, `LDFADDAL`, and `LDFADDL`.
- BFloat16 atomic add in memory: `LDBFADD`, `LDBFADDA`, `LDBFADDAL`, and `LDBFADDL`.
- Floating-point atomic maximum in memory: `LDFMAX`, `LDFMAXA`, `LDFMAXAL`, and `LDFMAXL`.
- BFloat16 atomic maximum in memory: `LDBFMAX`, `LDBFMAXA`, `LDBFMAXAL`, and `LDBFMAXL`.
- Floating-point atomic maximum number in memory: `LDFMAXNM`, `LDFMAXNMA`, `LDFMAXNMAL`, and `LDFMAXNML`.
- BFloat16 atomic maximum number in memory: `LDBFMAXNM`, `LDBFMAXNMA`, `LDBFMAXNMAL`, and `LDBFMAXNML`.
- Floating-point atomic minimum in memory: `LDFMIN`, `LDFMINA`, `LDFMINAL`, and `LDFMINL`.
- BFloat16 atomic minimum in memory: `LDBFMIN`, `LDBFMINA`, `LDBFMINAL`, and `LDBFMINL`.
- Floating-point atomic minimum number in memory: `LDFMINNM`, `LDFMINNMA`, `LDFMINNMAL`, and `LDFMINNML`.
- BFloat16 atomic minimum number in memory: `LDBFMINNM`, `LDBFMINNMA`, `LDBFMINNMAL`, and `LDBFMINNML`.
- Floating-point atomic add in memory, without return: `STFADD` and `STFADDL`.
- BFloat16 atomic add in memory, without return: `STBFADD` and `STBFADDL`.
- Floating-point atomic maximum in memory, without return: `STFMAX` and `STFMAXL`.
- BFloat16 atomic maximum in memory, without return: `STBFMAX` and `STBFMAXL`.
- Floating-point atomic maximum number in memory, without return: `STFMAXNM` and `STFMAXNML`.
- BFloat16 atomic maximum number in memory, without return: `STBFMAXNM` and `STBFMAXNML`.
- Floating-point atomic minimum in memory, without return: `STFMIN` and `STFMINL`.
- BFloat16 atomic minimum in memory, without return: `STBFMIN` and `STBFMINL`.
- Floating-point atomic minimum number in memory, without return: `STFMINNM` and `STFMINNML`.
- BFloat16 atomic minimum number in memory, without return: `STBFMINNM` and `STBFMINNML`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LSFE | Meaning |
| --- | --- |
| 0b0000 | Atomic floating-point in-memory instructions are not implemented. |
| 0b0001 | The specified Atomic floating-point in-memory instructions are implemented. |

FEAT_LSFE implements the functionality identified by the value `0b0001`

Access to this field is **RO**.

#### PACM, bits [15:12]

Indicates the implementation of PSTATE.PACM.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PACM | Meaning |
| --- | --- |
| 0b0000 | PSTATE.PACM is not implemented. |
| 0b0001 | Trivial implementation of PSTATE.PACM. |
| 0b0010 | Full implementation of PSTATE.PACM. |

All other values are reserved.

FEAT_PAuth_LR implements the functionality identified by the values `0b0001` and `0b0010`.

If FEAT_PAuth_LR is implemented, the value `0b0000` is not permitted.

If [ID_AA64ISAR1_EL1](AArch64-id_aa64isar1_el1.md).API is `0b0000`, the value `0b0001` is not permitted.

If one of FEAT_PACQARMA3 or FEAT_PACQARMA5 are implemented, the value `0b0001` is not permitted.

Access to this field is **RO**.

#### TLBIW, bits [11:8]

Support for `TLBI VMALL` for Dirty state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TLBIW | Meaning |
| --- | --- |
| 0b0000 | `TLBI VMALL` for Dirty state is not supported. |
| 0b0001 | `TLBI VMALL` for Dirty state is supported. |

All other values are reserved.

FEAT_TLBIW implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### FAMINMAX, bits [7:4]

Indicates support for the following Advanced SIMD, SVE2, and SME2 instructions that calculate maximum and minimum absolute value:

- When Advanced SIMD is implemented, the Advanced SIMD instructions `FAMAX` and `FAMIN`.
- When FEAT_SVE2 or FEAT_SME2 is implemented, the SVE2 instructions `FAMAX` and `FAMIN`.
- When FEAT_SME2 is implemented, the SME2 instructions `FAMAX` (multiple and single vectors), `FAMIN` (multiple and single vectors), `FAMAX` (multiple vectors), and `FAMIN` (multiple vectors).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FAMINMAX | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_FAMINMAX implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### CPA, bits [3:0]

Indicates support for Checked Pointer Arithmetic instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CPA | Meaning |
| --- | --- |
| 0b0000 | Checked Pointer Arithmetic instructions are not implemented. |
| 0b0001 | Checked Pointer Arithmetic instructions are implemented. |
| 0b0010 | Checked Pointer Arithmetic instructions are implemented, and Checked Pointer Arithmetic can be enabled. |

All other values are reserved.

FEAT_CPA implements the functionality identified by the value `0b0001`.

FEAT_CPA2 implements the functionality identified by the value `0b0010`.

From Armv9.5, the value `0b0000` is not permitted.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64ISAR3_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0110, op2 = 0b011)`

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
    if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_AA64ISAR3_EL1()) || ImpDefBool("ID_AA64ISAR3_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64ISAR3_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64ISAR3_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64ISAR3_EL1();
end;
```
