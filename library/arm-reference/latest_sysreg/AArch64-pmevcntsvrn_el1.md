# PMEVCNTSVR<n>_EL1, n = 0 - 30 — Performance Monitors Event Count Saved Value Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmevcntsvrn_el1.html)

Captures the PMU Event counter \<n\>, [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md).

### Configuration

AArch64 System register PMEVCNTSVR\<n\>_EL1 bits [63:0] are architecturally mapped to External register [PMEVCNTSVR\<n\>_EL1[63:0]](pmu.pmevcntsvrn_el1.md).

This register is present only when FEAT_PMUv3_SS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMEVCNTSVR\<n\>_EL1 are **UNDEFINED**.

### Attributes

PMEVCNTSVR\<n\>_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | EVCNT |

#### EVCNT, bits [63:0]

Sampled Event Count. The value of [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md) at the last successful Capture event.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

If \<n\> is greater-than-or-equal-to the Effective value of [PMCCR](pmu.pmccr.md).EPMN, then direct reads of PMEVCNTSVR\<n\>_EL1 are **UNDEFINED**.

Otherwise, direct reads of PMEVCNTSVR\<n\>_EL1 generate a Trap exception to EL2 when all of the following are true:

- \<n\> is greater-than-or-equal-to the number of snapshot registers accessible at the current Exception level.
- EL2 is implemented and enabled in the current Security state.
- The access is from EL1.

> If EL2 is implemented and enabled in the current Security state, [MDCR_EL2](AArch64-mdcr_el2.md).HPMN identifies the number of accessible snapshot registers at EL1. Otherwise, the number of accessible snapshot registers is the number of implemented event counters. See [MDCR_EL2](AArch64-mdcr_el2.md).HPMN for more details.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMEVCNTSVR<m>_EL1 ; Where m = 0-30
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b1110, CRm = 0b10:m[4:3], op2 = m[2:0])`

```asl
let m:integer = UInt(CRm[1:0] :: op2[2:0]);

if !(IsFeatureImplemented(FEAT_PMUv3_SS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif m >= GetNumEventCountersSelfHosted() then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPMSS == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nPMSSDATA == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && m >= GetNumEventCountersAccessible() then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().EnPMSS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMEVCNTSVR_EL1(m);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().EnPMSS == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMEVCNTSVR_EL1(m);
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMEVCNTSVR_EL1(m);
end;
```
