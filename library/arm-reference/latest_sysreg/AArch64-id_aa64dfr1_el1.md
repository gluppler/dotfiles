# ID_AA64DFR1_EL1 — AArch64 Debug Feature Register 1

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64dfr1_el1.html)

Provides top-level information about the debug system in AArch64.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64DFR1_EL1 are **UNDEFINED**.

### Attributes

ID_AA64DFR1_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:56]` | ABL_CMPs |
| `[55:52]` | DPFZS |
| `[51:48]` | EBEP |
| `[47:44]` | ITE |
| `[43:40]` | ABLE |
| `[39:36]` | PMICNTR |
| `[35:32]` | SPMU |
| `[31:24]` | CTX_CMPs |
| `[23:16]` | WRPs |
| `[15:8]` | BRPs |
| `[7:0]` | SYSPMUID |

#### ABL_CMPs, bits [63:56] when FEAT_ABLE is implemented

Number of breakpoints that support address linking, minus 1.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ABL_CMPs | Meaning |
| --- | --- |
| 0x00..0x3F | Number of breakpoints that support address linking minus 1. |

All other values are reserved.

The number of breakpoints that support address linking is never more than either the number of breakpoints or the number of watchpoints.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### DPFZS, bits [55:52]

Behavior of the cycle counter when event counting is frozen by a Statistical Profiling management event.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DPFZS | Meaning |
| --- | --- |
| 0b0000 | The cycle counter [PMCCNTR_EL0](AArch64-pmccntr_el0.md) is never affected by [PMCR_EL0](AArch64-pmcr_el0.md).FZS. |
| 0b0001 | The cycle counter [PMCCNTR_EL0](AArch64-pmccntr_el0.md) does not count when [PMCR_EL0](AArch64-pmcr_el0.md).DP is 1 and counting by event counters accessible to EL1 is frozen by the [PMCR_EL0](AArch64-pmcr_el0.md).FZS mechanism. |

FEAT_SPE_DPFZS implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### EBEP, bits [51:48]

Exception-based event profiling.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EBEP | Meaning |
| --- | --- |
| 0b0000 | Exception-based event profiling not implemented. |
| 0b0001 | Exception-based event profiling implemented. |

All other values are reserved.

FEAT_EBEP implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### ITE, bits [47:44]

Instrumentation Trace Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ITE | Meaning |
| --- | --- |
| 0b0000 | Instrumentation Trace Extension not implemented. |
| 0b0001 | Instrumentation Trace Extension implemented. |

All other values are reserved.

FEAT_ITE implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### ABLE, bits [43:40]

Address Breakpoint Linking Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ABLE | Meaning |
| --- | --- |
| 0b0000 | Address Breakpoint Linking Extension not implemented. |
| 0b0001 | Address Breakpoint Linking Extension implemented. |

All other values are reserved.

FEAT_ABLE implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### PMICNTR, bits [39:36]

PMU fixed-function instruction counter.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PMICNTR | Meaning |
| --- | --- |
| 0b0000 | PMU fixed-function instruction counter not implemented. |
| 0b0001 | PMU fixed-function instruction counter implemented. |

All other values are reserved.

FEAT_PMUv3_ICNTR implements the functionality identified by the value `0b0001`.

If FEAT_PMUv3 is not implemented, then the only permitted value is `0b0000`.

Access to this field is **RO**.

#### SPMU, bits [35:32]

System PMU extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SPMU | Meaning |
| --- | --- |
| 0b0000 | System PMU extension not implemented. |
| 0b0001 | System PMU extension implemented. |
| 0b0010 | As `0b0001`, and adds support for SPMZR_EL0. |

All other values are reserved.

FEAT_SPMU implements the functionality identified by the value `0b0001`.

FEAT_SPMU2 implements the functionality identified by the value `0b0010`.

From Armv9.5, the value `0b0001` is not permitted.

Access to this field is **RO**.

#### CTX_CMPs, bits [31:24]

Context-aware breakpoints.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CTX_CMPs | Meaning |
| --- | --- |
| 0x00 | [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).CTX_CMPs is the number of context-aware breakpoints, minus 1. |
| 0x01..0x3F | Number of context-aware breakpoints minus 1. |

All other values are reserved.

If 16 or fewer context-aware breakpoints are implemented, then the value of this field is either `0x00` or the same as [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).CTX_CMPs. If more than 16 context-aware breakpoints are implemented, then the value `0x00` is not permitted.

Values greater than ID_AA64DFR1_EL1.BRPs are not permitted.

Access to this field is **RO**.

#### WRPs, bits [23:16]

Watchpoints.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| WRPs | Meaning |
| --- | --- |
| 0x00 | [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).WRPs is the number of watchpoints, minus 1. |
| 0x01..0x3F | Number of watchpoints minus 1. |

All other values are reserved.

Access to this field is **RO**.

#### BRPs, bits [15:8]

Breakpoints.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BRPs | Meaning |
| --- | --- |
| 0x00 | [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).BRPs is the number of breakpoints, minus 1. |
| 0x01..0x3F | Number of breakpoints minus 1. |

All other values are reserved.

If more than 16 breakpoints are implemented, or the index of the highest numbered context-aware breakpoint is not the number of breakpoints minus 1, then the value `0x00` is not permitted.

Nonzero values less than [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).BRPs are not permitted.

Access to this field is **RO**.

#### SYSPMUID, bits [7:0] when FEAT_SPMU is implemented

System PMU ID. Indicates the largest value that can be written to [SPMSELR_EL0](AArch64-spmselr_el0.md).SYSPMUSEL.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SYSPMUID | Meaning |
| --- | --- |
| 0x00..0x1F | The largest supported value that can be written to [SPMSELR_EL0](AArch64-spmselr_el0.md).SYSPMUSEL. |

All other values are reserved.

Since System PMUs might not be contiguously accessible, this field does not necessarily indicate the total number of accessible System PMUs.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64DFR1_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0101, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    UnimplementedIDRegister();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_IDST) then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64DFR1_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64DFR1_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64DFR1_EL1();
end;
```
