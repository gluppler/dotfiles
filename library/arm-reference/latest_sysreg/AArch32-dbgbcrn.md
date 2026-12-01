# DBGBCR<n>, n = 0 - 15 — Debug Breakpoint Control Registers

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dbgbcrn.html)

Holds control information for a breakpoint. Forms breakpoint n together with value register [DBGBVR\<n\>](AArch32-dbgbvrn.md). If EL2 is implemented and this breakpoint supports Context matching, [DBGBVR\<n\>](AArch32-dbgbvrn.md) can be associated with a Breakpoint Extended Value Register [DBGBXVR\<n\>](AArch32-dbgbxvrn.md) for VMID matching.

### Configuration

AArch32 System register DBGBCR\<n\> bits [31:0] are architecturally mapped to AArch64 System register [DBGBCR\<n\>_EL1[31:0]](AArch64-dbgbcrn_el1.md).

AArch32 System register DBGBCR\<n\> bits [31:0] are architecturally mapped to External register [DBGBCR\<n\>_EL1[31:0]](ext-dbgbcrn_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGBCR\<n\> are **UNDEFINED**.

If breakpoint n is not implemented then accesses to this register are **UNDEFINED**.

### Attributes

DBGBCR\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:20]` | BT |
| `[19:16]` | LBN |
| `[15:14]` | SSC |
| `[13]` | HMC |
| `[12:9]` | RES0 |
| `[8:5]` | BAS |
| `[4:3]` | RES0 |
| `[2:1]` | PMC |
| `[0]` | E |

When the E field is zero, all the other fields in the register are ignored.

#### Bits [31:24]

Reserved, **RES0**.

#### BT, bits [23:20]

Breakpoint Type. Possible values are:

| BT | Meaning |
| --- | --- |
| 0b0000 | Unlinked instruction address match. [DBGBVR\<n\>](AArch32-dbgbvrn.md) is the address of an instruction. |
| 0b0001 | As `0b0000`, but linked to a Context matching breakpoint. |
| 0b0010 | Unlinked Context ID match. If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, and either the PE is executing at EL0 with [HCR_EL2](AArch64-hcr_el2.md).TGE set to 1 or the PE is executing at EL2, then [DBGBVR\<n\>](AArch32-dbgbvrn.md).ContextID is compared against [CONTEXTIDR_EL2](AArch64-contextidr_el2.md). Otherwise, [DBGBVR\<n\>](AArch32-dbgbvrn.md).ContextID is compared against [CONTEXTIDR](AArch32-contextidr.md). |
| 0b0011 | As `0b0010` with linking enabled. |
| 0b0100 | Unlinked instruction address mismatch. [DBGBVR\<n\>](AArch32-dbgbvrn.md) is the address of an instruction to be stepped. |
| 0b0101 | As `0b0100`, but linked to a Context matching breakpoint. |
| 0b0110 | Unlinked [CONTEXTIDR](AArch32-contextidr.md) match. [DBGBVR\<n\>](AArch32-dbgbvrn.md).ContextID is a Context ID compared against [CONTEXTIDR](AArch32-contextidr.md). |
| 0b0111 | As `0b0110` with linking enabled. |
| 0b1000 | Unlinked VMID match. [DBGBXVR\<n\>](AArch32-dbgbxvrn.md).VMID is a VMID compared against [VTTBR](AArch32-vttbr.md).VMID. |
| 0b1001 | As `0b1000` with linking enabled. |
| 0b1010 | Unlinked VMID and Context ID match. [DBGBVR\<n\>](AArch32-dbgbvrn.md).ContextID is a Context ID compared against [CONTEXTIDR](AArch32-contextidr.md), and [DBGBXVR\<n\>](AArch32-dbgbxvrn.md).VMID is a VMID compared against [VTTBR](AArch32-vttbr.md).VMID. |
| 0b1011 | As `0b1010` with linking enabled. |
| 0b1100 | Unlinked [CONTEXTIDR_EL2](AArch64-contextidr_el2.md) match. [DBGBXVR\<n\>](AArch32-dbgbxvrn.md).ContextID2 is a Context ID compared against [CONTEXTIDR_EL2](AArch64-contextidr_el2.md). |
| 0b1101 | As `0b1100` with linking enabled. |
| 0b1110 | Unlinked Full Context ID match. [DBGBVR\<n\>](AArch32-dbgbvrn.md).ContextID is compared against [CONTEXTIDR](AArch32-contextidr.md), and [DBGBXVR\<n\>](AArch32-dbgbxvrn.md).ContextID2 is compared against [CONTEXTIDR_EL2](AArch64-contextidr_el2.md). |
| 0b1111 | As `0b1110` with linking enabled. |

For more information on Breakpoints and their constraints, see 'Breakpoint exceptions' and 'Reserved DBGBCR\<n\>.BT values'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### LBN, bits [19:16]

Linked Breakpoint Number. For Linked address matching breakpoints, this specifies the index of the context-matching breakpoint linked to.

For all other breakpoint types, this field is ignored and reads of the register return an **UNKNOWN** value.

This field is ignored when the value of DBGBCR\<n\>.E is 0.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### SSC, bits [15:14]

Security state control. Determines the Security states under which a Breakpoint debug event for breakpoint n is generated. This field must be interpreted along with the HMC and PMC fields, and there are constraints on the permitted values of the {HMC, SSC, PMC} fields.

For more information, see 'Execution conditions for which a breakpoint generates Breakpoint exceptions' and 'Reserved DBGBCR\<n\>.{SSC, HMC, PMC} values'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### HMC, bit [13]

Higher mode control. Determines the debug perspective for deciding when a Breakpoint debug event for breakpoint n is generated. This field must be interpreted along with the SSC and PMC fields, and there are constraints on the permitted values of the {HMC, SSC, PMC} fields. For more information see the SSC, bits [15:14] description.

For more information on the operation of the SSC, HMC, and PMC fields, see 'Execution conditions for which a breakpoint generates Breakpoint exceptions'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [12:9]

Reserved, **RES0**.

#### BAS, bits [8:5]

Byte address select. Defines which halfwords an address-matching breakpoint matches, regardless of the instruction set and Execution state.

The permitted values depend on the breakpoint type.

For Address match breakpoints, the permitted values are:

| BAS | Match instruction at | Constraint for debuggers |
| --- | --- | --- |
| `0b0011` | [DBGBVR\<n\>](AArch32-dbgbvrn.md) | Use for T32 instructions |
| `0b1100` | [DBGBVR\<n\>](AArch32-dbgbvrn.md)+2 | Use for T32 instructions |
| `0b1111` | [DBGBVR\<n\>](AArch32-dbgbvrn.md) | Use for A32 instructions |

All other values are reserved. For more information, see 'Reserved DBGBCR\<n\>.BAS values'.

For more information on using the BAS field in Address Match breakpoints, see 'Using the BAS field in Address Match breakpoints'.

For Address mismatch breakpoints in an AArch32 stage 1 translation regime, the permitted values are:

| BAS | Step instruction at | Constraint for debuggers |
| --- | --- | --- |
| `0b0000` | - | Use for a match anywhere breakpoint |
| `0b0011` | [DBGBVR\<n\>](AArch32-dbgbvrn.md) | Use for T32 instructions |
| `0b1100` | [DBGBVR\<n\>](AArch32-dbgbvrn.md)+2 | Use for T32 instructions |
| `0b1111` | [DBGBVR\<n\>](AArch32-dbgbvrn.md) | Use for A32 instructions |

All other values are reserved. For more information, see 'Reserved DBGBCR\<n\>.BAS values'.

For more information on using the BAS field in address mismatch breakpoints, see 'Using the BAS field in Address Match breakpoints'.

For Context matching breakpoints, this field is **RES1** and ignored.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [4:3]

Reserved, **RES0**.

#### PMC, bits [2:1]

Privilege mode control. Determines the Exception level or levels at which a Breakpoint debug event for breakpoint n is generated. This field must be interpreted along with the SSC and HMC fields, and there are constraints on the permitted values of the {HMC, SSC, PMC} fields. For more information see the DBGBCR\<n\>.SSC description.

For more information on the operation of the SSC, HMC, and PMC fields, see 'Execution conditions for which a breakpoint generates Breakpoint exceptions'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### E, bit [0]

Enable breakpoint [DBGBVR\<n\>](AArch32-dbgbvrn.md). Possible values are:

| E | Meaning |
| --- | --- |
| 0b0 | Breakpoint disabled. |
| 0b1 | Breakpoint enabled. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-15
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0000, CRm = m[3:0], opc2 = 0b101)`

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
        R(t) = DBGBCR(m);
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
        R(t) = DBGBCR(m);
    end;
elsif PSTATE.EL == EL3 then
    if DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        R(t) = DBGBCR(m);
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-15
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0000, CRm = m[3:0], opc2 = 0b101)`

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
        DBGBCR(m) = R(t);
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
        DBGBCR(m) = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        DBGBCR(m) = R(t);
    end;
end;
```
