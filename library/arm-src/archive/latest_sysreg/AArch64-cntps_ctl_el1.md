# CNTPS_CTL_EL1 — Counter-timer Physical Secure Timer Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-cntps_ctl_el1.html)

Control register for the secure physical timer, usually accessible at EL3 but configurably accessible at EL1 in Secure state.

### Configuration

This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTPS_CTL_EL1 are **UNDEFINED**.

### Attributes

CNTPS_CTL_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:3]` | RES0 |
| `[2]` | ISTATUS |
| `[1]` | IMASK |
| `[0]` | ENABLE |

#### Bits [63:3]

Reserved, **RES0**.

#### ISTATUS, bit [2]

The status of the timer. This bit indicates whether the timer condition is met:

| ISTATUS | Meaning |
| --- | --- |
| 0b0 | Timer condition is not met. |
| 0b1 | Timer condition is met. |

When the value of the ENABLE bit is 1, ISTATUS indicates whether the timer condition is met. ISTATUS takes no account of the value of the IMASK bit. If the value of ISTATUS is 1 and the value of IMASK is 0 then the timer interrupt is asserted.

When the value of the ENABLE bit is 0, the ISTATUS field is **UNKNOWN**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Access to this field is **RO**.

#### IMASK, bit [1]

Timer interrupt mask bit. Permitted values are:

| IMASK | Meaning |
| --- | --- |
| 0b0 | Timer interrupt is not masked by the IMASK bit. |
| 0b1 | Timer interrupt is masked by the IMASK bit. |

For more information, see the description of the ISTATUS bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ENABLE, bit [0]

Enables the timer. Permitted values are:

| ENABLE | Meaning |
| --- | --- |
| 0b0 | Timer disabled. |
| 0b1 | Timer enabled. |

Setting this bit to 0 disables the timer output signal, but the timer value accessible from [CNTPS_TVAL_EL1](AArch64-cntps_tval_el1.md) continues to count down.

> Disabling the output signal might be a power-saving option.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CNTPS_CTL_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b111, CRn = 0b1110, CRm = 0b0010, op2 = 0b001)`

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
            X{64}(t) = CNTPS_CTL_EL1();
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = CNTPS_CTL_EL1();
end;
```

```asm
MSR CNTPS_CTL_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b111, CRn = 0b1110, CRm = 0b0010, op2 = 0b001)`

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
            CNTPS_CTL_EL1() = X{64}(t);
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    CNTPS_CTL_EL1() = X{64}(t);
end;
```
