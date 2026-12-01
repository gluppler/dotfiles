# DBGWCR<n>_EL1, n = 0 - 63 — Debug Watchpoint Control Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dbgwcrn_el1.html)

Holds control information for a watchpoint. Forms watchpoint n together with value register [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md).

### Configuration

AArch64 System register DBGWCR\<n\>_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGWCR\<n\>[31:0]](AArch32-dbgwcrn.md).

AArch64 System register DBGWCR\<n\>_EL1 bits [31:0] are architecturally mapped to External register [DBGWCR\<n\>_EL1[31:0]](ext-dbgwcrn_el1.md).

AArch64 System register DBGWCR\<n\>_EL1 bits [63:32] are architecturally mapped to External register [DBGWCR\<n\>_EL1[63:32]](ext-dbgwcrn_el1.md) when FEAT_Debugv8p9 is implemented.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DBGWCR\<n\>_EL1 are **UNDEFINED**.

If watchpoint n is not implemented then accesses to this register are **UNDEFINED**.

### Attributes

DBGWCR\<n\>_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:30]` | LBNX |
| `[29]` | SSCE |
| `[28:24]` | MASK |
| `[23]` | RES0 |
| `[22]` | WT2 |
| `[21]` | RES0 |
| `[20]` | WT |
| `[19:16]` | LBN |
| `[15:14]` | SSC |
| `[13]` | HMC |
| `[12:5]` | BAS |
| `[4:3]` | LSC |
| `[2:1]` | PAC |
| `[0]` | E |

#### Bits [63:32]

Reserved, **RES0**.

#### LBNX, bits [31:30] when FEAT_Debugv8p9 is implemented

Linked Breakpoint Number.

For Linked data address watchpoints, with DBGWCR\<n\>_EL1.LBN, specifies the index of the breakpoint linked to.

For all other watchpoint types, this field is ignored and reads of the register return an **UNKNOWN** value.

This field extends DBGWCR\<n\>_EL1.LBN to support up to 64 implemented breakpoints.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SSCE, bit [29] when FEAT_RME is implemented

Security State Control Extended.

The fields that indicate when the watchpoint can be generated are: HMC, PAC, SSC, and SSCE. These fields must be considered in combination, and the values that are permitted for these fields are constrained.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### MASK, bits [28:24]

Address Mask. Only address ranges up to 2GB can be watched using a single mask.

| MASK | Meaning |
| --- | --- |
| 0b00000 | No mask. |
| 0b00011..0b11111 | Number of address bits masked. |

All other values are reserved.

Indicates the number of masked address bits, from `0b00011` masking 3 address bits (`0x00000007` mask for address) to `0b11111` masking 31 address bits (`0x7FFFFFFF` mask for address).

If programmed with a reserved value, the watchpoint behaves as if one of the following:

- DBGWCR\<n\>_EL1.MASK has been programmed with a defined value, which might be `0b00000` (no mask), other than for a direct read of DBGWCR\<n\>_EL1.
- The watchpoint is disabled.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [23]

Reserved, **RES0**.

#### WT2, bit [22] when FEAT_BWE2 is implemented

Watchpoint Type 2. With DBGWCR\<n\>_EL1.WT, specifies watchpoint type.

| WT2 | Meaning |
| --- | --- |
| 0b0 | Watchpoint n is an address match watchpoint. |
| 0b1 | Watchpoint n is an address mismatch watchpoint. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [21]

Reserved, **RES0**.

#### WT, bit [20]

Watchpoint type. Possible values are:

| WT | Meaning |
| --- | --- |
| 0b0 | Unlinked watchpoint. |
| 0b1 | Linked watchpoint. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### LBN, bits [19:16]

Linked Breakpoint Number.

For Linked data address watchpoints, with DBGWCR\<n\>_EL1.LBNX when implemented, specifies the index of the breakpoint linked to.

For all other watchpoint types, this field is ignored and reads of the register return an **UNKNOWN** value.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### SSC, bits [15:14]

Security state control. Determines the Security states under which a Watchpoint debug event for watchpoint n is generated.

The fields that indicate when the watchpoint can be generated are: HMC, PAC, SSC, and SSCE. These fields must be considered in combination, and the values that are permitted for these fields are constrained.

For more information on the operation of these fields, see 'Execution conditions for which a watchpoint generates Watchpoint exceptions'.

For more information on the effect of programming the fields to a reserved value, see 'Reserved DBGWCR\<n\>_EL1.{SSC, HMC, PAC} values'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### HMC, bit [13]

Higher mode control. Determines the debug perspective for deciding when a Watchpoint debug event for watchpoint n is generated.

The fields that indicate when the watchpoint can be generated are: HMC, PAC, SSC, and SSCE. These fields must be considered in combination, and the values that are permitted for these fields are constrained.

For more information on the operation of these fields, see 'Execution conditions for which a watchpoint generates Watchpoint exceptions'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### BAS, bits [12:5]

Byte address select. Each bit of this field selects whether a byte from within the word or doubleword addressed by [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) is being watched.

| BAS | Description |
| --- | --- |
| xxxxxxx1 | Match byte at [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) |
| xxxxxx1x | Match byte at [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) + 1 |
| xxxxx1xx | Match byte at [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) + 2 |
| xxxx1xxx | Match byte at [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) + 3 |

In cases where [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) addresses a doubleword:

| BAS | Description, if [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md)[2] == 0 |
| --- | --- |
| xxx1xxxx | Match byte at [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) + 4 |
| xx1xxxxx | Match byte at [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) + 5 |
| x1xxxxxx | Match byte at [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) + 6 |
| 1xxxxxxx | Match byte at [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md) + 7 |

If [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md)[2] == 1, only BAS[3:0] are used and BAS[7:4] are ignored. Arm deprecates setting [DBGWVR\<n\>_EL1](AArch64-dbgwvrn_el1.md)[2] == 1.

The valid values for BAS are nonzero binary numbers all of whose set bits are contiguous. All other values are reserved and must not be used by software. See 'Reserved DBGWCR\<n\>_EL1.BAS values'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### LSC, bits [4:3]

Load/store control. This field enables watchpoint matching on the type of access being made. Possible values of this field are:

| LSC | Meaning |
| --- | --- |
| 0b01 | Match instructions that load from a watchpointed address. |
| 0b10 | Match instructions that store to a watchpointed address. |
| 0b11 | Match instructions that load from or store to a watchpointed address. |

All other values are reserved, but must behave as if the watchpoint is disabled. Software must not rely on this property as the behavior of reserved values might change in a future revision of the architecture.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### PAC, bits [2:1]

Privilege of access control. Determines the Exception level or levels at which a Watchpoint debug event for watchpoint n is generated.

The fields that indicate when the watchpoint can be generated are: HMC, PAC, SSC, and SSCE. These fields must be considered in combination, and the values that are permitted for these fields are constrained.

For more information on the operation of these fields, see 'Execution conditions for which a watchpoint generates Watchpoint exceptions'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### E, bit [0]

Enable watchpoint n.

| E | Meaning |
| --- | --- |
| 0b0 | Watchpoint n disabled. |
| 0b1 | Watchpoint n enabled. |

This field is ignored by the PE and treated as zero when all of the following are true:

- Any of the following are true:
  - `HaltOnBreakpointOrWatchpoint()` is FALSE and the Effective value of [MDSCR_EL1](AArch64-mdscr_el1.md).EMBWE is 0.
  - `HaltOnBreakpointOrWatchpoint()` is TRUE and the Effective value of [EDSCR2](ext-edscr2.md).EHBWE is 0.
- FEAT_Debugv8p9 is implemented.
- n >= 16.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When FEAT_Debugv8p9 is implemented, a PE is permitted to support up to 64 implemented watchpoints.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, DBGWCR<m>_EL1 ; Where m = 0-15
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0000, CRm = m[3:0], op2 = 0b111)`

```asl
let m:integer = UInt(CRm[3:0]);

if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif (!IsFeatureImplemented(FEAT_Debugv8p9) && m >= NUM_WATCHPOINTS) || (IsFeatureImplemented(FEAT_Debugv8p9) && m + (UInt(MDSELR_EL1().BANK) * 16) >= NUM_WATCHPOINTS) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().DBGWCRn_EL1 == '1' then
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
            X{64}(t) = DBGWCR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16));
        else
            X{64}(t) = DBGWCR_EL1(m);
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
            X{64}(t) = DBGWCR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16));
        else
            X{64}(t) = DBGWCR_EL1(m);
        end;
    end;
elsif PSTATE.EL == EL3 then
    if OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        if IsFeatureImplemented(FEAT_Debugv8p9) then
            X{64}(t) = DBGWCR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16));
        else
            X{64}(t) = DBGWCR_EL1(m);
        end;
    end;
end;
```

```asm
MSR DBGWCR<m>_EL1, <Xt> ; Where m = 0-15
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0000, CRm = m[3:0], op2 = 0b111)`

```asl
let m:integer = UInt(CRm[3:0]);

if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif (!IsFeatureImplemented(FEAT_Debugv8p9) && m >= NUM_WATCHPOINTS) || (IsFeatureImplemented(FEAT_Debugv8p9) && m + (UInt(MDSELR_EL1().BANK) * 16) >= NUM_WATCHPOINTS) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().DBGWCRn_EL1 == '1' then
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
            DBGWCR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16)) = X{64}(t);
        else
            DBGWCR_EL1(m) = X{64}(t);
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
            DBGWCR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16)) = X{64}(t);
        else
            DBGWCR_EL1(m) = X{64}(t);
        end;
    end;
elsif PSTATE.EL == EL3 then
    if OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        if IsFeatureImplemented(FEAT_Debugv8p9) then
            DBGWCR_EL1(m + (UInt(EffectiveMDSELR_EL1_BANK()) * 16)) = X{64}(t);
        else
            DBGWCR_EL1(m) = X{64}(t);
        end;
    end;
end;
```
