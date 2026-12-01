# GCSCR_EL2 — Guarded Control Stack Control Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gcscr_el2.html)

Controls the Guarded Control Stack at EL2.

### Configuration

This register is present only when FEAT_GCS is implemented. Otherwise, direct accesses to GCSCR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

GCSCR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:10]` | RES0 |
| `[9]` | STREn |
| `[8]` | PUSHMEn |
| `[7]` | RES0 |
| `[6]` | EXLOCKEN |
| `[5]` | RVCHKEN |
| `[4:1]` | RES0 |
| `[0]` | PCRSEL |

#### Bits [63:10]

Reserved, **RES0**.

#### STREn, bit [9]

Execution of the following instructions are trapped:

- GCSSTR.
- GCSSTTR if any of the following are true.
  - The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.
  - The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, and PSTATE.[UAO](AArch64-uao.md) is 1.

| STREn | Meaning |
| --- | --- |
| 0b0 | Execution of any of the specified instructions at EL2 cause a GCS exception. |
| 0b1 | This control does not cause any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### PUSHMEn, bit [8]

Trap GCSPUSHM instruction.

| PUSHMEn | Meaning |
| --- | --- |
| 0b0 | Execution of a GCSPUSHM instruction at EL2 causes a Trap exception. |
| 0b1 | This control does not cause any instructions to be trapped. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bit [7]

Reserved, **RES0**.

#### EXLOCKEN, bit [6]

Exception state lock.

Prevents `MSR` instructions from writing to [ELR_EL2](AArch64-elr_el2.md) or [SPSR_EL2](AArch64-spsr_el2.md).

| EXLOCKEN | Meaning |
| --- | --- |
| 0b0 | EL2 exception state locking disabled. |
| 0b1 | EL2 exception state locking enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### RVCHKEN, bit [5]

Return value check enable.

| RVCHKEN | Meaning |
| --- | --- |
| 0b0 | Return value checking disabled at EL2. |
| 0b1 | Return value checking enabled at EL2. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [4:1]

Reserved, **RES0**.

#### PCRSEL, bit [0]

Guarded Control Stack procedure call return enable selection.

| PCRSEL | Meaning |
| --- | --- |
| 0b0 | Guarded Control Stack at EL2 is not PCR Selected. |
| 0b1 | Guarded Control Stack at EL2 is PCR Selected. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name GCSCR_EL2 or GCSCR_EL1 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, GCSCR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0101, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_GCS) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = GCSCR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = GCSCR_EL2();
end;
```

```asm
MSR GCSCR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0101, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_GCS) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        GCSCR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    GCSCR_EL2() = X{64}(t);
end;
```

```asm
MRS <Xt>, GCSCR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0010, CRm = 0b0101, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_GCS) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().nGCS_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x8D0);
    else
        X{64}(t) = GCSCR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = GCSCR_EL2();
    else
        X{64}(t) = GCSCR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = GCSCR_EL1();
end;
```

```asm
MSR GCSCR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0010, CRm = 0b0101, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_GCS) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().nGCS_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x8D0) = X{64}(t);
    else
        GCSCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        GCSCR_EL2() = X{64}(t);
    else
        GCSCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    GCSCR_EL1() = X{64}(t);
end;
```
