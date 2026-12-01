# ID_ISAR6_EL1 — AArch32 Instruction Set Attribute Register 6

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_isar6_el1.html)

Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with [ID_ISAR0_EL1](AArch64-id_isar0_el1.md), [ID_ISAR1_EL1](AArch64-id_isar1_el1.md), [ID_ISAR2_EL1](AArch64-id_isar2_el1.md), [ID_ISAR3_EL1](AArch64-id_isar3_el1.md), [ID_ISAR4_EL1](AArch64-id_isar4_el1.md) and [ID_ISAR5_EL1](AArch64-id_isar5_el1.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register ID_ISAR6_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ID_ISAR6[31:0]](AArch32-id_isar6.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_ISAR6_EL1 are **UNDEFINED**.

> Prior to the introduction of the features described by this register, this register was unnamed and reserved, **RES0** from EL1, EL2, and EL3.

### Attributes

ID_ISAR6_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | CLRBHB |
| `[27:24]` | I8MM |
| `[23:20]` | BF16 |
| `[19:16]` | SPECRES |
| `[15:12]` | SB |
| `[11:8]` | FHM |
| `[7:4]` | DP |
| `[3:0]` | JSCVT |

#### Bits [63:32]

Reserved, **RES0**.

#### CLRBHB, bits [31:28]

Indicates support for the `CLRBHB` instruction in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CLRBHB | Meaning |
| --- | --- |
| 0b0000 | `CLRBHB` instruction is not implemented. |
| 0b0001 | `CLRBHB` instruction is implemented. |

All other values are reserved.

FEAT_CLRBHB implements the functionality identified by `0b0001`.

From Armv8.9, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### I8MM, bits [27:24]

Indicates support for the following Advanced SIMD Int8 matrix multiplication instructions `VSMMLA`, `VSUDOT`, `VUMMLA`, `VUSMMLA`, and `VUSDOT` in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| I8MM | Meaning |
| --- | --- |
| 0b0000 | Int8 matrix multiplication instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_AA32I8MM implements the functionality identified by `0b0001`.

Access to this field is **RO**.

#### BF16, bits [23:20]

Indicates support for the following Advanced SIMD and floating-point BFloat16 instructions `VCVT`, `VCVTB`, `VCVTT`, `VDOT`, `VFMAB`, `VFMAT`, and `VMMLA` instructions with BFloat16 operand or result types in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BF16 | Meaning |
| --- | --- |
| 0b0000 | BFloat16 instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_AA32BF16 implements the functionality identified by `0b0001`.

Access to this field is **RO**.

#### SPECRES, bits [19:16]

Indicates support for prediction invalidation instructions in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SPECRES | Meaning |
| --- | --- |
| 0b0000 | Prediction invalidation instructions are not implemented. |
| 0b0001 | [CFPRCTX](AArch32-cfprctx.md), [DVPRCTX](AArch32-dvprctx.md), and [CPPRCTX](AArch32-cpprctx.md) instructions are implemented. |
| 0b0010 | As `0b0001`, and [COSPRCTX](AArch32-cosprctx.md) instruction is implemented. |

All other values are reserved.

FEAT_SPECRES implements the functionality identified by `0b0001`.

FEAT_SPECRES2 implements the functionality identified by `0b0010`.

From Armv8.5, the value `0b0000` is not permitted.

From Armv8.9, the value `0b0001` is not permitted.

Access to this field is **RO**.

#### SB, bits [15:12]

Indicates support for the `SB` instruction in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SB | Meaning |
| --- | --- |
| 0b0000 | `SB` instruction is not implemented. |
| 0b0001 | `SB` instruction is implemented. |

All other values are reserved.

FEAT_SB implements the functionality identified by `0b0001`.

From Armv8.5, value `0b0000` is not permitted.

Access to this field is **RO**.

#### FHM, bits [11:8]

Indicates support for the following Advanced SIMD and floating-point `VFMAL` and `VFMSL` instructions in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FHM | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_FHM implements the functionality identified by `0b0001`.

From Armv8.2, the permitted values are `0b0000` and `0b0001`.

Access to this field is **RO**.

#### DP, bits [7:4]

Indicates support for dot product instructions in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DP | Meaning |
| --- | --- |
| 0b0000 | Dot product instructions are not implemented. |
| 0b0001 | `VUDOT` and `VSDOT` instructions are implemented. |

All other values are reserved.

FEAT_DotProd implements the functionality identified by `0b0001`.

In Armv8.2, the permitted values are `0b0000` and `0b0001`.

From Armv8.4, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### JSCVT, bits [3:0]

Indicates support for the `VJCVT` instruction in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| JSCVT | Meaning |
| --- | --- |
| 0b0000 | The `VJCVT` instruction is not implemented. |
| 0b0001 | The `VJCVT` instruction is implemented. |

All other values are reserved.

FEAT_JSCVT implements the functionality identified by `0b0001`.

In Armv8.0, Armv8.1, and Armv8.2, the only permitted value is `0b0000`.

From Armv8.3, if Advanced SIMD or Floating-point is implemented, the value `0b0000` is not implemented.

From Armv8.3, if Advanced SIMD or Floating-point is not implemented, the only permitted value is `0b0000`.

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
MRS <Xt>, ID_ISAR6_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0010, op2 = 0b111)`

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
    if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_ISAR6_EL1()) || ImpDefBool("ID_ISAR6_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_ISAR6_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_ISAR6_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_ISAR6_EL1();
end;
```
