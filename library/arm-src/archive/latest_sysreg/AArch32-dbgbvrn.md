# DBGBVR<n>, n = 0 - 15 — Debug Breakpoint Value Registers

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dbgbvrn.html)

Holds a value for use in breakpoint matching, either the virtual address of an instruction or a context ID. Forms breakpoint n together with control register [DBGBCR\<n\>](AArch32-dbgbcrn.md). If EL2 is implemented and this breakpoint supports Context matching, DBGBVR\<n\> can be associated with a Breakpoint Extended Value Register [DBGBXVR\<n\>](AArch32-dbgbxvrn.md) for VMID matching.

### Configuration

AArch32 System register DBGBVR\<n\> bits [31:0] are architecturally mapped to AArch64 System register [DBGBVR\<n\>_EL1[31:0]](AArch64-dbgbvrn_el1.md).

AArch32 System register DBGBVR\<n\> bits [31:0] are architecturally mapped to External register [DBGBVR\<n\>_EL1[31:0]](ext-dbgbvrn_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGBVR\<n\> are **UNDEFINED**.

How this register is interpreted depends on the value of [DBGBCR\<n\>](AArch32-dbgbcrn.md).BT.

- When [DBGBCR\<n\>](AArch32-dbgbcrn.md).BT is `0b0x0x`, this register holds a virtual address.
- When [DBGBCR\<n\>](AArch32-dbgbcrn.md).BT is `0bxx1x`, this register holds a Context ID.

For other values of [DBGBCR\<n\>](AArch32-dbgbcrn.md).BT, this register is **RES0**.

Some breakpoints might not support Context ID comparison. For more information, see the description of the [DBGDIDR](AArch32-dbgdidr.md).CTX_CMPs field.

If breakpoint n is not implemented then accesses to this register are **UNDEFINED**.

### Attributes

DBGBVR\<n\> is a 32-bit register.

## Field descriptions

### When DBGBCR<n>.BT IN {'0x0x'}:

| Bits | Field |
| --- | --- |
| `[31:2]` | VA[31:2] |
| `[1:0]` | RES0 |

#### VA[31:2], bits [31:2]

Bits[31:2] of the address value for comparison.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [1:0]

Reserved, **RES0**.

### When DBGBCR<n>.BT IN {'001x'}:

| Bits | Field |
| --- | --- |
| `[31:0]` | ContextID |

#### ContextID, bits [31:0]

Context ID value for comparison.

The value is compared against [CONTEXTIDR_EL2](AArch64-contextidr_el2.md) when all of the following are true:

- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.
- The PE is executing at EL0.

Otherwise, the value is compared against [CONTEXTIDR](AArch32-contextidr.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

### When DBGBCR<n>.BT IN {'101x'} and EL2 is implemented:

| Bits | Field |
| --- | --- |
| `[31:0]` | ContextID |

#### ContextID, bits [31:0]

Context ID value for comparison against [CONTEXTIDR](AArch32-contextidr.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

### When DBGBCR<n>.BT IN {'x11x'}, EL2 is implemented, and FEAT_Debugv8p1 is implemented:

| Bits | Field |
| --- | --- |
| `[31:0]` | ContextID |

#### ContextID, bits [31:0]

Context ID value for comparison against [CONTEXTIDR](AArch32-contextidr.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-15
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0000, CRm = m[3:0], opc2 = 0b100)`

```asl
let m:integer = UInt(CRm[3:0]);

if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif m >= NUM_BREAKPOINTS then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x05);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
        AArch32_TakeHypTrapException(0x05);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    elsif DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        R(t) = DBGBVR(m);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    elsif DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        R(t) = DBGBVR(m);
    end;
elsif PSTATE.EL == EL3 then
    if DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        R(t) = DBGBVR(m);
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-15
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0000, CRm = m[3:0], opc2 = 0b100)`

```asl
let m:integer = UInt(CRm[3:0]);

if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif m >= NUM_BREAKPOINTS then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x05);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
        AArch32_TakeHypTrapException(0x05);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    elsif DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        DBGBVR(m) = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    elsif DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        DBGBVR(m) = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        DBGBVR(m) = R(t);
    end;
end;
```
