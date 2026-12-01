# PMSSCR_EL1 — Performance Monitors Snapshot Status and Capture Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmsscr_el1.html)

Holds status information about the captured counters and provides a mechanism for software to initiate a sample.

### Configuration

AArch64 System register PMSSCR_EL1 bits [63:0] are architecturally mapped to External register [PMSSCR_EL1[63:0]](pmu.pmsscr_el1.md).

This register is present only when FEAT_PMUv3_SS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMSSCR_EL1 are **UNDEFINED**.

### Attributes

PMSSCR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | NC |
| `[31:1]` | RES0 |
| `[0]` | SS |

#### Bits [63:33]

Reserved, **RES0**.

#### NC, bit [32]

No Capture. Indicates whether the PMU counters have been captured.

| NC | Meaning |
| --- | --- |
| 0b0 | PMU counters captured. |
| 0b1 | PMU counters not captured. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

#### Bits [31:1]

Reserved, **RES0**.

#### SS, bit [0]

Snapshot Capture and Status.

| SS | Meaning |
| --- | --- |
| 0b0 | On a read, the Capture event has completed. |
| 0b1 | On a read, the Capture event has not completed.<br>On a write, request a Capture event. |

A write of 0 to this field is ignored.

It is **CONSTRAINED UNPREDICTABLE** whether a Capture event has completed if this field is modified when the Capture event is ongoing.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When PMU capture events are disabled, access to this field is **RO**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMSSCR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1101, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3_SS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPMSS == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nPMSSCR_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().EnPMSS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMSSCR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().EnPMSS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMSSCR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMSSCR_EL1();
end;
```

```asm
MSR PMSSCR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1101, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3_SS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPMSS == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nPMSSCR_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().EnPMSS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMSSCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().EnPMSS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMSSCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PMSSCR_EL1() = X{64}(t);
end;
```
