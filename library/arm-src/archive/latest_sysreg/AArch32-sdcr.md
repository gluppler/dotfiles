# SDCR — Secure Debug Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-sdcr.html)

Provides EL3 configuration options for self-hosted debug, trace, and the Performance Monitors Extension.

### Configuration

This register is present only when FEAT_AA32EL3 is implemented. Otherwise, direct accesses to SDCR are **UNDEFINED**.

### Attributes

SDCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:29]` | RES0 |
| `[28]` | MTPME |
| `[27]` | TDCC |
| `[26:24]` | RES0 |
| `[23]` | SCCD |
| `[22]` | RES0 |
| `[21]` | EPMAD |
| `[20]` | EDAD |
| `[19]` | TTRF |
| `[18]` | STE |
| `[17]` | SPME |
| `[16]` | RES0 |
| `[15:14]` | SPD |
| `[13:0]` | RES0 |

#### Bits [31:29]

Reserved, **RES0**.

#### MTPME, bit [28] when FEAT_MTPMU is implemented

Multi-threaded PMU Enable. Enables use of the [PMEVTYPER\<n\>](AArch32-pmevtypern.md).MT bits.

| MTPME | Meaning |
| --- | --- |
| 0b0 | FEAT_MTPMU is disabled. The Effective value of [PMEVTYPER\<n\>](AArch32-pmevtypern.md).MT is 0. |
| 0b1 | [PMEVTYPER\<n\>](AArch32-pmevtypern.md).MT bits not affected by this field. |

If FEAT_MTPMU is disabled for any other PE in the system that has the same level 1 Affinity as the PE, it is **IMPLEMENTATION DEFINED** whether the PE behaves as if this field is 0.

The reset behavior of this field is:

- On a Cold reset, when the highest implemented Exception level is EL3, this field resets to `'1'`.

#### Otherwise

Reserved, **RES0**.

#### TDCC, bit [27] when FEAT_FGT is implemented

Trap DCC. Traps use of the Debug Comms Channel in modes other than Monitor mode to Monitor mode.

| TDCC | Meaning |
| --- | --- |
| 0b0 | This control does not cause any register accesses to be trapped. |
| 0b1 | Accesses to the DCC registers in modes other than Monitor mode generate a Monitor Trap exception, unless the access also generates a higher priority exception.<br>Traps on the DCC data transfer registers are ignored when the PE is in Debug state. |

The DCC registers trapped by this control are:

- [DBGDTRRXext](AArch32-dbgdtrrxext.md), [DBGDTRTXext](AArch32-dbgdtrtxext.md), [DBGDSCRint](AArch32-dbgdscrint.md), [DBGDCCINT](AArch32-dbgdccint.md), and, when the PE is in Non-debug state, [DBGDTRRXint](AArch32-dbgdtrrxint.md) and [DBGDTRTXint](AArch32-dbgdtrtxint.md).

When the PE is in Debug state, SDCR.TDCC does not trap any accesses to:

- [DBGDTRRXint](AArch32-dbgdtrrxint.md) and [DBGDTRTXint](AArch32-dbgdtrtxint.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [26:24]

Reserved, **RES0**.

#### SCCD, bit [23] when FEAT_PMUv3p5 is implemented

Secure Cycle Counter Disable. Prohibits [PMCCNTR](AArch32-pmccntr.md) from counting in Secure state and EL3.

| SCCD | Meaning |
| --- | --- |
| 0b0 | Cycle counting by [PMCCNTR](AArch32-pmccntr.md) is not affected by this mechanism. |
| 0b1 | Cycle counting by [PMCCNTR](AArch32-pmccntr.md) is prohibited in Secure state and EL3. |

This field does not affect the CPU_CYCLES event or any other event that counts cycles.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bit [22]

Reserved, **RES0**.

#### EPMAD, bit [21] when FEAT_Debugv8p4 is implemented and FEAT_PMUv3_EXT is implemented

External Performance Monitors Non-secure access disable. Controls Non-secure access to Performance Monitors registers by an external debugger.

| EPMAD | Meaning |
| --- | --- |
| 0b0 | No accesses from an external debugger to the Performance Monitor registers are prohibited by this control. |
| 0b1 | Non-secure accesses from an external debugger to the affected Performance Monitor registers are prohibited. |

Otherwise, if EL3 is not implemented and the Effective value of [SCR](AArch32-scr.md).NS is 0, then the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### when FEAT_PMUv3_EXT is implemented

External Performance Monitors access disable. Controls access to Performance Monitors registers by an external debugger.

| EPMAD | Meaning |
| --- | --- |
| 0b0 | No accesses from an external debugger to the Performance Monitor registers are prohibited by this control. |
| 0b1 | If the **IMPLEMENTATION DEFINED** authentication interface function `ExternalSecureInvasiveDebugEnabled()` returns FALSE, then accesses from an external debugger to the affected Performance Monitor registers are prohibited. |

Otherwise, if EL3 is not implemented and the Effective value of [SCR](AArch32-scr.md).NS is 0, then the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### EDAD, bit [20] when FEAT_Debugv8p4 is implemented

External debug Non-secure access disable. Controls Non-secure access to breakpoint, watchpoint, and [OSLAR_EL1](ext-oslar_el1.md) registers by an external debugger.

| EDAD | Meaning |
| --- | --- |
| 0b0 | No accesses from an external debugger to the debug registers are prohibited by this control. |
| 0b1 | Non-secure accesses from an external debugger to the affected debug registers are prohibited. |

If EL3 is not implemented and the Effective value of [SCR](AArch32-scr.md).NS is 0, then the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### when FEAT_Debugv8p2 is implemented

External debug access disable. Controls access to breakpoint, watchpoint, and [OSLAR_EL1](ext-oslar_el1.md) registers by an external debugger.

| EDAD | Meaning |
| --- | --- |
| 0b0 | No accesses from an external debugger to the debug registers are prohibited by this control. |
| 0b1 | If the **IMPLEMENTATION DEFINED** authentication interface function `ExternalSecureInvasiveDebugEnabled()` returns FALSE, then accesses from an external debugger to the affected debug registers are prohibited. |

If EL3 is not implemented and the Effective value of [SCR](AArch32-scr.md).NS is 0, then the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Otherwise

External debug access disable. Controls access to breakpoint, watchpoint, and optionally [OSLAR_EL1](ext-oslar_el1.md) registers by an external debugger.

| EDAD | Meaning |
| --- | --- |
| 0b0 | No accesses from an external debugger to the debug registers are prohibited by this control. |
| 0b1 | If the **IMPLEMENTATION DEFINED** authentication interface function `ExternalSecureInvasiveDebugEnabled()` returns FALSE, then accesses from an external debugger to the affected debug registers are prohibited. |

It is **IMPLEMENTATION DEFINED** whether accesses to [OSLAR_EL1](ext-oslar_el1.md) from an external debugger are affected by this control.

If EL3 is not implemented and the Effective value of [SCR](AArch32-scr.md).NS is 0, then the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### TTRF, bit [19] when FEAT_TRF is implemented

Trap Trace Filter controls. Controls whether accesses in modes other than Monitor mode to the trace filter control registers generate a Monitor Trap exception.

| TTRF | Meaning |
| --- | --- |
| 0b0 | Accesses to [HTRFCR](AArch32-htrfcr.md) and [TRFCR](AArch32-trfcr.md) are not affected by this control bit. |
| 0b1 | When not in Monitor mode, accesses to [HTRFCR](AArch32-htrfcr.md) and [TRFCR](AArch32-trfcr.md) generate a Monitor Trap exception, unless the access generates a higher priority exception. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### STE, bit [18] when FEAT_TRF is implemented

Secure Trace Enable. This field enables tracing in Secure state and controls the level of authentication required by an external debugger to enable external tracing.

| STE | Meaning |
| --- | --- |
| 0b0 | Trace is prohibited in Secure state unless overridden by the **IMPLEMENTATION DEFINED** authentication interface. |
| 0b1 | Trace in Secure state is not affected by this field. |

This field also controls the level of authentication required by an external debugger to enable external tracing. See 'Register controls to enable self-hosted trace'.

If EL3 is not implemented and the Effective value of [SCR](AArch32-scr.md).NS is 0, the PE behaves as if this field is set to 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### SPME, bit [17] when FEAT_PMUv3 is implemented and FEAT_Debugv8p2 is implemented

Secure Performance Monitors Enable. Controls event counting in Secure state.

| SPME | Meaning |
| --- | --- |
| 0b0 | Event counting is prohibited in Secure state. If [PMCR](AArch32-pmcr.md).DP is 1, [PMCCNTR](AArch32-pmccntr.md) is disabled in Secure state. Otherwise, [PMCCNTR](AArch32-pmccntr.md) is not affected by this mechanism. |
| 0b1 | Event counting and [PMCCNTR](AArch32-pmccntr.md) are not affected by this mechanism. |

This field affects the operation of all event counters in Secure state, and if [PMCR](AArch32-pmcr.md).DP is 1, the operation of [PMCCNTR](AArch32-pmccntr.md) in Secure state. When [PMCR](AArch32-pmcr.md).DP is 0, [PMCCNTR](AArch32-pmccntr.md) is not affected by this field.

If EL3 is not implemented and the Effective value of [SCR](AArch32-scr.md).NS is 0, then the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### when FEAT_PMUv3 is implemented

Secure Performance Monitors Enable. Controls event counting in Secure state.

| SPME | Meaning |
| --- | --- |
| 0b0 | If `ExternalSecureNoninvasiveDebugEnabled()` is FALSE, event counting is prohibited in Secure state, and if [PMCR](AArch32-pmcr.md).DP is 1, [PMCCNTR](AArch32-pmccntr.md) is disabled in Secure state. |
| 0b1 | Event counting and [PMCCNTR](AArch32-pmccntr.md) are not affected by this mechanism. |

If `ExternalSecureNoninvasiveDebugEnabled()` is TRUE, the event counters and [PMCCNTR](AArch32-pmccntr.md) are not affected by this field.

Otherwise, this field affects the operation of all event counters in Secure state, and if [PMCR](AArch32-pmcr.md).DP is 1, the operation of [PMCCNTR](AArch32-pmccntr.md) in Secure state. When [PMCR](AArch32-pmcr.md).DP is 0, [PMCCNTR](AArch32-pmccntr.md) is not affected by this field.

If EL3 is not implemented and the Effective value of [SCR](AArch32-scr.md).NS is 0, then the Effective value of this field is 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bit [16]

Reserved, **RES0**.

#### SPD, bits [15:14]

AArch32 Secure self-hosted Privileged Debug. Enables or disables debug exceptions from EL3, other than Breakpoint Instruction exceptions.

| SPD | Meaning |
| --- | --- |
| 0b00 | Legacy mode. Debug exceptions from EL3 are enabled by the authentication interface. |
| 0b10 | Secure privileged debug disabled. Debug exceptions from EL3 are disabled. |
| 0b11 | Secure privileged debug enabled. Debug exceptions from EL3 are enabled. |

Other values are reserved, and have the **CONSTRAINED UNPREDICTABLE** behavior that they must have the same behavior as `0b00`. Software must not rely on this property as the behavior of reserved values might change in a future revision of the architecture.

This field has no effect on Breakpoint Instruction exceptions. These are always enabled.

This field is ignored in Non-secure state.

If debug exceptions from EL3 are enabled, then debug exceptions from Secure EL0 are also enabled.

Otherwise, debug exceptions from Secure EL0 are enabled only if the value of [SDER](AArch32-sder.md).SUIDEN is 1.

If EL3 is not implemented and the Effective value of [SCR](AArch32-scr.md).NS is 0, then the Effective value of this field is `0b11`.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'00'`.

#### Bits [13:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0001, CRm = 0b0011, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL3) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsCurrentSecurityState(SS_Secure) then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsCurrentSecurityState(SS_Secure) then
        AArch64_AArch32SystemAccessTrap(EL3, 0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    R(t) = SDCR();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0001, CRm = 0b0011, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL3) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsCurrentSecurityState(SS_Secure) then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsCurrentSecurityState(SS_Secure) then
        AArch64_AArch32SystemAccessTrap(EL3, 0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if CP15SDISABLE2 == HIGH then
        Undefined();
    else
        SDCR() = R(t);
    end;
end;
```
