# ID_ISAR0 — Instruction Set Attribute Register 0

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-id_isar0.html)

Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with [ID_ISAR1](AArch32-id_isar1.md), [ID_ISAR2](AArch32-id_isar2.md), [ID_ISAR3](AArch32-id_isar3.md), [ID_ISAR4](AArch32-id_isar4.md), and [ID_ISAR5](AArch32-id_isar5.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch32 System register ID_ISAR0 bits [31:0] are architecturally mapped to AArch64 System register [ID_ISAR0_EL1[31:0]](AArch64-id_isar0_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_ISAR0 are **UNDEFINED**.

### Attributes

ID_ISAR0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | RES0 |
| `[27:24]` | Divide |
| `[23:20]` | Debug |
| `[19:16]` | Coproc |
| `[15:12]` | CmpBranch |
| `[11:8]` | BitField |
| `[7:4]` | BitCount |
| `[3:0]` | Swap |

#### Bits [31:28]

Reserved, **RES0**.

#### Divide, bits [27:24]

Indicates the implemented Divide instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Divide | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds `SDIV` and `UDIV` in the T32 instruction set. |
| 0b0010 | As for `0b0001`, and adds `SDIV` and `UDIV` in the A32 instruction set. |

All other values are reserved.

In Armv8, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### Debug, bits [23:20]

Indicates the implemented Debug instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Debug | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds `BKPT`. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### Coproc, bits [19:16]

Indicates the implemented System register access instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Coproc | Meaning |
| --- | --- |
| 0b0000 | None implemented, except for instructions separately attributed by the architecture to provide access to AArch32 System registers and System instructions. |
| 0b0001 | Adds generic `CDP`, `LDC`, `MCR`, `MRC`, and `STC`. |
| 0b0010 | As for `0b0001`, and adds generic `CDP2`, `LDC2`, `MCR2`, `MRC2`, and `STC2`. |
| 0b0011 | As for `0b0010`, and adds generic `MCRR` and `MRRC`. |
| 0b0100 | As for `0b0011`, and adds generic `MCRR2` and `MRRC2`. |

All other values are reserved.

In Armv8, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### CmpBranch, bits [15:12]

Indicates the implemented combined Compare and Branch instructions in the T32 instruction set.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CmpBranch | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds `CBNZ` and `CBZ`. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### BitField, bits [11:8]

Indicates support for BitField instructions `BFC`, `BFI`, `SBFX`, and `UBFX`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BitField | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### BitCount, bits [7:4]

Indicates the implemented Bit Counting instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BitCount | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds `CLZ`. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### Swap, bits [3:0]

Indicates the implemented Swap instructions in the A32 instruction set.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Swap | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds `SWP` and `SWPB`. |

All other values are reserved.

In Armv8, the only permitted value is `0b0000`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0010, opc2 = 0b000)`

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
        R(t) = ID_ISAR0();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = ID_ISAR0();
elsif PSTATE.EL == EL3 then
    R(t) = ID_ISAR0();
end;
```
