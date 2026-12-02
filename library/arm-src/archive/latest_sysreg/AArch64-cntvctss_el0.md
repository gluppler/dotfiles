# CNTVCTSS_EL0 — Counter-timer Self-Synchronized Virtual Count Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-cntvctss_el0.html)

Reads of [CNTVCTSS_EL0](AArch64-cntvctss_el0.md) return the 64-bit physical count value minus a virtual offset.

### Configuration

AArch64 System register CNTVCTSS_EL0 bits [63:0] are architecturally mapped to AArch32 System register [CNTVCTSS[63:0]](AArch32-cntvctss.md).

This register is present only when FEAT_ECV is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to CNTVCTSS_EL0 are **UNDEFINED**.

All reads to the CNTVCTSS_EL0 occur in program order relative to reads to [CNTVCT_EL0](AArch64-cntvct_el0.md) or CNTVCTSS_EL0.

This register is a view of the [CNTVCT_EL0](AArch64-cntvct_el0.md) register for which reads appear to occur in program order relative to other instructions, without the need for any explicit synchronization. Reads of this register return a value consistent with the counter not being read until the read instruction is known to be non-speculative.

### Attributes

CNTVCTSS_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | SSVirtualCount |

#### SSVirtualCount, bits [63:0]

Self-synchronized virtual count value.

When EL2 is implemented, if the access is not trapped, and any of the following are true, then reads of CNTVCTSS_EL0 from EL0 and EL1 return (PhysicalCountInt\<63:0\> - CNTVOFF_EL2\<63:0\>):

- All of the following are true:
  - The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}.
  - CNTVCTSS_EL0 is read from EL0.
- All of the following are true:
  - The Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 0.
  - CNTVCTSS_EL0 is read from EL2.
- CNTVCTSS_EL0 is read from EL1 or EL3.

Otherwise reads of CNTVCTSS_EL0 return PhysicalCountInt\<63:0\>.

PhysicalCountInt is defined by 'The Physical Counter'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CNTVCTSS_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1110, CRm = 0b0000, op2 = 0b110)`

```asl
if !(IsFeatureImplemented(FEAT_ECV) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().EL0VCTEN == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EffectivelyAtEL0InHost() && CNTHCTL_EL2().EL0VCTEN == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && CNTHCTL_EL2().EL1TVCT == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        if HaveEL(EL2) && (!EL2Enabled() || EffectivelyAtEL0NotInHost()) then
            X{64}(t) = PhysicalCountInt() - CNTVOFF_EL2();
        elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) && !ELUsingAArch32(EL2) && (!EL2Enabled() || EffectivelyAtEL0NotInHost()) then
            X{64}(t) = PhysicalCountInt() - CNTVOFF();
        else
            X{64}(t) = PhysicalCountInt();
        end;
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && CNTHCTL_EL2().EL1TVCT == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        if HaveEL(EL2) then
            X{64}(t) = PhysicalCountInt() - CNTVOFF_EL2();
        else
            X{64}(t) = PhysicalCountInt();
        end;
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL2) && !ELIsInHost(EL2) then
        X{64}(t) = PhysicalCountInt() - CNTVOFF_EL2();
    else
        X{64}(t) = PhysicalCountInt();
    end;
elsif PSTATE.EL == EL3 then
    if HaveEL(EL2) && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) then
        X{64}(t) = PhysicalCountInt() - CNTVOFF_EL2();
    elsif HaveEL(EL2) && IsFeatureImplemented(FEAT_AA32EL2) then
        X{64}(t) = PhysicalCountInt() - CNTVOFF();
    else
        X{64}(t) = PhysicalCountInt();
    end;
end;
```
