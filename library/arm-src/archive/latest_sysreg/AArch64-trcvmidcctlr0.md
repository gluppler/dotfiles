# TRCVMIDCCTLR0 — Trace Virtual Context Identifier Comparator Control Register 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-trcvmidcctlr0.html)

Virtual Context Identifier Comparator mask values for the [TRCVMIDCVR\<n\>](AArch64-trcvmidcvrn.md) registers, where n=0-3.

### Configuration

AArch64 System register TRCVMIDCCTLR0 bits [31:0] are architecturally mapped to External register [TRCVMIDCCTLR0[31:0]](ext-trcvmidcctlr0.md).

This register is present only when FEAT_ETE is implemented, System register access to the trace unit registers is implemented, UInt(TRCIDR4.NUMVMIDC) > 0x0, and UInt(TRCIDR2.VMIDSIZE) > 0. Otherwise, direct accesses to TRCVMIDCCTLR0 are **UNDEFINED**.

### Attributes

TRCVMIDCCTLR0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | COMP3[7] |
| `[30]` | COMP3[6] |
| `[29]` | COMP3[5] |
| `[28]` | COMP3[4] |
| `[27]` | COMP3[3] |
| `[26]` | COMP3[2] |
| `[25]` | COMP3[1] |
| `[24]` | COMP3[0] |
| `[23]` | COMP2[7] |
| `[22]` | COMP2[6] |
| `[21]` | COMP2[5] |
| `[20]` | COMP2[4] |
| `[19]` | COMP2[3] |
| `[18]` | COMP2[2] |
| `[17]` | COMP2[1] |
| `[16]` | COMP2[0] |
| `[15]` | COMP1[7] |
| `[14]` | COMP1[6] |
| `[13]` | COMP1[5] |
| `[12]` | COMP1[4] |
| `[11]` | COMP1[3] |
| `[10]` | COMP1[2] |
| `[9]` | COMP1[1] |
| `[8]` | COMP1[0] |
| `[7]` | COMP0[7] |
| `[6]` | COMP0[6] |
| `[5]` | COMP0[5] |
| `[4]` | COMP0[4] |
| `[3]` | COMP0[3] |
| `[2]` | COMP0[2] |
| `[1]` | COMP0[1] |
| `[0]` | COMP0[0] |

#### Bits [63:32]

Reserved, **RES0**.

#### COMP3[<m>], bit [m+24], for m = 7 to 0 when UInt(TRCIDR4.NUMVMIDC) > 3

TRCVMIDCVR3 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR3. Each bit in this field corresponds to a byte in TRCVMIDCVR3.

| COMP3[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The trace unit includes TRCVMIDCVR3[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |
| 0b1 | The trace unit ignores TRCVMIDCVR3[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR2.VMIDSIZE), access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### COMP2[<m>], bit [m+16], for m = 7 to 0 when UInt(TRCIDR4.NUMVMIDC) > 2

TRCVMIDCVR2 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR2. Each bit in this field corresponds to a byte in TRCVMIDCVR2.

| COMP2[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The trace unit includes TRCVMIDCVR2[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |
| 0b1 | The trace unit ignores TRCVMIDCVR2[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR2.VMIDSIZE), access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### COMP1[<m>], bit [m+8], for m = 7 to 0 when UInt(TRCIDR4.NUMVMIDC) > 1

TRCVMIDCVR1 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR1. Each bit in this field corresponds to a byte in TRCVMIDCVR1.

| COMP1[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The trace unit includes TRCVMIDCVR1[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |
| 0b1 | The trace unit ignores TRCVMIDCVR1[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR2.VMIDSIZE), access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

#### COMP0[<m>], bit [m], for m = 7 to 0 when UInt(TRCIDR4.NUMVMIDC) > 0

TRCVMIDCVR0 mask control. Specifies the mask value that the trace unit applies to TRCVMIDCVR0. Each bit in this field corresponds to a byte in TRCVMIDCVR0.

| COMP0[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The trace unit includes TRCVMIDCVR0[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |
| 0b1 | The trace unit ignores TRCVMIDCVR0[(m×8+7):(m×8)] when it performs the Virtual context identifier comparison. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR2.VMIDSIZE), access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

If software uses the [TRCVMIDCVR\<n\>](AArch64-trcvmidcvrn.md) registers, where n=0-3, then it must program this register.

If software sets a mask bit to 1 then it must program the relevant byte in [TRCVMIDCVR\<n\>](AArch64-trcvmidcvrn.md) to `0x00`.

If any bit is 1 and the relevant byte in [TRCVMIDCVR\<n\>](AArch64-trcvmidcvrn.md) is not `0x00`, the behavior of the Virtual Context Identifier Comparator is **CONSTRAINED UNPREDICTABLE**. In this scenario the comparator might match unexpectedly or might not match.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TRCVMIDCCTLR0
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b0011, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && UInt(TRCIDR4().NUMVMIDC) > 0x0 && UInt(TRCIDR2().VMIDSIZE) > 0) then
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
        X{64}(t) = TRCVMIDCCTLR0();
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
        X{64}(t) = TRCVMIDCCTLR0();
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TTA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCVMIDCCTLR0();
    end;
end;
```

```asm
MSR TRCVMIDCCTLR0, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b0011, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR) && UInt(TRCIDR4().NUMVMIDC) > 0x0 && UInt(TRCIDR2().VMIDSIZE) > 0) then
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
        TRCVMIDCCTLR0() = X{64}(t);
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
        TRCVMIDCCTLR0() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TTA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        TRCVMIDCCTLR0() = X{64}(t);
    end;
end;
```
