# ID_ISAR3 — Instruction Set Attribute Register 3

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-id_isar3.html)

Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with [ID_ISAR0](AArch32-id_isar0.md), [ID_ISAR1](AArch32-id_isar1.md), [ID_ISAR2](AArch32-id_isar2.md), [ID_ISAR4](AArch32-id_isar4.md), and [ID_ISAR5](AArch32-id_isar5.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch32 System register ID_ISAR3 bits [31:0] are architecturally mapped to AArch64 System register [ID_ISAR3_EL1[31:0]](AArch64-id_isar3_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_ISAR3 are **UNDEFINED**.

### Attributes

ID_ISAR3 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | T32EE |
| `[27:24]` | TrueNOP |
| `[23:20]` | T32Copy |
| `[19:16]` | TabBranch |
| `[15:12]` | SynchPrim |
| `[11:8]` | SVC |
| `[7:4]` | SIMD |
| `[3:0]` | Saturate |

#### T32EE, bits [31:28]

Indicates the implemented T32EE instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| T32EE | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `ENTERX` and `LEAVEX` instructions, and modifies the load behavior to include null checking. |

All other values are reserved.

In Armv8, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### TrueNOP, bits [27:24]

Indicates the implemented true `NOP` instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TrueNOP | Meaning |
| --- | --- |
| 0b0000 | None implemented. This means there are no `NOP` instructions that do not have any register dependencies. |
| 0b0001 | Adds true `NOP` instructions in both the T32 and A32 instruction sets. This also permits additional NOP-compatible hints. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### T32Copy, bits [23:20]

Indicates the support for T32 non flag-setting `MOV` instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| T32Copy | Meaning |
| --- | --- |
| 0b0000 | Not supported. This means that in the T32 instruction set, encoding T1 of the `MOV` (register) instruction does not support a copy from a low register to a low register. |
| 0b0001 | Adds support for T32 instruction set encoding T1 of the `MOV` (register) instruction, copying from a low register to a low register. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### TabBranch, bits [19:16]

Indicates the implemented Table Branch instructions in the T32 instruction set.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TabBranch | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `TBB` and `TBH` instructions. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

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

In Armv8, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### SVC, bits [11:8]

Indicates the implemented `SVC` instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SVC | Meaning |
| --- | --- |
| 0b0000 | Not implemented. |
| 0b0001 | Adds the `SVC` instruction. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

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

In Armv8, the only permitted value is `0b0011`.

The SIMD field relates only to implemented instructions that perform SIMD operations on the general-purpose registers. In an implementation that supports Advanced SIMD and floating-point instructions, [MVFR0](AArch32-mvfr0.md), [MVFR1](AArch32-mvfr1.md), and [MVFR2](AArch32-mvfr2.md) give information about the implemented Advanced SIMD instructions.

Access to this field is **RO**.

#### Saturate, bits [3:0]

Indicates support for Saturate instructions `QADD`, `QDADD`, `QDSUB`, and `QSUB` instructions, and the Q bit in the PSRs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Saturate | Meaning |
| --- | --- |
| 0b0000 | None implemented. This means no non-Advanced SIMD saturate instructions are implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0010, opc2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = ID_ISAR3();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = ID_ISAR3();
elsif PSTATE.EL == EL3 then
    R(t) = ID_ISAR3();
end;
```
