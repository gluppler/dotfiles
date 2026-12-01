# CNTPCT_EL0 — Counter-timer Physical Count Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-cntpct_el0.html)

Reads of CNTPCT_EL0 return the 64-bit physical count value minus a physical offset.

### Configuration

AArch64 System register CNTPCT_EL0 bits [63:0] are architecturally mapped to AArch32 System register [CNTPCT[63:0]](AArch32-cntpct.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CNTPCT_EL0 are **UNDEFINED**.

All reads to the CNTPCT_EL0 occur in program order relative to reads to [CNTPCTSS_EL0](AArch64-cntpctss_el0.md) or CNTPCT_EL0.

### Attributes

CNTPCT_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | PhysicalCount |

#### PhysicalCount, bits [63:0]

Physical count value.

If the access is not trapped and all of the following are true, then reads of CNTPCT_EL0 from EL0 or EL1 return (PhysicalCountInt\<63:0\> - [CNTPOFF_EL2](AArch64-cntpoff_el2.md)\<63:0\>):

- EL2 is implemented and enabled in the current Security state.
- [CNTHCTL_EL2](AArch64-cnthctl_el2.md).ECV is 1.
- [SCR_EL3](AArch64-scr_el3.md).ECVEn is 1.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.

Otherwise, reads of CNTPCT_EL0 return PhysicalCountInt\<63:0\>.

PhysicalCountInt is defined by 'The Physical Counter'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CNTPCT_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1110, CRm = 0b0000, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0PCTEN == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CNTHCTL_EL2().E2H0.EL1PCTEN == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && EffectiveTGEforEL0Traps() == '0' && CNTHCTL_EL2().E2H1.EL1PCTEN == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectivelyAtEL0InHost() && CNTHCTL_EL2().EL0PCTEN == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        if IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' && EffectivelyAtEL0NotInHost() then
            X{64}(t) = PhysicalCountInt() - CNTPOFF_EL2();
        else
            X{64}(t) = PhysicalCountInt();
        end;
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && !ELIsInHost(EL2) && CNTHCTL_EL2().E2H0.EL1PCTEN == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && CNTHCTL_EL2().E2H1.EL1PCTEN == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        if IsFeatureImplemented(FEAT_ECV_POFF) && EL2Enabled() && (!HaveEL(EL3) || SCR_EL3().ECVEn == '1') && CNTHCTL_EL2().ECV == '1' then
            X{64}(t) = PhysicalCountInt() - CNTPOFF_EL2();
        else
            X{64}(t) = PhysicalCountInt();
        end;
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = PhysicalCountInt();
elsif PSTATE.EL == EL3 then
    X{64}(t) = PhysicalCountInt();
end;
```
