# DBGDSCRext — Debug Status and Control Register, External View

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dbgdscrext.html)

Main control register for the debug implementation.

### Configuration

AArch32 System register DBGDSCRext bits [31:0] are architecturally mapped to AArch64 System register [MDSCR_EL1[31:0]](AArch64-mdscr_el1.md).

AArch32 System register DBGDSCRext bits [31:29, 27:26, 23:21, 19, 14, 6] are architecturally mapped to External register [EDSCR[31:29, 27:26, 23:21, 19, 14, 6]](ext-edscr.md) when FEAT_AA32EL1 is implemented.

AArch32 System register DBGDSCRext bit [15] is architecturally mapped to AArch32 System register [DBGDSCRint[15]](AArch32-dbgdscrint.md).

AArch32 System register DBGDSCRext bit [12] is architecturally mapped to AArch32 System register [DBGDSCRint[12]](AArch32-dbgdscrint.md).

AArch32 System register DBGDSCRext bits [5:2] are architecturally mapped to AArch32 System register [DBGDSCRint[5:2]](AArch32-dbgdscrint.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGDSCRext are **UNDEFINED**.

This register is required in all implementations.

### Attributes

DBGDSCRext is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | TFO |
| `[30]` | RXfull |
| `[29]` | TXfull |
| `[28]` | RES0 |
| `[27]` | RXO |
| `[26]` | TXU |
| `[25:24]` | RES0 |
| `[23:22]` | INTdis |
| `[21]` | TDA |
| `[20]` | RES0 |
| `[19]` | SC2 |
| `[18]` | NS |
| `[17]` | SPNIDdis |
| `[16]` | SPIDdis |
| `[15]` | MDBGen |
| `[14]` | HDE |
| `[13]` | RES0 |
| `[12]` | UDCCdis |
| `[11:7]` | RES0 |
| `[6]` | ERR |
| `[5:2]` | MOE |
| `[1:0]` | RES0 |

#### TFO, bit [31] when FEAT_TRF is implemented

Trace Filter override. Used for save/restore of [EDSCR](ext-edscr.md).TFO.

When the OS Lock is unlocked, [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When the OS Lock is locked, [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).TFO. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).TFO.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When DBGOSLSR.OSLK == '1', access to this field is **RW**.
- When DBGOSLSR.OSLK == '0', access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### RXfull, bit [30]

DTRRX full. Used for save/restore of [EDSCR](ext-edscr.md).RXfull.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).RXfull. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).RXfull.

Arm deprecates use of this bit other than for save/restore. Use [DBGDSCRint](AArch32-dbgdscrint.md) to access the DTRRX full status.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When DBGOSLSR.OSLK == '1', access to this field is **RW**.
- When DBGOSLSR.OSLK == '0', access to this field is **RO**.

#### TXfull, bit [29]

DTRTX full. Used for save/restore of [EDSCR](ext-edscr.md).TXfull.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).TXfull. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).TXfull.

Arm deprecates use of this bit other than for save/restore. Use [DBGDSCRint](AArch32-dbgdscrint.md) to access the DTRTX full status.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When DBGOSLSR.OSLK == '1', access to this field is **RW**.
- When DBGOSLSR.OSLK == '0', access to this field is **RO**.

#### Bit [28]

Reserved, **RES0**.

#### RXO, bit [27]

Used for save/restore of [EDSCR](ext-edscr.md).RXO.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).RXO. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).RXO.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, if bits [27,6] of the value written to DBGDSCRext are {1,0}, that is, the RXO bit is 1 and the ERR bit is 0, the PE sets [EDSCR](ext-edscr.md).{RXO,ERR} to **UNKNOWN** values.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When DBGOSLSR.OSLK == '1', access to this field is **RW**.
- When DBGOSLSR.OSLK == '0', access to this field is **RO**.

#### TXU, bit [26]

Used for save/restore of [EDSCR](ext-edscr.md).TXU.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).TXU. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).TXU.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, if bits [26,6] of the value written to DBGDSCRext are {1,0}, that is, the TXU bit is 1 and the ERR bit is 0, the PE sets [EDSCR](ext-edscr.md).{TXU,ERR} to **UNKNOWN** values.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When DBGOSLSR.OSLK == '1', access to this field is **RW**.
- When DBGOSLSR.OSLK == '0', access to this field is **RO**.

#### Bits [25:24]

Reserved, **RES0**.

#### INTdis, bits [23:22]

Used for save/restore of [EDSCR](ext-edscr.md).INTdis.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0, software must treat it as UNK/SBZP.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, this field holds the value of [EDSCR](ext-edscr.md).INTdis. Reads and writes of this field are indirect accesses to [EDSCR](ext-edscr.md).INTdis.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'00'`.

Accessing this field has the following behavior:

- When DBGOSLSR.OSLK == '1', access to this field is **RW**.
- When DBGOSLSR.OSLK == '0', access to this field is **RO**.

#### TDA, bit [21]

Used for save/restore of [EDSCR](ext-edscr.md).TDA.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).TDA. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).TDA.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When DBGOSLSR.OSLK == '1', access to this field is **RW**.
- When DBGOSLSR.OSLK == '0', access to this field is **RO**.

#### Bit [20]

Reserved, **RES0**.

#### SC2, bit [19] when FEAT_PCSRv8 is implemented, FEAT_VHE is implemented, and FEAT_PCSRv8p2 is not implemented

Used for save/restore of [EDSCR](ext-edscr.md).SC2.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).SC2. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).SC2.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When DBGOSLSR.OSLK == '1', access to this field is **RW**.
- When DBGOSLSR.OSLK == '0', access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### NS, bit [18]

Non-secure status.

Arm deprecates use of this field.

| NS | Meaning |
| --- | --- |
| 0b0 | Secure state. |
| 0b1 | Non-secure state. |

Access to this field is **RO**.

#### SPNIDdis, bit [17] when EL3 is implemented

Secure privileged profiling disabled status bit.

| SPNIDdis | Meaning |
| --- | --- |
| 0b0 | Profiling allowed in Secure privileged modes. |
| 0b1 | Profiling prohibited in Secure privileged modes. |

This field reads as 0 if any of the following applies, and reads as 1 otherwise:

- FEAT_Debugv8p2 is not implemented and `ExternalSecureNoninvasiveDebugEnabled()` returns TRUE.
- EL3 is using AArch32 and the value of [SDCR](AArch32-sdcr.md).SPME is 1.
- EL3 is using AArch64 and the value of [MDCR_EL3](AArch64-mdcr_el3.md).SPME is 1.

Arm deprecates use of this field.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### SPIDdis, bit [16] when EL3 is implemented

Secure privileged AArch32 invasive self-hosted debug disabled status bit. The value of this bit depends on the value of [SDCR](AArch32-sdcr.md).SPD and the pseudocode function `AArch32.SelfHostedSecurePrivilegedInvasiveDebugEnabled()`.

| SPIDdis | Meaning |
| --- | --- |
| 0b0 | Self-hosted debug enabled in Secure privileged AArch32 modes. |
| 0b1 | Self-hosted debug disabled in Secure privileged AArch32 modes. |

This bit reads as 1 if any of the following is true and reads as 0 otherwise:

- EL3 is using AArch32 and [SDCR](AArch32-sdcr.md).SPD has the value `0b10`.
- EL3 is using AArch64 and [MDCR_EL3](AArch64-mdcr_el3.md).SPD32 has the value `0b10`.
- EL3 is using AArch32, [SDCR](AArch32-sdcr.md).SPD has the value `0b00`, and `AArch32.SelfHostedSecurePrivilegedInvasiveDebugEnabled()` returns FALSE.
- EL3 is using AArch64, [MDCR_EL3](AArch64-mdcr_el3.md).SPD32 has the value `0b00`, and `AArch32.SelfHostedSecurePrivilegedInvasiveDebugEnabled()` returns FALSE.

Arm deprecates use of this field.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### MDBGen, bit [15]

Monitor debug events enable. Enable Breakpoint, Watchpoint, and Vector Catch exceptions.

| MDBGen | Meaning |
| --- | --- |
| 0b0 | Breakpoint, Watchpoint, and Vector Catch exceptions disabled. |
| 0b1 | Breakpoint, Watchpoint, and Vector Catch exceptions enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### HDE, bit [14]

Used for save/restore of [EDSCR](ext-edscr.md).HDE.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).HDE. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).HDE.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When DBGOSLSR.OSLK == '1', access to this field is **RW**.
- When DBGOSLSR.OSLK == '0', access to this field is **RO**.

#### Bit [13]

Reserved, **RES0**.

#### UDCCdis, bit [12]

Traps EL0 accesses to the DCC registers to Undefined mode.

| UDCCdis | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL0 accesses to the [DBGDSCRint](AArch32-dbgdscrint.md), [DBGDTRRXint](AArch32-dbgdtrrxint.md), [DBGDTRTXint](AArch32-dbgdtrtxint.md), [DBGDIDR](AArch32-dbgdidr.md), [DBGDSAR](AArch32-dbgdsar.md), and [DBGDRAR](AArch32-dbgdrar.md) are trapped to Undefined mode. |

> All accesses to these registers are trapped, including LDC and STC accesses to [DBGDTRTXint](AArch32-dbgdtrtxint.md) and [DBGDTRRXint](AArch32-dbgdtrrxint.md), and MRRC accesses to [DBGDSAR](AArch32-dbgdsar.md) and [DBGDRAR](AArch32-dbgdrar.md).

Traps of EL0 accesses to the [DBGDTRRXint](AArch32-dbgdtrrxint.md) and [DBGDTRTXint](AArch32-dbgdtrtxint.md) are ignored in Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bits [11:7]

Reserved, **RES0**.

#### ERR, bit [6]

Used for save/restore of [EDSCR](ext-edscr.md).ERR.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).ERR. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).ERR.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When DBGOSLSR.OSLK == '1', access to this field is **RW**.
- When DBGOSLSR.OSLK == '0', access to this field is **RO**.

#### MOE, bits [5:2]

Method of Entry for debug exception. When a debug exception is taken to an Exception level using AArch32, this field is set to indicate the event that caused the exception:

| MOE | Meaning |
| --- | --- |
| 0b0001 | Breakpoint. |
| 0b0011 | Software breakpoint (BKPT) instruction. |
| 0b0101 | Vector catch. |
| 0b1010 | Watchpoint. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [1:0]

Reserved, **RES0**.

## Access Instructions

Individual fields within this register might have restricted accessibility when the OS Lock is unlocked, [DBGOSLSR](AArch32-dbgoslsr.md).OSLK == 0. See the field descriptions for more detail.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0000, CRm = 0b0010, opc2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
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
    else
        R(t) = DBGDSCRext();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    else
        R(t) = DBGDSCRext();
    end;
elsif PSTATE.EL == EL3 then
    R(t) = DBGDSCRext();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0000, CRm = 0b0010, opc2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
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
    else
        DBGDSCRext() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    else
        DBGDSCRext() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    DBGDSCRext() = R(t);
end;
```
