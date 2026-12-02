# ID_ISAR4_EL1 — AArch32 Instruction Set Attribute Register 4

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_isar4_el1.html)

Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with [ID_ISAR0_EL1](AArch64-id_isar0_el1.md), [ID_ISAR1_EL1](AArch64-id_isar1_el1.md), [ID_ISAR2_EL1](AArch64-id_isar2_el1.md), [ID_ISAR3_EL1](AArch64-id_isar3_el1.md), and [ID_ISAR5_EL1](AArch64-id_isar5_el1.md).

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register ID_ISAR4_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ID_ISAR4[31:0]](AArch32-id_isar4.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_ISAR4_EL1 are **UNDEFINED**.

### Attributes

ID_ISAR4_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | SWP_frac |
| `[27:24]` | PSR_M |
| `[23:20]` | SynchPrim_frac |
| `[19:16]` | Barrier |
| `[15:12]` | SMC |
| `[11:8]` | Writeback |
| `[7:4]` | WithShifts |
| `[3:0]` | Unpriv |

#### Bits [63:32]

Reserved, **RES0**.

#### SWP_frac, bits [31:28]

Indicates support for the memory system locking the bus for `SWP` or `SWPB` instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SWP_frac | Meaning |
| --- | --- |
| 0b0000 | `SWP` or `SWPB` instructions not implemented. |
| 0b0001 | `SWP` or `SWPB` implemented but only in a uniprocessor context. `SWP` and `SWPB` do not guarantee whether memory accesses from other Requesters can come between the load memory access and the store memory access of the `SWP` or `SWPB`. |

All other values are reserved. This field is valid only if [ID_ISAR0](AArch32-id_isar0.md).Swap is `0b0000`.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### PSR_M, bits [27:24]

Indicates the implemented M-profile instructions to modify the PSRs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PSR_M | Meaning |
| --- | --- |
| 0b0000 | None implemented. |
| 0b0001 | Adds the M-profile forms of the `CPS`, `MRS`, and `MSR` instructions. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### SynchPrim_frac, bits [23:20]

Used in conjunction with [ID_ISAR3](AArch32-id_isar3.md).SynchPrim to indicate the implemented Synchronization Primitive instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SynchPrim_frac | Meaning |
| --- | --- |
| 0b0000 | If SynchPrim == `0b0000`, no Synchronization Primitives implemented. If SynchPrim == `0b0001`, adds the `LDREX` and `STREX` instructions. If SynchPrim == `0b0010`, also adds the `CLREX`, `LDREXB`, `LDREXH`, `STREXB`, `STREXH`, `LDREXD`, and `STREXD` instructions. |
| 0b0011 | If SynchPrim == `0b0001`, adds the `LDREX`, `STREX`, `CLREX`, `LDREXB`, `LDREXH`, `STREXB`, and `STREXH` instructions. |

All other combinations of SynchPrim and SynchPrim_frac are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### Barrier, bits [19:16]

Indicates the implemented Barrier instructions in the T32 and A32 instruction sets.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Barrier | Meaning |
| --- | --- |
| 0b0000 | None implemented. Barrier operations are provided only as System instructions in the (coproc==`0b1111`) encoding space. |
| 0b0001 | Adds the `DMB`, `DSB`, and `ISB` barrier instructions. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### SMC, bits [15:12]

Indicates the implemented `SMC` instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SMC | Meaning | Applies when |
| --- | --- | --- |
| 0b0000 | None implemented. | When EL1 can only use AArch64 or (EL3 is not implemented and EL2 is not implemented) |
| 0b0001 | Adds the `SMC` instruction. | When EL3 is implemented and EL1 is capable of using AArch32 |

Access to this field is **RO**.

#### Writeback, bits [11:8]

Indicates the support for Writeback addressing modes.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Writeback | Meaning |
| --- | --- |
| 0b0000 | Basic support. Only the `LDM`, `STM`, `PUSH`, `POP`, `SRS`, and `RFE` instructions support writeback addressing modes. These instructions support all of their writeback addressing modes. |
| 0b0001 | Adds support for all of the writeback addressing modes. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### WithShifts, bits [7:4]

Indicates the support for instructions with shifts.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| WithShifts | Meaning |
| --- | --- |
| 0b0000 | Nonzero shifts supported only in `MOV` and shift instructions. |
| 0b0001 | Adds support for shifts of loads and stores over the range `LSL` 0-3. |
| 0b0011 | As for `0b0001`, and adds support for other constant shift options, both on load/store and other instructions. |
| 0b0100 | As for `0b0011`, and adds support for register-controlled shift options. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0100`.

Access to this field is **RO**.

#### Unpriv, bits [3:0]

Indicates the implemented unprivileged instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Unpriv | Meaning |
| --- | --- |
| 0b0000 | None implemented. No T variant instructions are implemented. |
| 0b0001 | Adds the `LDRBT`, `LDRT`, `STRBT`, and `STRT` instructions. |
| 0b0010 | As for `0b0001`, and adds the `LDRHT`, `LDRSBT`, `LDRSHT`, and `STRHT` instructions. |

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
MRS <Xt>, ID_ISAR4_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0010, op2 = 0b100)`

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
        X{64}(t) = ID_ISAR4_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_ISAR4_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_ISAR4_EL1();
end;
```
