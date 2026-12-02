# ID_ISAR0_EL1 — AArch32 Instruction Set Attribute Register 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_isar0_el1.html)

Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with [ID_ISAR1_EL1](AArch64-id_isar1_el1.md), [ID_ISAR2_EL1](AArch64-id_isar2_el1.md), [ID_ISAR3_EL1](AArch64-id_isar3_el1.md), [ID_ISAR4_EL1](AArch64-id_isar4_el1.md), and [ID_ISAR5_EL1](AArch64-id_isar5_el1.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register ID_ISAR0_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ID_ISAR0[31:0]](AArch32-id_isar0.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_ISAR0_EL1 are **UNDEFINED**.

### Attributes

ID_ISAR0_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | RES0 |
| `[27:24]` | Divide |
| `[23:20]` | Debug |
| `[19:16]` | Coproc |
| `[15:12]` | CmpBranch |
| `[11:8]` | BitField |
| `[7:4]` | BitCount |
| `[3:0]` | Swap |

#### Bits [63:28]

Reserved, **RES0**.

#### Divide, bits [27:24]

Indicates the implemented Divide instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Divide | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds `SDIV` and `UDIV` in the T32 instruction set. |
| 0b0010 | As for `0b0001`, and adds `SDIV` and `UDIV`in the A32 instruction set. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### Debug, bits [23:20]

Indicates the implemented Debug instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Debug | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds `BKPT`. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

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

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### CmpBranch, bits [15:12]

Indicates the implemented combined Compare and Branch instructions in the T32 instruction set.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CmpBranch | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds `CBNZ` and `CBZ`. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### BitField, bits [11:8]

Indicates support for the following BitField instructions `BFC`, `BFI`, `SBFX`, and `UBFX`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BitField | Meaning |
| --- | --- |
| 0b0000 | The specified instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### BitCount, bits [7:4]

Indicates the implemented Bit Counting instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BitCount | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds `CLZ`. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### Swap, bits [3:0]

Indicates the implemented Swap instructions in the A32 instruction set.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Swap | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds `SWP` and `SWPB`. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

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
MRS <Xt>, ID_ISAR0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0010, op2 = 0b000)`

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
        X{64}(t) = ID_ISAR0_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_ISAR0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_ISAR0_EL1();
end;
```
