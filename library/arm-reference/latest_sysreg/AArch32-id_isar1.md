# ID_ISAR1 — Instruction Set Attribute Register 1

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-id_isar1.html)

Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with [ID_ISAR0](AArch32-id_isar0.md), [ID_ISAR2](AArch32-id_isar2.md), [ID_ISAR3](AArch32-id_isar3.md), [ID_ISAR4](AArch32-id_isar4.md), and [ID_ISAR5](AArch32-id_isar5.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch32 System register ID_ISAR1 bits [31:0] are architecturally mapped to AArch64 System register [ID_ISAR1_EL1[31:0]](AArch64-id_isar1_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_ISAR1 are **UNDEFINED**.

### Attributes

ID_ISAR1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | Jazelle |
| `[27:24]` | Interwork |
| `[23:20]` | Immediate |
| `[19:16]` | IfThen |
| `[15:12]` | Extend |
| `[11:8]` | Except_AR |
| `[7:4]` | Except |
| `[3:0]` | Endian |

#### Jazelle, bits [31:28]

Indicates the implemented Jazelle extension instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Jazelle | Meaning |
| --- | --- |
| 0b0000 | No support for Jazelle. |
| 0b0001 | Adds the `BXJ` instruction, and the J bit in the PSR. This setting might indicate a trivial implementation of the Jazelle extension. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### Interwork, bits [27:24]

Indicates the implemented Interworking instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Interwork | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `BX` instruction, and the T bit in the PSR. |
| 0b0010 | As for `0b0001`, and adds the `BLX` instruction. PC loads have BX-like behavior. |
| 0b0011 | As for `0b0010`, and guarantees that data-processing instructions in the A32 instruction set with the PC as the destination and the S bit clear have BX-like behavior. |

All other values are reserved.

In Armv8, the only permitted value is `0b0011`.

Access to this field is **RO**.

#### Immediate, bits [23:20]

Indicates support for data-processing instructions with long immediates:

- The `MOVT` instruction
- The `MOV` instruction encodings with zero-extended 16-bit immediates.
- The T32 `ADD` and `SUB` instruction encodings with zero-extended 12-bit immediates, and the other `ADD`, `ADR`, and `SUB` encodings cross-referenced by the pseudocode for those encodings.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Immediate | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### IfThen, bits [19:16]

Indicates the implemented If-Then instructions in the T32 instruction set.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IfThen | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the IT instructions, and the IT bits in the PSRs. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### Extend, bits [15:12]

Indicates the implemented Extend instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Extend | Meaning |
| --- | --- |
| 0b0000 | No scalar sign-extend or zero-extend instructions are implemented, where scalar instructions means non-Advanced SIMD instructions. |
| 0b0001 | Adds the `SXTB`, `SXTH`, `UXTB`, and `UXTH` instructions. |
| 0b0010 | As for `0b0001`, and adds the `SXTB16`, `SXTAB`, `SXTAB16`, `SXTAH`, `UXTB16`, `UXTAB`, `UXTAB16`, and `UXTAH` instructions. |

All other values are reserved.

In Armv8, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### Except_AR, bits [11:8]

Indicates the implemented A and R-profile exception-handling instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Except_AR | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `SRS` and `RFE` instructions, and the A and R-profile forms of the `CPS` instruction. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### Except, bits [7:4]

Indicates the implemented exception-handling instructions in the A32 instruction set.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Except | Meaning |
| --- | --- |
| 0b0000 | Not implemented. This indicates that the User bank and Exception return forms of the `LDM` and `STM` instructions are not implemented. |
| 0b0001 | Adds the `LDM` (exception return), `LDM` (user registers), and `STM` (user registers) instruction versions. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### Endian, bits [3:0]

Indicates the implemented Endian instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Endian | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `SETEND` instruction, and the E bit in the PSRs. |

All other values are reserved.

In Armv8, the permitted values are `0b0000` and `0b0001`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0010, opc2 = 0b001)`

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
        R(t) = ID_ISAR1();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = ID_ISAR1();
elsif PSTATE.EL == EL3 then
    R(t) = ID_ISAR1();
end;
```
