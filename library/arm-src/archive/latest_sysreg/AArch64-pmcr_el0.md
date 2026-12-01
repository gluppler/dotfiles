# PMCR_EL0 — Performance Monitors Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmcr_el0.html)

Provides details of the Performance Monitors implementation, including the number of counters implemented, and configures and controls the counters.

### Configuration

AArch64 System register PMCR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMCR[31:0]](AArch32-pmcr.md).

AArch64 System register PMCR_EL0 bits [31:0] are architecturally mapped to External register [PMCR_EL0[31:0]](pmu.pmcr_el0.md).

AArch64 System register PMCR_EL0 bits [63:32] are architecturally mapped to External register [PMCR_EL0[63:32]](pmu.pmcr_el0.md) when FEAT_PMUv3_EXT64 is implemented.

This register is present only when FEAT_PMUv3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMCR_EL0 are **UNDEFINED**.

### Attributes

PMCR_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | FZS |
| `[31:24]` | IMP |
| `[23:16]` | IDCODE |
| `[15:11]` | N |
| `[10]` | RES0 |
| `[9]` | FZO |
| `[8]` | RES0 |
| `[7]` | LP |
| `[6]` | LC |
| `[5]` | DP |
| `[4]` | X |
| `[3]` | D |
| `[2]` | C |
| `[1]` | P |
| `[0]` | E |

#### Bits [63:33]

Reserved, **RES0**.

#### FZS, bit [32] when FEAT_SPEv1p2 is implemented

Freeze-on-SPE event. Stop counters when [PMBLIMITR_EL1](AArch64-pmblimitr_el1.md).{PMFZ,E} is {1,1} and profiling is stopped.

| FZS | Meaning |
| --- | --- |
| 0b0 | Do not freeze on a Statistical Profiling Buffer Management event. |
| 0b1 | Affected counters do not count following a Statistical Profiling Buffer Management event. |

The pseudocode function `SPEProfilingStopped()` describes when profiling is stopped.

The counters affected by this field are:

- The event counters in the first range.
- If FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](AArch64-pmicntr_el0.md).
- If FEAT_SPE_DPFZS is implemented and PMCR_EL0.DP is 1, the cycle counter [PMCCNTR_EL0](AArch64-pmccntr_el0.md).

Other event counters are not affected by this field.

When FEAT_SPE_DPFZS is not implemented or PMCR_EL0.DP is 0, [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is not affected by this field.

For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA32 is implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### IMP, bits [31:24] when FEAT_PMUv3p7 is not implemented

Implementer code.

If this field is zero, then PMCR_EL0.IDCODE is **RES0** and software must use [MIDR_EL1](AArch64-midr_el1.md) to identify the PE.

Otherwise, this field and PMCR_EL0.IDCODE identify the PMU implementation to software. The implementer codes are allocated by Arm. A nonzero value has the same interpretation as [MIDR_EL1](AArch64-midr_el1.md).Implementer.

Arm deprecates use of this field.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### IDCODE, bits [23:16] when PMCR_EL0.IMP != '00000000'

Identification code. Arm deprecates use of this field.

Each implementer must maintain a list of identification codes that are specific to the implementer. A specific implementation is identified by the combination of the implementer code and the identification code.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### N, bits [15:11]

Indicates the number of event counters implemented. This value is in the range of `0b00000`-`0b11111`. If the value is `0b00000`, then only [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is implemented. If the value is `0b11111`, then [PMCCNTR_EL0](AArch64-pmccntr_el0.md) and 31 event counters are implemented.

When EL2 is implemented and enabled for the current Security state, reads of this field from EL1 and EL0 return the Effective value of [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bit [10]

Reserved, **RES0**.

#### FZO, bit [9] when FEAT_PMUv3p7 is implemented

Freeze-on-overflow. Stop event counters on overflow.

| FZO | Meaning |
| --- | --- |
| 0b0 | Do not freeze on overflow. |
| 0b1 | Affected counters do not count when any of the following applies:<br>• For any event counter [PMEVCNTR\<m\>_EL0](AArch64-pmevcntrn_el0.md) in the first range, [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md)[m] is 1.<br>• FEAT_PMUv3_ICNTR is implemented and [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md).F0 is 1. |

The counters affected by this field are:

- The event counters in the first range.
- If FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](AArch64-pmicntr_el0.md).
- If PMCR_EL0.DP is 1, the cycle counter [PMCCNTR_EL0](AArch64-pmccntr_el0.md).

Other event counters are not affected by this field.

When PMCR_EL0.DP is 0, [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is not affected by this field.

For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [8]

Reserved, **RES0**.

#### LP, bit [7] when FEAT_PMUv3p5 is implemented

Long event counter enable. Determines when unsigned overflow is recorded by [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md).P[n].

| LP | Meaning |
| --- | --- |
| 0b0 | Event counter overflow on increment that causes unsigned overflow of [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md)[31:0]. |
| 0b1 | Event counter overflow on increment that causes unsigned overflow of [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md)[63:0]. |

When FEAT_EBEP is implemented and the PMU Profiling exception is enabled, the Effective value of this field is 1.

The counters affected by this field are the event counters in the first range. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

Other event counters and [PMCCNTR_EL0](AArch64-pmccntr_el0.md) are not affected by this field.

When FEAT_PMUv3_ICNTR is implemented, [PMICNTR_EL0](AArch64-pmicntr_el0.md) is not affected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### LC, bit [6] when FEAT_AA32 is implemented

Long cycle counter enable. Determines when unsigned overflow is recorded by [PMOVSCLR_EL0](AArch64-pmovsclr_el0.md).C.

| LC | Meaning |
| --- | --- |
| 0b0 | Cycle counter overflow on increment that causes unsigned overflow of [PMCCNTR_EL0](AArch64-pmccntr_el0.md)[31:0]. |
| 0b1 | Cycle counter overflow on increment that causes unsigned overflow of [PMCCNTR_EL0](AArch64-pmccntr_el0.md)[63:0]. |

When FEAT_EBEP is implemented and the PMU Profiling exception is enabled, the Effective value of this field is 1.

Arm deprecates use of PMCR_EL0.LC = 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES1**.

#### DP, bit [5] when EL3 is implemented, or (FEAT_PMUv3p1 is implemented and EL2 is implemented), or FEAT_PMUv3p7 is implemented, or FEAT_SPE_DPFZS is implemented

Disable cycle counter when event counting is prohibited.

| DP | Meaning |
| --- | --- |
| 0b0 | Cycle counting by [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is not affected by this mechanism. |
| 0b1 | Cycle counting by [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is disabled in prohibited regions and when event counting is frozen:<br>• If FEAT_PMUv3p1 is implemented, EL2 is implemented, and [MDCR_EL2](AArch64-mdcr_el2.md).HPMD is 1, then cycle counting by [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is disabled at EL2.<br>• If FEAT_SPE_DPFZS is implemented and event counting is frozen by PMCR_EL0.FZS, then cycle counting by [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is disabled.<br>• If FEAT_PMUv3p7 is implemented and event counting is frozen by PMCR_EL0.FZO, then cycle counting by [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is disabled.<br>• If FEAT_PMUv3p7 is implemented, EL3 is implemented, and [MDCR_EL3](AArch64-mdcr_el3.md).MPMX is 1, then cycle counting by [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is disabled at EL3.<br>• If EL3 is implemented, [MDCR_EL3](AArch64-mdcr_el3.md).SPME is 0, and either FEAT_PMUv3p7 is not implemented or [MDCR_EL3](AArch64-mdcr_el3.md).MPMX is 0, then cycle counting by [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is disabled at EL3 and in Secure state. |

The conditions when this field disables the cycle counter are the same as when event counting by an event counter in the first range is prohibited or frozen. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

If FEAT_PMUv3p7 and FEAT_SPEv1p2 are implemented, meaning PMCR_EL0.FZS is implemented, and FEAT_SPE_DPFZS is not implemented, then cycle counting by [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is not affected by PMCR_EL0.FZS.

For more information, see 'Prohibiting event and cycle counting'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### X, bit [4] when the implementation includes a PMU event export bus

Enable export of events in an **IMPLEMENTATION DEFINED** PMU event export bus.

| X | Meaning |
| --- | --- |
| 0b0 | Do not export events. |
| 0b1 | Export events where not prohibited. |

This field enables the exporting of events over an **IMPLEMENTATION DEFINED** PMU event export bus to another device.

No events are exported when counting is prohibited.

This field does not affect the generation of Performance Monitors overflow interrupt requests or signaling to a cross-trigger interface (CTI) that can be implemented as signals exported from the PE.

If FEAT_ETE is implemented, this field does not affect the use of PMU events as an External Input by the trace unit.

If FEAT_ETMv4 is implemented, this field does affect the use of PMU events as an External Input by the trace unit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### D, bit [3] when FEAT_AA32 is implemented

Clock divider.

| D | Meaning |
| --- | --- |
| 0b0 | When enabled, [PMCCNTR_EL0](AArch64-pmccntr_el0.md) counts every clock cycle. |
| 0b1 | When enabled, [PMCCNTR_EL0](AArch64-pmccntr_el0.md) counts once every 64 clock cycles. |

If the Effective value of PMCR_EL0.LC is 1, then this field is ignored and the cycle counter counts every clock cycle.

Arm deprecates use of PMCR_EL0.D = 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### C, bit [2]

Cycle counter reset. The effects of writing to this field are:

| C | Meaning |
| --- | --- |
| 0b0 | No action. |
| 0b1 | Reset [PMCCNTR_EL0](AArch64-pmccntr_el0.md) to zero. |

> Resetting [PMCCNTR_EL0](AArch64-pmccntr_el0.md) does not change the cycle counter overflow field. The value of PMCR_EL0.LC is ignored, and bits [63:0] of the cycle counter are reset.

Access to this field is **WO/RAZ**.

#### P, bit [1]

Event counter reset.

| P | Meaning |
| --- | --- |
| 0b0 | No action. |
| 0b1 | Reset all affected event counters [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md) to zero. |

The event counters affected by this field are:

- All event counters in the first range.
- If any of the following are true, all event counters in the second range:
  - EL2 is disabled or not implemented in the current Security state.
  - The PE is executing at EL2 or EL3.

Writes to this field do not affect other event counters, the cycle counter [PMCCNTR_EL0](AArch64-pmccntr_el0.md), or the instruction counter [PMICNTR_EL0](AArch64-pmicntr_el0.md).

For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

> Resetting the event counters does not change the event counter overflow fields. If FEAT_PMUv3p5 is implemented, the values of [MDCR_EL2](AArch64-mdcr_el2.md).HLP and PMCR_EL0.LP are ignored, and bits [63:0] of all affected event counters are reset.

Access to this field is **WO/RAZ**.

#### E, bit [0]

Enable.

| E | Meaning |
| --- | --- |
| 0b0 | Affected counters are disabled and do not count. |
| 0b1 | Affected counters are enabled by [PMCNTENSET_EL0](AArch64-pmcntenset_el0.md). |

The counters affected by this field are:

- The event counters in the first range. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.
- If FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](AArch64-pmicntr_el0.md).
- The cycle counter [PMCCNTR_EL0](AArch64-pmccntr_el0.md).

Other event counters are not affected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMCR_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1100, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if PMUSERENR_EL0().EN == '0' || (IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().UEN == '1') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMCR == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMCR_EL0();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMCR == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMCR_EL0();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMCR_EL0();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMCR_EL0();
end;
```

```asm
MSR PMCR_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1001, CRm = 0b1100, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if PMUSERENR_EL0().EN == '0' || (IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().UEN == '1') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMCR_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMCR == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMCR_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMCR_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMCR == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMCR_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMCR_EL0() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PMCR_EL0() = X{64}(t);
end;
```
