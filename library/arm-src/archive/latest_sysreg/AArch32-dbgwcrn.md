# DBGWCR<n>, n = 0 - 15 — Debug Watchpoint Control Registers

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dbgwcrn.html)

Holds control information for a watchpoint. Forms watchpoint n together with value register [DBGWVR\<n\>](AArch32-dbgwvrn.md).

### Configuration

AArch32 System register DBGWCR\<n\> bits [31:0] are architecturally mapped to AArch64 System register [DBGWCR\<n\>_EL1[31:0]](AArch64-dbgwcrn_el1.md).

AArch32 System register DBGWCR\<n\> bits [31:0] are architecturally mapped to External register [DBGWCR\<n\>_EL1[31:0]](ext-dbgwcrn_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGWCR\<n\> are **UNDEFINED**.

If watchpoint n is not implemented then accesses to this register are **UNDEFINED**.

### Attributes

DBGWCR\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:29]` | RES0 |
| `[28:24]` | MASK |
| `[23:21]` | RES0 |
| `[20]` | WT |
| `[19:16]` | LBN |
| `[15:14]` | SSC |
| `[13]` | HMC |
| `[12:5]` | BAS |
| `[4:3]` | LSC |
| `[2:1]` | PAC |
| `[0]` | E |

When the E field is zero, all the other fields in the register are ignored.

#### Bits [31:29]

Reserved, **RES0**.

#### MASK, bits [28:24]

Address Mask. Only objects up to 2GB can be watched using a single mask.

| MASK | Meaning |
| --- | --- |
| 0b00000 | No mask. |
| 0b00011..0b11111 | Number of address bits masked. |

All other values are reserved.

Indicates the number of masked address bits, from `0b00011` masking 3 address bits (`0x00000007` mask for address) to `0b11111` masking 31 address bits (`0x7FFFFFFF` mask for address).

If programmed with a reserved value, the watchpoint behaves as if either:

- DBGWCR\<n\>.MASK has been programmed with a defined value, which might be 0 (no mask), other than for a direct read of DBGWCR\<n\>.
- The watchpoint is disabled.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [23:21]

Reserved, **RES0**.

#### WT, bit [20]

Watchpoint type. Possible values are:

| WT | Meaning |
| --- | --- |
| 0b0 | Unlinked data address match. |
| 0b1 | Linked data address match. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### LBN, bits [19:16]

Linked Breakpoint Number. For Linked data address watchpoints, this specifies the index of the context-matching breakpoint linked to.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### SSC, bits [15:14]

Security state control. Determines the Security states under which a Watchpoint debug event for watchpoint n is generated. This field must be interpreted along with the HMC and PAC fields.

For more information, see 'Execution conditions for which a watchpoint generates Watchpoint exceptions', and 'Reserved DBGWCR\<n\>.{SSC, HMC, PAC} values'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### HMC, bit [13]

Higher mode control. Determines the debug perspective for deciding when a Watchpoint debug event for watchpoint n is generated. This field must be interpreted along with the SSC and PAC fields.

For more information on the operation of the SSC, HMC, and PAC fields, see 'Execution conditions for which a watchpoint generates Watchpoint exceptions'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### BAS, bits [12:5]

Byte address select. Each bit of this field selects whether a byte from within the word or doubleword addressed by [DBGWVR\<n\>](AArch32-dbgwvrn.md) is being watched.

| BAS | Description |
| --- | --- |
| `0bxxxxxxx1` | Match byte at [DBGWVR\<n\>](AArch32-dbgwvrn.md) |
| `0bxxxxxx1x` | Match byte at [DBGWVR\<n\>](AArch32-dbgwvrn.md)+1 |
| `0bxxxxx1xx` | Match byte at [DBGWVR\<n\>](AArch32-dbgwvrn.md)+2 |
| `0bxxxx1xxx` | Match byte at [DBGWVR\<n\>](AArch32-dbgwvrn.md)+3 |

In cases where [DBGWVR\<n\>](AArch32-dbgwvrn.md) addresses a doubleword:

| BAS | Description, if [DBGWVR\<n\>](AArch32-dbgwvrn.md)[2] == 0 |
| --- | --- |
| `0bxxx1xxxx` | Match byte at [DBGWVR\<n\>](AArch32-dbgwvrn.md)+4 |
| `0bxx1xxxxx` | Match byte at [DBGWVR\<n\>](AArch32-dbgwvrn.md)+5 |
| `0bx1xxxxxx` | Match byte at [DBGWVR\<n\>](AArch32-dbgwvrn.md)+6 |
| `0b1xxxxxxx` | Match byte at [DBGWVR\<n\>](AArch32-dbgwvrn.md)+7 |

If [DBGWVR\<n\>](AArch32-dbgwvrn.md)[2] == 1, only BAS[3:0] are used and BAS[7:4] are ignored. Arm deprecates setting [DBGWVR\<n\>](AArch32-dbgwvrn.md)[2] == 1.

The valid values for BAS are nonzero binary numbers all of whose set bits are contiguous. All other values are reserved and must not be used by software. See 'Reserved DBGWCR\<n\>.BAS values'.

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

Privilege of access control. Determines the Exception level or levels at which a Watchpoint debug event for watchpoint n is generated. This field must be interpreted along with the SSC and HMC fields.

For more information on the operation of the SSC, HMC, and PAC fields, see 'Execution conditions for which a watchpoint generates Watchpoint exceptions'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### E, bit [0]

Enable watchpoint n. Possible values are:

| E | Meaning |
| --- | --- |
| 0b0 | Watchpoint disabled. |
| 0b1 | Watchpoint enabled. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-15
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0000, CRm = m[3:0], opc2 = 0b111)`

```asl
let m:integer = UInt(CRm[3:0]);

if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif m >= NUM_WATCHPOINTS then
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
        R(t) = DBGWCR(m);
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
        R(t) = DBGWCR(m);
    end;
elsif PSTATE.EL == EL3 then
    if DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        R(t) = DBGWCR(m);
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-15
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0000, CRm = m[3:0], opc2 = 0b111)`

```asl
let m:integer = UInt(CRm[3:0]);

if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif m >= NUM_WATCHPOINTS then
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
        DBGWCR(m) = R(t);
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
        DBGWCR(m) = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if DBGOSLSR().OSLK == '0' && HaltingAllowed() && EDSCR().TDA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        DBGWCR(m) = R(t);
    end;
end;
```
