# DBGBVR<n>_EL1, n = 0 - 63 — Debug Breakpoint Value Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dbgbvrn_el1.html)

Holds a virtual address, or a VMID and/or a context ID, for use in breakpoint matching. Forms breakpoint n together with control register [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).

### Configuration

AArch64 System register DBGBVR\<n\>_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGBVR\<n\>[31:0]](AArch32-dbgbvrn.md).

AArch64 System register DBGBVR\<n\>_EL1 bits [63:32] are architecturally mapped to AArch32 System register [DBGBXVR\<n\>[31:0]](AArch32-dbgbxvrn.md).

AArch64 System register DBGBVR\<n\>_EL1 bits [63:0] are architecturally mapped to External register [DBGBVR\<n\>_EL1[63:0]](ext-dbgbvrn_el1.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DBGBVR\<n\>_EL1 are **UNDEFINED**.

How this register is interpreted depends on the value of [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).BT.

- When [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).BT is `0b000x` or `0b010x`, this register holds a virtual address.
- When [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).BT is `0b001x`, `0b011x`, or `0b110x`, this register holds a Context ID.
- When [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).BT is `0b100x`, this register holds a VMID.
- When [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).BT is `0b101x`, this register holds a VMID and a Context ID.
- When [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).BT is `0b111x`, this register holds two Context ID values.

For other values of [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).BT, this register is **RES0**.

If breakpoint n is not implemented then accesses to this register are **UNDEFINED**.

### Attributes

DBGBVR\<n\>_EL1 is a 64-bit register.

## Field descriptions

### When DBGBCR<n>_EL1.BT IN {'000x'} or (FEAT_BWE is implemented and DBGBCR<n>_EL1.BT IN {'010x'}):

| Bits | Field |
| --- | --- |
| `[63:57]` | RESS[14:8] |
| `[56:53]` | Bits[56:53] |
| `[52:49]` | Bits[52:49] |
| `[48:2]` | VA[48:2] |
| `[1:0]` | RES0 |

#### RESS[14:8], bits [63:57]

Reserved, Sign extended. Software must set all bits in this field to the same value as the most significant bit of the VA field. If all bits in this field are not the same value as the most significant bit of the VA field, then all of the following apply:

- It is **CONSTRAINED UNPREDICTABLE** whether the PE ignores this field when comparing an address.
- If the breakpoint is not context-aware, it is **IMPLEMENTATION DEFINED** whether the value read back in each bit of this field is a copy of the most significant bit of the VA field or the value written.

#### Bits[56:53] when FEAT_LVA3 is implemented

##### VA[56:53], bits [3:0] of bits [56:53]

Extension to VA[48:2]. For more information, see VA[48:2].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

##### RESS[7:4], bits [3:0] of bits [56:53]

Extension to RESS[14:8]. For more information, see RESS[14:8].

#### Bits[52:49] when FEAT_LVA is implemented

##### VA[52:49], bits [3:0] of bits [52:49]

Extension to VA[48:2]. For more information, see VA[48:2].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

##### RESS[3:0], bits [3:0] of bits [52:49]

Extension to RESS[14:8]. For more information, see RESS[14:8].

#### VA[48:2], bits [48:2]

Bits[48:2] of the address value for comparison.

When FEAT_LVA3 is implemented, (VA[56:53]:VA[52:49]) forms the upper part of the address value. If FEAT_LVA3 is not implemented, bits VA[56:53] are part of the RESS field.

When FEAT_LVA is implemented, VA[52:49] forms the upper part of the address value. If FEAT_LVA is not implemented, bits [52:49] are part of the RESS field.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [1:0]

Reserved, **RES0**.

### When DBGBCR<n>_EL1.BT IN {'001x'}:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | ContextID |

#### Bits [63:32]

Reserved, **RES0**.

#### ContextID, bits [31:0]

Context ID value for comparison.

The value is compared against [CONTEXTIDR_EL2](AArch64-contextidr_el2.md) when the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, and either:

- The PE is executing at EL2.
- [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, the PE is executing at EL0, and EL2 is enabled in the current Security state.

Otherwise, the value is compared against [CONTEXTIDR_EL1](AArch64-contextidr_el1.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

### When DBGBCR<n>_EL1.BT IN {'011x'}, EL2 is implemented, and FEAT_Debugv8p1 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | ContextID |

#### Bits [63:32]

Reserved, **RES0**.

#### ContextID, bits [31:0]

Context ID value for comparison against [CONTEXTIDR_EL1](AArch64-contextidr_el1.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

### When DBGBCR<n>_EL1.BT IN {'100x'} and EL2 is implemented:

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:40]` | VMID[15:8] |
| `[39:32]` | VMID[7:0] |
| `[31:0]` | RES0 |

#### Bits [63:48]

Reserved, **RES0**.

#### VMID[15:8], bits [47:40] when FEAT_VMID16 is implemented, VTCR_EL2.VS == '1', and EL2 is using AArch64

Extension to VMID[7:0]. For more information, see DBGBVR\<n\>_EL1.VMID[7:0].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VMID[7:0], bits [39:32]

VMID value for comparison.

The VMID is 8 bits when any of the following are true:

- EL2 is using AArch32.
- [VTCR_EL2](AArch64-vtcr_el2.md).VS is 0.
- FEAT_VMID16 is not implemented.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [31:0]

Reserved, **RES0**.

### When DBGBCR<n>_EL1.BT IN {'101x'} and EL2 is implemented:

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:40]` | VMID[15:8] |
| `[39:32]` | VMID[7:0] |
| `[31:0]` | ContextID |

#### Bits [63:48]

Reserved, **RES0**.

#### VMID[15:8], bits [47:40] when FEAT_VMID16 is implemented, VTCR_EL2.VS == '1', and EL2 is using AArch64

Extension to VMID[7:0]. For more information, see DBGBVR\<n\>_EL1.VMID[7:0].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VMID[7:0], bits [39:32]

VMID value for comparison.

The VMID is 8 bits when any of the following are true:

- EL2 is using AArch32.
- [VTCR_EL2](AArch64-vtcr_el2.md).VS is 0.
- FEAT_VMID16 is not implemented.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### ContextID, bits [31:0]

Context ID value for comparison against [CONTEXTIDR_EL1](AArch64-contextidr_el1.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

### When DBGBCR<n>_EL1.BT IN {'110x'}, EL2 is implemented, and FEAT_Debugv8p1 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | ContextID2 |
| `[31:0]` | RES0 |

#### ContextID2, bits [63:32]

Context ID value for comparison against [CONTEXTIDR_EL2](AArch64-contextidr_el2.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [31:0]

Reserved, **RES0**.

### When DBGBCR<n>_EL1.BT IN {'111x'}, EL2 is implemented, and FEAT_Debugv8p1 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | ContextID2 |
| `[31:0]` | ContextID |

#### ContextID2, bits [63:32]

Context ID value for comparison against [CONTEXTIDR_EL2](AArch64-contextidr_el2.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### ContextID, bits [31:0]

Context ID value for comparison against [CONTEXTIDR_EL1](AArch64-contextidr_el1.md).

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When FEAT_Debugv8p9 is implemented, a PE is permitted to support up to 64 implemented breakpoints.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, DBGBVR<m>_EL1 ; Where m = 0-15
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0000, CRm = m[3:0], op2 = 0b100)`

```asl
let m:integer = UInt(CRm[3:0]);

if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif (!IsFeatureImplemented(FEAT_Debugv8p9) && m >= NUM_BREAKPOINTS) || (IsFeatureImplemented(FEAT_Debugv8p9) && m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16) >= NUM_BREAKPOINTS) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().DBGBVRn_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        if IsFeatureImplemented(FEAT_Debugv8p9) then
            X{64}(t) = DBGBVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16));
        else
            X{64}(t) = DBGBVR_EL1(m);
        end;
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        if IsFeatureImplemented(FEAT_Debugv8p9) then
            X{64}(t) = DBGBVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16));
        else
            X{64}(t) = DBGBVR_EL1(m);
        end;
    end;
elsif PSTATE.EL == EL3 then
    if OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        if IsFeatureImplemented(FEAT_Debugv8p9) then
            X{64}(t) = DBGBVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16));
        else
            X{64}(t) = DBGBVR_EL1(m);
        end;
    end;
end;
```

```asm
MSR DBGBVR<m>_EL1, <Xt> ; Where m = 0-15
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0000, CRm = m[3:0], op2 = 0b100)`

```asl
let m:integer = UInt(CRm[3:0]);

if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif (!IsFeatureImplemented(FEAT_Debugv8p9) && m >= NUM_BREAKPOINTS) || (IsFeatureImplemented(FEAT_Debugv8p9) && m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16) >= NUM_BREAKPOINTS) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().DBGBVRn_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        if IsFeatureImplemented(FEAT_Debugv8p9) then
            DBGBVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16)) = X{64}(t);
        else
            DBGBVR_EL1(m) = X{64}(t);
        end;
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        if IsFeatureImplemented(FEAT_Debugv8p9) then
            DBGBVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16)) = X{64}(t);
        else
            DBGBVR_EL1(m) = X{64}(t);
        end;
    end;
elsif PSTATE.EL == EL3 then
    if OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        if IsFeatureImplemented(FEAT_Debugv8p9) then
            DBGBVR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16)) = X{64}(t);
        else
            DBGBVR_EL1(m) = X{64}(t);
        end;
    end;
end;
```
