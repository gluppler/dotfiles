# ID_ISAR2_EL1 — AArch32 Instruction Set Attribute Register 2

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_isar2_el1.html)

Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with [ID_ISAR0_EL1](AArch64-id_isar0_el1.md), [ID_ISAR1_EL1](AArch64-id_isar1_el1.md), [ID_ISAR3_EL1](AArch64-id_isar3_el1.md), [ID_ISAR4_EL1](AArch64-id_isar4_el1.md), and [ID_ISAR5_EL1](AArch64-id_isar5_el1.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register ID_ISAR2_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ID_ISAR2[31:0]](AArch32-id_isar2.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_ISAR2_EL1 are **UNDEFINED**.

### Attributes

ID_ISAR2_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | Reversal |
| `[27:24]` | PSR_AR |
| `[23:20]` | MultU |
| `[19:16]` | MultS |
| `[15:12]` | Mult |
| `[11:8]` | MultiAccessInt |
| `[7:4]` | MemHint |
| `[3:0]` | LoadStore |

#### Bits [63:32]

Reserved, **RES0**.

#### Reversal, bits [31:28]

Indicates the implemented Reversal instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Reversal | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `REV`, `REV16`, and `REVSH` instructions. |
| 0b0010 | As for `0b0001`, and adds the `RBIT` instruction. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### PSR_AR, bits [27:24]

Indicates the implemented A and R-profile instructions to manipulate the PSR.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PSR_AR | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `MRS` and `MSR` instructions, and the exception return forms of data-processing instructions. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

The exception return forms of the data-processing instructions are:

- In the A32 instruction set, data-processing instructions with the PC as the destination and the S bit set. These instructions might be affected by the WithShifts attribute.
- In the T32 instruction set, the `SUBS` PC,LR,#N instruction.

Access to this field is **RO**.

#### MultU, bits [23:20]

Indicates the implemented advanced unsigned Multiply instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MultU | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `UMULL` and `UMLAL` instructions. |
| 0b0010 | As for `0b0001`, and adds the `UMAAL` instruction. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### MultS, bits [19:16]

Indicates the implemented advanced signed Multiply instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MultS | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `SMULL` and `SMLAL` instructions. |
| 0b0010 | As for `0b0001`, and adds the `SMLABB`, `SMLABT`, `SMLALBB`, `SMLALBT`, `SMLALTB`, `SMLALTT`, `SMLATB`, `SMLATT`, `SMLAWB`, `SMLAWT`, `SMULBB`, `SMULBT`, `SMULTB`, `SMULTT`, `SMULWB`, and `SMULWT` instructions. Also adds the Q bit in the PSRs. |
| 0b0011 | As for `0b0010`, and adds the `SMLAD`, `SMLADX`, `SMLALD`, `SMLALDX`, `SMLSD`, `SMLSDX`, `SMLSLD`, `SMLSLDX`, `SMMLA`, `SMMLAR`, `SMMLS`, `SMMLSR`, `SMMUL`, `SMMULR`, `SMUAD`, `SMUADX`, `SMUSD`, and `SMUSDX` instructions. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0011`.

Access to this field is **RO**.

#### Mult, bits [15:12]

Indicates the implemented additional Multiply instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Mult | Meaning |
| --- | --- |
| 0b0000 | No additional instructions implemented. This means only `MUL` is implemented. |
| 0b0001 | Adds the `MLA` instruction. |
| 0b0010 | As for `0b0001`, and adds the `MLS` instruction. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0010`.

Access to this field is **RO**.

#### MultiAccessInt, bits [11:8]

Indicates the support for interruptible multi-access instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MultiAccessInt | Meaning |
| --- | --- |
| 0b0000 | No support. This means the `LDM` and `STM` instructions are not interruptible. |
| 0b0001 | `LDM` and `STM` instructions are restartable. |
| 0b0010 | `LDM` and `STM` instructions are continuable. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### MemHint, bits [7:4]

Indicates the implemented Memory Hint instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MemHint | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the `PLD` instruction. |
| 0b0010 | Adds the `PLD` instruction. (`0b0001` and `0b0010` have identical effects.) |
| 0b0011 | As for `0b0001` (or `0b0010`), and adds the `PLI` instruction. |
| 0b0100 | As for `0b0011`, and adds the `PLDW` instruction. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0100`.

Access to this field is **RO**.

#### LoadStore, bits [3:0]

Indicates the implemented additional load/store instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LoadStore | Meaning |
| --- | --- |
| 0b0000 | No additional load/store instructions implemented. |
| 0b0001 | Adds the `LDRD` and `STRD` instructions. |
| 0b0010 | As for `0b0001`, and adds the Load Acquire (`LDAB`, `LDAH`, `LDA`, `LDAEXB`, `LDAEXH`, `LDAEX`, `LDAEXD`) and Store Release (`STLB`, `STLH`, `STL`, `STLEXB`, `STLEXH`, `STLEX`, `STLEXD`) instructions. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0010`.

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
MRS <Xt>, ID_ISAR2_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0010, op2 = 0b010)`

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
        X{64}(t) = ID_ISAR2_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_ISAR2_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_ISAR2_EL1();
end;
```
