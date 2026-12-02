# ID_ISAR3_EL1 — AArch32 Instruction Set Attribute Register 3

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_isar3_el1.html)

Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with [ID_ISAR0_EL1](AArch64-id_isar0_el1.md), [ID_ISAR1_EL1](AArch64-id_isar1_el1.md), [ID_ISAR2_EL1](AArch64-id_isar2_el1.md), [ID_ISAR4_EL1](AArch64-id_isar4_el1.md), and [ID_ISAR5_EL1](AArch64-id_isar5_el1.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register ID_ISAR3_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ID_ISAR3[31:0]](AArch32-id_isar3.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_ISAR3_EL1 are **UNDEFINED**.

### Attributes

ID_ISAR3_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | T32EE |
| `[27:24]` | TrueNOP |
| `[23:20]` | T32Copy |
| `[19:16]` | TabBranch |
| `[15:12]` | SynchPrim |
| `[11:8]` | SVC |
| `[7:4]` | SIMD |
| `[3:0]` | Saturate |

#### Bits [63:32]

Reserved, **RES0**.

#### T32EE, bits [31:28]

Indicates the implemented T32EE instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| T32EE | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `ENTERX` and `LEAVEX` instructions, and modifies the load behavior to include null checking. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### TrueNOP, bits [27:24]

Indicates the implemented true NOP instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TrueNOP | Meaning |
| --- | --- |
| 0b0000 | None implemented. This means there are no `NOP` instructions that do not have any register dependencies. |
| 0b0001 | Adds true `NOP` instructions in both the T32 and A32 instruction sets. This also permits additional `NOP`-compatible hints. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### T32Copy, bits [23:20]

Indicates the support for T32 non flag-setting MOV instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| T32Copy | Meaning |
| --- | --- |
| 0b0000 | Not supported. This means that in the T32 instruction set, encoding T1 of the `MOV` (register) instruction does not support a copy from a low register to a low register. |
| 0b0001 | Adds support for T32 instruction set encoding T1 of the `MOV` (register) instruction, copying from a low register to a low register. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### TabBranch, bits [19:16]

Indicates the implemented Table Branch instructions in the T32 instruction set.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TabBranch | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `TBB` and `TBH` instructions. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### SynchPrim, bits [15:12]

Used in conjunction with ID_ISAR4.SynchPrim_frac to indicate the implemented Synchronization Primitive instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SynchPrim | Meaning |
| --- | --- |
| 0b0000 | If SynchPrim_frac == `0b0000`, no Synchronization Primitives implemented. |
| 0b0001 | If SynchPrim_frac == `0b0000`, adds the `LDREX` and `STREX` instructions.<br>If SynchPrim_frac == `0b0011`, also adds the `CLREX`, `LDREXB`, `LDREXH`, `STREXB`, and `STREXH` instructions. |
| 0b0010 | If SynchPrim_frac == `0b0000`, as for [`0b0001`, `0b0011`] and also adds the `LDREXD` and `STREXD` instructions. |

All other combinations of SynchPrim and SynchPrim_frac are reserved.

In Armv8-A, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### SVC, bits [11:8]

Indicates the implemented SVC instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SVC | Meaning |
| --- | --- |
| 0b0000 | Not implemented. |
| 0b0001 | Adds the `SVC` instruction. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### SIMD, bits [7:4]

Indicates the implemented SIMD instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SIMD | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `SSAT` and `USAT` instructions, and the Q bit in the PSRs. |
| 0b0011 | As for `0b0001`, and adds the `PKHBT`, `PKHTB`, `QADD16`, `QADD8`, `QASX`, `QSUB16`, `QSUB8`, `QSAX`, `SADD16`, `SADD8`, `SASX`, `SEL`, `SHADD16`, `SHADD8`, `SHASX`, `SHSUB16`, `SHSUB8`, `SHSAX`, `SSAT16`, `SSUB16`, `SSUB8`, `SSAX`, `SXTAB16`, `SXTB16`, `UADD16`, `UADD8`, `UASX`, `UHADD16`, `UHADD8`, `UHASX`, `UHSUB16`, `UHSUB8`, `UHSAX`, `UQADD16`, `UQADD8`, `UQASX`, `UQSUB16`, `UQSUB8`, `UQSAX`, `USAD8`, `USADA8`, `USAT16`, `USUB16`, `USUB8`, `USAX`, `UXTAB16`, and `UXTB16` instructions. Also adds support for the GE[3:0] bits in the PSRs. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0011`.

The SIMD field relates only to implemented instructions that perform SIMD operations on the general-purpose registers. In an implementation that supports Advanced SIMD and floating-point instructions, [MVFR0](AArch32-mvfr0.md), [MVFR1](AArch32-mvfr1.md), and [MVFR2](AArch32-mvfr2.md) give information about the implemented Advanced SIMD instructions.

Access to this field is **RO**.

#### Saturate, bits [3:0]

Indicates the implemented Saturate instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Saturate | Meaning |
| --- | --- |
| 0b0000 | None implemented. This means no non-Advanced SIMD saturate instructions are implemented. |
| 0b0001 | Adds the `QADD`, `QDADD`, `QDSUB`, and `QSUB` instructions, and the Q bit in the PSRs. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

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
MRS <Xt>, ID_ISAR3_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0010, op2 = 0b011)`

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
        X{64}(t) = ID_ISAR3_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_ISAR3_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_ISAR3_EL1();
end;
```
