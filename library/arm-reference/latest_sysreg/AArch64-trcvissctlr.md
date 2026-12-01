# TRCVISSCTLR — Trace ViewInst Start/Stop Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-trcvissctlr.html)

Use this to select, or read, the Single Address Comparators for the ViewInst start/stop function.

### Configuration

AArch64 System register TRCVISSCTLR bits [31:0] are architecturally mapped to External register [TRCVISSCTLR[31:0]](ext-trcvissctlr.md).

This register is present only when FEAT_ETE is implemented, System register access to the trace unit registers is implemented, and UInt(TRCIDR4.NUMACPAIRS) > 0. Otherwise, direct accesses to TRCVISSCTLR are **UNDEFINED**.

### Attributes

TRCVISSCTLR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | STOP[15] |
| `[30]` | STOP[14] |
| `[29]` | STOP[13] |
| `[28]` | STOP[12] |
| `[27]` | STOP[11] |
| `[26]` | STOP[10] |
| `[25]` | STOP[9] |
| `[24]` | STOP[8] |
| `[23]` | STOP[7] |
| `[22]` | STOP[6] |
| `[21]` | STOP[5] |
| `[20]` | STOP[4] |
| `[19]` | STOP[3] |
| `[18]` | STOP[2] |
| `[17]` | STOP[1] |
| `[16]` | STOP[0] |
| `[15]` | START[15] |
| `[14]` | START[14] |
| `[13]` | START[13] |
| `[12]` | START[12] |
| `[11]` | START[11] |
| `[10]` | START[10] |
| `[9]` | START[9] |
| `[8]` | START[8] |
| `[7]` | START[7] |
| `[6]` | START[6] |
| `[5]` | START[5] |
| `[4]` | START[4] |
| `[3]` | START[3] |
| `[2]` | START[2] |
| `[1]` | START[1] |
| `[0]` | START[0] |

#### Bits [63:32]

Reserved, **RES0**.

#### STOP[<m>], bit [m+16], for m = 15 to 0

Selects whether Single Address Comparator \<m\> is used with the ViewInst start/stop function for the purpose of stopping trace.

| STOP[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The Single Address Comparator \<m\> is not selected as a stop resource. |
| 0b1 | The Single Address Comparator \<m\> is selected as a stop resource. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR4.NUMACPAIRS) * 2, access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

#### START[<m>], bit [m], for m = 15 to 0

Selects whether Single Address Comparator \<m\> is used with the ViewInst start/stop function for the purpose of starting trace.

| START[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The Single Address Comparator \<m\> is not selected as a start resource. |
| 0b1 | The Single Address Comparator \<m\> is selected as a start resource. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR4.NUMACPAIRS) * 2, access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

## Access Instructions

Must be programmed if [TRCIDR4](AArch64-trcidr4.md).NUMACPAIRS > `0b0000`.

For any 2 comparators selected for the ViewInst start/stop function, the comparator containing the lower address must be a lower numbered comparator.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TRCVISSCTLR
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b0000, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && UInt(TRCIDR4().NUMACPAIRS) > 0) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if CPACR_EL1().TTA == '1' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCVISSCTLR();
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCVISSCTLR();
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TTA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCVISSCTLR();
    end;
end;
```

```asm
MSR TRCVISSCTLR, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b0000, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && UInt(TRCIDR4().NUMACPAIRS) > 0) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if CPACR_EL1().TTA == '1' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().TRC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        TRCVISSCTLR() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        TRCVISSCTLR() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TTA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        TRCVISSCTLR() = X{64}(t);
    end;
end;
```
