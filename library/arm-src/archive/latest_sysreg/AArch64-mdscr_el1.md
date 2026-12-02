# MDSCR_EL1 — Monitor Debug System Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mdscr_el1.html)

Main control register for the debug implementation.

### Configuration

AArch64 System register MDSCR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGDSCRext[31:0]](AArch32-dbgdscrext.md).

AArch64 System register MDSCR_EL1 bit [15] is architecturally mapped to AArch32 System register [DBGDSCRint[15]](AArch32-dbgdscrint.md).

AArch64 System register MDSCR_EL1 bit [12] is architecturally mapped to AArch32 System register [DBGDSCRint[12]](AArch32-dbgdscrint.md).

AArch64 System register MDSCR_EL1 bits [5:2] are architecturally mapped to AArch32 System register [DBGDSCRint[5:2]](AArch32-dbgdscrint.md).

AArch64 System register MDSCR_EL1 bits [31:29, 27:26, 23:21, 19, 14, 6] are architecturally mapped to External register [EDSCR[31:29, 27:26, 23:21, 19, 14, 6]](ext-edscr.md) when FEAT_AA64 is implemented.

AArch64 System register MDSCR_EL1 bits [35, 33] are architecturally mapped to External register [EDSCR2[3, 1]](ext-edscr2.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to MDSCR_EL1 are **UNDEFINED**.

### Attributes

MDSCR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:51]` | RES0 |
| `[50]` | EnSTEPOP |
| `[49:36]` | RES0 |
| `[35]` | EHBWE |
| `[34]` | EnSPM |
| `[33]` | TTA |
| `[32]` | EMBWE |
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
| `[18:16]` | RAZ/WI |
| `[15]` | MDE |
| `[14]` | HDE |
| `[13]` | KDE |
| `[12]` | TDCC |
| `[11:7]` | RES0 |
| `[6]` | ERR |
| `[5:1]` | RES0 |
| `[0]` | SS |

#### Bits [63:51]

Reserved, **RES0**.

#### EnSTEPOP, bit [50] when FEAT_STEP2 is implemented

Software step control bit. Enable execution from [MDSTEPOP_EL1](AArch64-mdstepop_el1.md). Permitted values are:

| EnSTEPOP | Meaning |
| --- | --- |
| 0b0 | Execution from [MDSTEPOP_EL1](AArch64-mdstepop_el1.md) is disabled. |
| 0b1 | Execution from [MDSTEPOP_EL1](AArch64-mdstepop_el1.md) is not disabled by this control. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [49:36]

Reserved, **RES0**.

#### EHBWE, bit [35] when FEAT_Debugv8p9 is implemented

Extended Halting Breakpoint and Watchpoint Enable. Used for save/restore of [EDSCR2](ext-edscr2.md).EHBWE.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 0, software must treat this field as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this field holds the value of [EDSCR2](ext-edscr2.md).EHBWE. Reads and writes of this field are indirect accesses to [EDSCR2](ext-edscr2.md).EHBWE.

It is **IMPLEMENTATION DEFINED** whether this field is implemented or is **RES0** when 16 or fewer breakpoints are implemented, 16 or fewer watchpoints are implemented, and [MDSELR_EL1](AArch64-mdselr_el1.md) is implemented as RAZ/WI.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### EnSPM, bit [34] when FEAT_SPMU is implemented

Enable access to System PMU registers. When disabled, accesses to System PMU registers generate a trap to EL1.

| EnSPM | Meaning |
| --- | --- |
| 0b0 | Accesses of the specified System PMU registers at EL0 are trapped to EL1, unless the instruction generates a higher priority exception. |
| 0b1 | Accesses of the specified System PMU registers are not trapped by this mechanism. |

In AArch64 state, the instructions affected by this control are: `MRS` and `MSR` accesses to [SPMCNTENCLR_EL0](AArch64-spmcntenclr_el0.md), [SPMCNTENSET_EL0](AArch64-spmcntenset_el0.md), [SPMCR_EL0](AArch64-spmcr_el0.md), [SPMEVCNTR\<n\>_EL0](AArch64-spmevcntrn_el0.md), [SPMEVFILT2R\<n\>_EL0](AArch64-spmevfilt2rn_el0.md), [SPMEVFILTR\<n\>_EL0](AArch64-spmevfiltrn_el0.md), [SPMEVTYPER\<n\>_EL0](AArch64-spmevtypern_el0.md), [SPMOVSCLR_EL0](AArch64-spmovsclr_el0.md), [SPMOVSSET_EL0](AArch64-spmovsset_el0.md), and [SPMSELR_EL0](AArch64-spmselr_el0.md).

Unless the instruction generates a higher priority exception:

- If EL2 is implemented and enabled in the current Security state, and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, then trapped instructions generate an exception to EL2.
- Otherwise, trapped instructions generate an exception to EL1.

Trapped instructions are reported using EC syndrome value `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TTA, bit [33] when FEAT_TRBE_EXT is implemented or FEAT_ETEv1p3 is implemented

Trap Trace Accesses. Used for save/restore of [EDSCR2](ext-edscr2.md).TTA.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 0, software must treat this field as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK is 1, this field holds the value of [EDSCR2](ext-edscr2.md).TTA. Reads and writes of this field are indirect accesses to [EDSCR2](ext-edscr2.md).TTA.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### EMBWE, bit [32] when FEAT_Debugv8p9 is implemented

Extended Monitor Breakpoint and Watchpoint Enable. Enables use of additional breakpoints or watchpoints.

| EMBWE | Meaning |
| --- | --- |
| 0b0 | Breakpoint and Watchpoint exceptions are disabled for each breakpoint \<n\> and watchpoint \<n\>, where n is greater than or equal to 16.<br>The Effective value of [MDSELR_EL1](AArch64-mdselr_el1.md).BANK is zero at EL1. |
| 0b1 | Breakpoint and Watchpoint exceptions are not affected by this mechanism.<br>The Effective value of [MDSELR_EL1](AArch64-mdselr_el1.md).BANK is not affected by this field. |

It is **IMPLEMENTATION DEFINED** whether this field is implemented or is **RES0** when 16 or fewer breakpoints are implemented, 16 or fewer watchpoints are implemented, and [MDSELR_EL1](AArch64-mdselr_el1.md) is implemented as RAZ/WI.

This field is ignored by the PE and treated as zero when any of the following are true:

- EL3 is implemented and [MDCR_EL3](AArch64-mdcr_el3.md).EBWE is 0.
- EL2 is implemented and enabled in the current Security state, and [MDCR_EL2](AArch64-mdcr_el2.md).EBWE is 0.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TFO, bit [31] when FEAT_TRF is implemented

Trace Filter override. Used for save/restore of [EDSCR](ext-edscr.md).TFO.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).TFO. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).TFO.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '1', access to this field is **RW**.
- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### RXfull, bit [30]

Used for save/restore of [EDSCR](ext-edscr.md).RXfull.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).RXfull. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).RXfull.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '1', access to this field is **RW**.
- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.

#### TXfull, bit [29]

Used for save/restore of [EDSCR](ext-edscr.md).TXfull.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).TXfull. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).TXfull.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '1', access to this field is **RW**.
- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.

#### Bit [28]

Reserved, **RES0**.

#### RXO, bit [27]

Used for save/restore of [EDSCR](ext-edscr.md).RXO.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).RXO. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).RXO.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, if bits [27,6] of the value written to MDSCR_EL1 are {1,0}, that is, the RXO bit is 1 and the ERR bit is 0, the PE sets [EDSCR](ext-edscr.md).{RXO,ERR} to **UNKNOWN** values.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '1', access to this field is **RW**.
- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.

#### TXU, bit [26]

Used for save/restore of [EDSCR](ext-edscr.md).TXU.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).TXU. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).TXU.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, if bits [26,6] of the value written to MDSCR_EL1 are {1,0}, that is, the TXU bit is 1 and the ERR bit is 0, the PE sets [EDSCR](ext-edscr.md).{TXU,ERR} to **UNKNOWN** values.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '1', access to this field is **RW**.
- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.

#### Bits [25:24]

Reserved, **RES0**.

#### INTdis, bits [23:22]

Used for save/restore of [EDSCR](ext-edscr.md).INTdis.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, this field holds the value of [EDSCR](ext-edscr.md).INTdis. Reads and writes of this field are indirect accesses to [EDSCR](ext-edscr.md).INTdis.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'00'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '1', access to this field is **RW**.
- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.

#### TDA, bit [21]

Used for save/restore of [EDSCR](ext-edscr.md).TDA.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).TDA. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).TDA.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '1', access to this field is **RW**.
- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.

#### Bit [20]

Reserved, **RES0**.

#### SC2, bit [19] when FEAT_PCSRv8 is implemented, FEAT_VHE is implemented, and FEAT_PCSRv8p2 is not implemented

Used for save/restore of [EDSCR](ext-edscr.md).SC2.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).SC2. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).SC2.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '1', access to this field is **RW**.
- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [18:16]

Reserved, RAZ/WI.

Hardware must implement this field as RAZ/WI. Software must not rely on the register reading as zero, and must use a read-modify-write sequence to write to the register.

#### MDE, bit [15]

Monitor debug events. Enable Breakpoint, Watchpoint, and Vector Catch exceptions.

| MDE | Meaning |
| --- | --- |
| 0b0 | Breakpoint, Watchpoint, and Vector Catch exceptions disabled. |
| 0b1 | Breakpoint, Watchpoint, and Vector Catch exceptions enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### HDE, bit [14]

Used for save/restore of [EDSCR](ext-edscr.md).HDE.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).HDE. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).HDE.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '1', access to this field is **RW**.
- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.

#### KDE, bit [13]

Local (kernel) debug enable. If EL<sub>D</sub> is using AArch64, enable debug exceptions within EL<sub>D</sub>. Permitted values are:

| KDE | Meaning |
| --- | --- |
| 0b0 | Debug exceptions, other than Breakpoint Instruction exceptions, disabled within EL<sub>D</sub>. |
| 0b1 | All debug exceptions enabled within EL<sub>D</sub>. |

**RES0** if EL<sub>D</sub> is using AArch32.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### TDCC, bit [12]

Traps EL0 accesses to the Debug Communication Channel (DCC) registers to EL1, or to EL2 when it is implemented and enabled for the current Security state and [HCR_EL2](AArch64-hcr_el2.md).TGE is 1, from both Execution states, as follows:

- In AArch64 state, MRS or MSR accesses to the following DCC System registers are trapped, reported using EC syndrome value `0x18`:
  - If not in Debug state, [MDCCSR_EL0](AArch64-mdccsr_el0.md), [DBGDTR_EL0](AArch64-dbgdtr_el0.md), [DBGDTRTX_EL0](AArch64-dbgdtrtx_el0.md), and [DBGDTRRX_EL0](AArch64-dbgdtrrx_el0.md).
- It is **CONSTRAINED UNPREDICTABLE** whether AArch64 MRS or MSR accesses to [MDCCSR_EL0](AArch64-mdccsr_el0.md) are trapped in Debug state.
- AArch64 MRS or MSR accesses to [DBGDTR_EL0](AArch64-dbgdtr_el0.md), [DBGDTRTX_EL0](AArch64-dbgdtrtx_el0.md), and [DBGDTRRX_EL0](AArch64-dbgdtrrx_el0.md) are not trapped in Debug state.
- In AArch32 state, MRC or MCR accesses to the following registers are trapped, reported using EC syndrome value `0x05`.
  - [DBGDSAR](AArch32-dbgdsar.md), [DBGDRAR](AArch32-dbgdrar.md).
  - If not in Debug state, [DBGDSCRint](AArch32-dbgdscrint.md), [DBGDIDR](AArch32-dbgdidr.md), [DBGDTRRXint](AArch32-dbgdtrrxint.md), and [DBGDTRTXint](AArch32-dbgdtrtxint.md).
- It is **CONSTRAINED UNPREDICTABLE** whether AArch32 MRC or MCR accesses to [DBGDSCRint](AArch32-dbgdscrint.md) and [DBGDIDR](AArch32-dbgdidr.md) are trapped in Debug state.
- AArch32 MRC or MCR accesses to [DBGDTRRXint](AArch32-dbgdtrrxint.md) and [DBGDTRTXint](AArch32-dbgdtrtxint.md) are not trapped in Debug state.
- In AArch32 state, LDC access to [DBGDTRRXint](AArch32-dbgdtrrxint.md) and STC access to [DBGDTRTXint](AArch32-dbgdtrtxint.md) are trapped, reported using EC syndrome value `0x06`.
- In AArch32 state, MRRC accesses to [DBGDSAR](AArch32-dbgdsar.md) and [DBGDRAR](AArch32-dbgdrar.md) are trapped, reported using EC syndrome value `0x0C`.

| TDCC | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | EL0 using AArch64: EL0 accesses to the AArch64 DCC System registers are trapped.<br>EL0 using AArch32: EL0 accesses to the AArch32 DCC System registers are trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [11:7]

Reserved, **RES0**.

#### ERR, bit [6]

Used for save/restore of [EDSCR](ext-edscr.md).ERR.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 0, software must treat this bit as UNK/SBZP.

When [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK == 1, this bit holds the value of [EDSCR](ext-edscr.md).ERR. Reads and writes of this bit are indirect accesses to [EDSCR](ext-edscr.md).ERR.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When OSLSR_EL1.OSLK == '1', access to this field is **RW**.
- When OSLSR_EL1.OSLK == '0', access to this field is **RO**.

#### Bits [5:1]

Reserved, **RES0**.

#### SS, bit [0]

Software step control bit. If EL<sub>D</sub> is using AArch64, enable Software step. Permitted values are:

| SS | Meaning |
| --- | --- |
| 0b0 | Software step disabled |
| 0b1 | Software step enabled. |

**RES0** if EL<sub>D</sub> is using AArch32.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MDSCR_EL1
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0000, CRm = 0b0010, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().MDSCR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x158);
    else
        X{64}(t) = MDSCR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = MDSCR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = MDSCR_EL1();
end;
```

```asm
MSR MDSCR_EL1, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0000, CRm = 0b0010, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().MDSCR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x158) = X{64}(t);
    else
        MDSCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        MDSCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    MDSCR_EL1() = X{64}(t);
end;
```
