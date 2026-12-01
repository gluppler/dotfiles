# PMCR — Performance Monitors Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-pmcr.html)

Provides details of the Performance Monitors implementation, including the number of counters implemented, and configures and controls the counters.

### Configuration

AArch32 System register PMCR bits [31:0] are architecturally mapped to AArch64 System register [PMCR_EL0[31:0]](AArch64-pmcr_el0.md).

AArch32 System register PMCR bits [10:0] are architecturally mapped to External register [PMCR_EL0[10:0]](pmu.pmcr_el0.md).

This register is present only when FEAT_AA32 is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMCR are **UNDEFINED**.

### Attributes

PMCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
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

#### IMP, bits [31:24] when FEAT_PMUv3p7 is not implemented

Implementer code.

If this field is zero, then PMCR.IDCODE is **RES0** and software must use [MIDR](AArch32-midr.md) to identify the PE.

Otherwise, this field and PMCR.IDCODE identify the PMU implementation to software. The implementer codes are allocated by Arm. A nonzero value has the same interpretation as [MIDR](AArch32-midr.md).Implementer.

Arm deprecates use of this field.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### IDCODE, bits [23:16] when PMCR.IMP != '00000000'

Identification code. Arm deprecates use of this field.

Each implementer must maintain a list of identification codes that are specific to the implementer. A specific implementation is identified by the combination of the implementer code and the identification code.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### N, bits [15:11]

Indicates the number of event counters implemented. This value is in the range of `0b00000`-`0b11111`. If the value is `0b00000`, then only [PMCCNTR](AArch32-pmccntr.md) is implemented. If the value is `0b11111`, then [PMCCNTR](AArch32-pmccntr.md) and 31 event counters are implemented.

If EL2 is implemented, then all of the following apply:

- If EL2 is using AArch32, then reads of this field from Non-secure EL1 and Non-secure EL0 return the Effective value of [HDCR](AArch32-hdcr.md).HPMN.
- If EL2 is enabled in the current Security state and using AArch64, then reads of this field from EL1 and EL0 return the Effective value of [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bit [10]

Reserved, **RES0**.

#### FZO, bit [9] when FEAT_PMUv3p7 is implemented

Freeze-on-overflow. Stop event counters on overflow.

| FZO | Meaning |
| --- | --- |
| 0b0 | Do not freeze on overflow. |
| 0b1 | Affected counters do not count when [PMOVSR](AArch32-pmovsr.md)[m] is 1 for any event counter [PMEVCNTR\<m\>](AArch32-pmevcntrn.md) in the first range. |

The counters affected by this field are:

- The event counters in the first range.
- If PMCR.DP is 1, the cycle counter [PMCCNTR](AArch32-pmccntr.md).

Other event counters are not affected by this field.

When PMCR.DP is 0, [PMCCNTR](AArch32-pmccntr.md) is not affected by this field.

For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN or [HDCR](AArch32-hdcr.md).HPMN.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [8]

Reserved, **RES0**.

#### LP, bit [7] when FEAT_PMUv3p5 is implemented

Long event counter enable. Determines when unsigned overflow is recorded by [PMOVSR](AArch32-pmovsr.md).P[n].

| LP | Meaning |
| --- | --- |
| 0b0 | Event counter overflow on increment that causes unsigned overflow of [PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[31:0]. |
| 0b1 | Event counter overflow on increment that causes unsigned overflow of [PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[63:0]. |

The counters affected by this field are the event counters in the first range. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN or [HDCR](AArch32-hdcr.md).HPMN.

Other event counters and [PMCCNTR](AArch32-pmccntr.md) are not affected by this field.

[PMEVCNTR\<n\>](AArch32-pmevcntrn.md)[63:32] is not accessible in AArch32 state.

If the highest implemented Exception level is using AArch32, it is **IMPLEMENTATION DEFINED** whether this field is read/write or RAZ/WI.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### LC, bit [6]

Long cycle counter enable. Determines when unsigned overflow is recorded by [PMOVSR](AArch32-pmovsr.md).C.

| LC | Meaning |
| --- | --- |
| 0b0 | Cycle counter overflow on increment that causes unsigned overflow of [PMCCNTR](AArch32-pmccntr.md)[31:0]. |
| 0b1 | Cycle counter overflow on increment that causes unsigned overflow of [PMCCNTR](AArch32-pmccntr.md)[63:0]. |

Arm deprecates use of PMCR.LC = 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### DP, bit [5] when EL3 is implemented, or (FEAT_PMUv3p1 is implemented and EL2 is implemented), or FEAT_PMUv3p7 is implemented, or FEAT_SPE_DPFZS is implemented

Disable cycle counter when event counting is prohibited.

| DP | Meaning |
| --- | --- |
| 0b0 | Cycle counting by [PMCCNTR](AArch32-pmccntr.md) is not affected by this mechanism. |
| 0b1 | Cycle counting by [PMCCNTR](AArch32-pmccntr.md) is disabled in prohibited regions and when event counting is frozen:<br>• If FEAT_PMUv3p1 is implemented, EL2 is implemented, and [MDCR_EL2](AArch64-mdcr_el2.md).HPMD or [HDCR](AArch32-hdcr.md).HPMD is 1, then cycle counting by [PMCCNTR](AArch32-pmccntr.md) is disabled at EL2.<br>• If FEAT_PMUv3p7 is implemented and event counting is frozen by PMCR.FZO, then cycle counting by [PMCCNTR](AArch32-pmccntr.md) is disabled.<br>• If FEAT_PMUv3p7 is implemented, EL3 is implemented and using AArch64, and [MDCR_EL3](AArch64-mdcr_el3.md).MPMX is 1, then cycle counting by [PMCCNTR](AArch32-pmccntr.md) is disabled at EL3.<br>• If EL3 is implemented, [MDCR_EL3](AArch64-mdcr_el3.md).SPME or [SDCR](AArch32-sdcr.md).SPME is 0, and one of FEAT_PMUv3p7 is not implemented, EL3 is using AArch32, or [MDCR_EL3](AArch64-mdcr_el3.md).MPMX is 0, then cycle counting by [PMCCNTR](AArch32-pmccntr.md) is disabled at EL3 and in Secure state. |

The conditions when this field disables the cycle counter are the same as when event counting by an event counter in the first range is prohibited or frozen. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN or [HDCR](AArch32-hdcr.md).HPMN.

For more information, see 'Prohibiting event and cycle counting'.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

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

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### D, bit [3]

Clock divider.

| D | Meaning |
| --- | --- |
| 0b0 | When enabled, [PMCCNTR](AArch32-pmccntr.md) counts every clock cycle. |
| 0b1 | When enabled, [PMCCNTR](AArch32-pmccntr.md) counts once every 64 clock cycles. |

If the Effective value of PMCR.LC is 1, then this field is ignored and the cycle counter counts every clock cycle.

Arm deprecates use of PMCR.D = 1.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### C, bit [2]

Cycle counter reset. The effects of writing to this field are:

| C | Meaning |
| --- | --- |
| 0b0 | No action. |
| 0b1 | Reset [PMCCNTR](AArch32-pmccntr.md) to zero. |

> Resetting [PMCCNTR](AArch32-pmccntr.md) does not change the cycle counter overflow field. The value of PMCR.LC is ignored, and bits [63:0] of the cycle counter are reset.

Access to this field is **WO/RAZ**.

#### P, bit [1]

Event counter reset.

| P | Meaning |
| --- | --- |
| 0b0 | No action. |
| 0b1 | Reset all affected event counters [PMEVCNTR\<n\>](AArch32-pmevcntrn.md) to zero. |

The event counters affected by this field are:

- All event counters in the first range.
- If any of the following are true, all event counters in the second range:
  - EL2 is disabled or not implemented in the current Security state.
  - The PE is executing at EL2 or EL3.

Writes to this field do not affect other event counters or the cycle counter [PMCCNTR](AArch32-pmccntr.md).

For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN or [HDCR](AArch32-hdcr.md).HPMN.

> Resetting the event counters does not change the event counter overflow fields. If FEAT_PMUv3p5 is implemented, the values of [MDCR_EL2](AArch64-mdcr_el2.md).HLP or [HDCR](AArch32-hdcr.md).HLP and PMCR.LP are ignored, and bits [63:0] of all affected event counters are reset.

Access to this field is **WO/RAZ**.

#### E, bit [0]

Enable.

| E | Meaning |
| --- | --- |
| 0b0 | Affected counters are disabled and do not count. |
| 0b1 | Affected counters are enabled by [PMCNTENSET](AArch32-pmcntenset.md). |

The counters affected by this field are:

- The event counters in the first range. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN or [HDCR](AArch32-hdcr.md).HPMN.
- The cycle counter [PMCCNTR](AArch32-pmccntr.md).

Other event counters are not affected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1001, CRm = 0b1100, opc2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_AA32) && IsFeatureImplemented(FEAT_PMUv3)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && (PMUSERENR_EL0().EN == '0' || (IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().UEN == '1')) then
        AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
    elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && PMUSERENR().EN == '0' then
        if EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && HCR_EL2().TGE == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HCR().TGE == '1' then
            AArch32_TakeHypTrapException(0x00);
        else
            Undefined();
        end;
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && EffectivelyAtEL0NotInHost() && HSTR_EL2().T9 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HSTR().T9 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && MDCR_EL2().TPM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && MDCR_EL2().TPMCR == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HDCR().TPM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HDCR().TPMCR == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        R(t) = PMCR();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T9 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T9 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TPM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TPMCR == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TPM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TPMCR == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        R(t) = PMCR();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        R(t) = PMCR();
    end;
elsif PSTATE.EL == EL3 then
    R(t) = PMCR();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1001, CRm = 0b1100, opc2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_AA32) && IsFeatureImplemented(FEAT_PMUv3)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && (PMUSERENR_EL0().EN == '0' || (IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().UEN == '1')) then
        AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
    elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && PMUSERENR().EN == '0' then
        if EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && HCR_EL2().TGE == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HCR().TGE == '1' then
            AArch32_TakeHypTrapException(0x00);
        else
            Undefined();
        end;
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && EffectivelyAtEL0NotInHost() && HSTR_EL2().T9 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HSTR().T9 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1)) && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMCR_EL0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && MDCR_EL2().TPM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2)) && MDCR_EL2().TPMCR == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HDCR().TPM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && (IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2)) && HDCR().TPMCR == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        PMCR() = R(t);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T9 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T9 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TPM == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().TPMCR == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TPM == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().TPMCR == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        PMCR() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    else
        PMCR() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    PMCR() = R(t);
end;
```
