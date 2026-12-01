# ID_ISAR1_EL1 — AArch32 Instruction Set Attribute Register 1

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_isar1_el1.html)

Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with [ID_ISAR0_EL1](AArch64-id_isar0_el1.md), [ID_ISAR2_EL1](AArch64-id_isar2_el1.md), [ID_ISAR3_EL1](AArch64-id_isar3_el1.md), [ID_ISAR4_EL1](AArch64-id_isar4_el1.md), and [ID_ISAR5_EL1](AArch64-id_isar5_el1.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register ID_ISAR1_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ID_ISAR1[31:0]](AArch32-id_isar1.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_ISAR1_EL1 are **UNDEFINED**.

### Attributes

ID_ISAR1_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | Jazelle |
| `[27:24]` | Interwork |
| `[23:20]` | Immediate |
| `[19:16]` | IfThen |
| `[15:12]` | Extend |
| `[11:8]` | Except_AR |
| `[7:4]` | Except |
| `[3:0]` | Endian |

#### Bits [63:32]

Reserved, **RES0**.

#### Jazelle, bits [31:28]

Indicates the implemented Jazelle extension instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Jazelle | Meaning |
| --- | --- |
| 0b0000 | No support for Jazelle. |
| 0b0001 | Adds the `BXJ` instruction and the J bit in the PSR. This setting might indicate a trivial implementation of the Jazelle extension. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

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

In Armv8-A, the only permitted value is `0b0011`.

Access to this field is **RO**.

#### Immediate, bits [23:20]

Indicates support for the following data-processing instructions with long immediates:

- The `MOVT` instruction.
- The `MOV` instruction encodings with zero-extended 16-bit immediates.
- The T32 `ADD` and `SUB` instruction encodings with zero-extended 12-bit immediates, and the other `ADD`, `ADR`, and `SUB` encodings cross-referenced by the pseudocode for those encodings.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Immediate | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### IfThen, bits [19:16]

Indicates the implemented If-Then instructions in the T32 instruction set.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IfThen | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the IT instructions, and the IT bits in the PSRs. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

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

In Armv8-A, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### Except_AR, bits [11:8]

Indicates the implemented A and R-profile exception-handling instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Except_AR | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `SRS` and `RFE` instructions, and the A and R-profile forms of the `CPS` instruction. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### Except, bits [7:4]

Indicates the implemented exception-handling instructions in the A32 instruction set.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Except | Meaning |
| --- | --- |
| 0b0000 | Not implemented. This indicates that the User bank and Exception return forms of the `LDM` and `STM` instructions are not implemented. |
| 0b0001 | Adds the `LDM` (exception return), `LDM` (user registers), and `STM` (user registers) instruction versions. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### Endian, bits [3:0]

Indicates the implemented Endian instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Endian | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `SETEND` instruction, and the E bit in the PSRs. |

All other values are reserved.

In Armv8-A, the permitted values are `0b0000` and `0b0001`.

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
MRS <Xt>, ID_ISAR1_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0010, op2 = 0b001)`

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
        X{64}(t) = ID_ISAR1_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_ISAR1_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_ISAR1_EL1();
end;
```
