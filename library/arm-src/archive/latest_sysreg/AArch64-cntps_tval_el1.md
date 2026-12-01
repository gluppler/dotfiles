# CNTPS_TVAL_EL1 — Counter-timer Physical Secure Timer TimerValue Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-cntps_tval_el1.html)

Holds the timer value for the secure physical timer, usually accessible at EL3 but configurably accessible at EL1 in Secure state.

### Configuration

This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTPS_TVAL_EL1 are **UNDEFINED**.

### Attributes

CNTPS_TVAL_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | TimerValue |

#### Bits [63:32]

Reserved, **RES0**.

#### TimerValue, bits [31:0]

The TimerValue view of the secure physical timer.

On a read of this register:

- If [CNTPS_CTL_EL1](AArch64-cntps_ctl_el1.md).ENABLE is 0, the value returned is **UNKNOWN**.
- If [CNTPS_CTL_EL1](AArch64-cntps_ctl_el1.md).ENABLE is 1, the value returned is ([CNTPS_CVAL_EL1](AArch64-cntps_cval_el1.md) - [CNTPCT_EL0](AArch64-cntpct_el0.md)).

On a write of this register, [CNTPS_CVAL_EL1](AArch64-cntps_cval_el1.md) is set to ([CNTPCT_EL0](AArch64-cntpct_el0.md) + TimerValue), where TimerValue is treated as a signed 32-bit integer.

When [CNTPS_CTL_EL1](AArch64-cntps_ctl_el1.md).ENABLE is 1, the timer condition is met when ([CNTPCT_EL0](AArch64-cntpct_el0.md) - [CNTPS_CVAL_EL1](AArch64-cntps_cval_el1.md)) is greater than or equal to zero. This means that TimerValue acts like a 32-bit downcounter timer. When the timer condition is met:

- [CNTPS_CTL_EL1](AArch64-cntps_ctl_el1.md).ISTATUS is set to 1.
- If [CNTPS_CTL_EL1](AArch64-cntps_ctl_el1.md).IMASK is 0, an interrupt is generated.

When [CNTPS_CTL_EL1](AArch64-cntps_ctl_el1.md).ENABLE is 0, the TimerValue cannot be read but continues to decrement. When the timer is enabled, the TimerValue represents the elapsed time whether that time was spent enabled or disabled.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CNTPS_TVAL_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b111, CRn = 0b1110, CRm = 0b0010, op2 = 0b000)`

```asl
if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if HaveEL(EL3) && SCR_EL3().NS == '0' then
        if HaveEL(EL3) && EL3SDDUndefPriority() && SCR_EL3().ST == '0' then
            Undefined();
        elsif SCR_EL3().EEL2 == '1' then
            Undefined();
        elsif SCR_EL3().ST == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            if CNTPS_CTL_EL1().ENABLE == '0' then
                X{64}(t) = ARBITRARY:bits(64);
            else
                X{64}(t) = ZeroExtend{64}((CNTPS_CVAL_EL1() - PhysicalCountInt())[31:0]);
            end;
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if CNTPS_CTL_EL1().ENABLE == '0' then
        X{64}(t) = ARBITRARY:bits(64);
    else
        X{64}(t) = ZeroExtend{64}((CNTPS_CVAL_EL1() - PhysicalCountInt())[31:0]);
    end;
end;
```

```asm
MSR CNTPS_TVAL_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b111, CRn = 0b1110, CRm = 0b0010, op2 = 0b000)`

```asl
if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if HaveEL(EL3) && SCR_EL3().NS == '0' then
        if HaveEL(EL3) && EL3SDDUndefPriority() && SCR_EL3().ST == '0' then
            Undefined();
        elsif SCR_EL3().EEL2 == '1' then
            Undefined();
        elsif SCR_EL3().ST == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            CNTPS_CVAL_EL1() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    CNTPS_CVAL_EL1() = SignExtend{64}(X{64}(t)[31:0]) + PhysicalCountInt();
end;
```
