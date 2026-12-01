# PMSFCR_EL1 — Sampling Filter Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmsfcr_el1.html)

Controls sample filtering. The filter is the logical AND of the filters controlled by FDS, FnE, FL, FT, and FE bits. For example, if PMSFCR_EL1.FE is 1 and PMSFCR_EL1.FT is 1, then only samples including the selected types and the selected events will be recorded.

### Configuration

This register is present only when FEAT_SPE is implemented. Otherwise, direct accesses to PMSFCR_EL1 are **UNDEFINED**.

### Attributes

PMSFCR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:53]` | RES0 |
| `[52:48]` | TYPEm |
| `[47:36]` | RES0 |
| `[35]` | nPBT |
| `[34:32]` | RES0 |
| `[31:21]` | RES0 |
| `[20:16]` | TYPE |
| `[15:5]` | RES0 |
| `[4]` | FDS |
| `[3]` | FnE |
| `[2]` | FL |
| `[1]` | FT |
| `[0]` | FE |

#### Bits [63:53]

Reserved, **RES0**.

#### TYPEm, bits [52:48]

### TYPEm encoding when FEAT_SPE_EFT is implemented

| Bits | Field |
| --- | --- |
| `[4]` | SIMDm |
| `[3]` | FPm |
| `[2]` | STm |
| `[1]` | LDm |
| `[0]` | Bm |

#### SIMDm, bit [4]

SIMD filter mask.

| SIMDm | Meaning |
| --- | --- |
| 0b0 | PMSFCR_EL1.SIMD controls whether SIMD operations are recorded as part of a Boolean-OR filter with other masked operation type filter controls. |
| 0b1 | PMSFCR_EL1.SIMD controls whether SIMD operations are recorded as part of a Boolean-AND filter with other unmasked operation type filter controls. |

This field is ignored by the PE when PMSFCR_EL1.FT is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### FPm, bit [3]

Floating-point filter mask.

| FPm | Meaning |
| --- | --- |
| 0b0 | PMSFCR_EL1.FP controls whether floating-point operations are recorded as part of a Boolean-OR filter with other masked operation type filter controls. |
| 0b1 | PMSFCR_EL1.FP controls whether floating-point operations are recorded as part of a Boolean-AND filter with other unmasked operation type filter controls. |

This field is ignored by the PE when PMSFCR_EL1.FT is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### STm, bit [2]

Store filter mask.

| STm | Meaning |
| --- | --- |
| 0b0 | PMSFCR_EL1.ST controls whether store operations are recorded as part of a Boolean-OR filter with other masked operation type filter controls. |
| 0b1 | PMSFCR_EL1.ST controls whether store operations are recorded as part of a Boolean-AND filter with other unmasked operation type filter controls. |

This field is ignored by the PE when PMSFCR_EL1.FT is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### LDm, bit [1]

Load filter mask.

| LDm | Meaning |
| --- | --- |
| 0b0 | PMSFCR_EL1.LD controls whether load operations are recorded as part of a Boolean-OR filter with other masked operation type filter controls. |
| 0b1 | PMSFCR_EL1.LD controls whether load operations are recorded as part of a Boolean-AND filter with other unmasked operation type filter controls. |

This field is ignored by the PE when PMSFCR_EL1.FT is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bm, bit [0]

Branch filter mask.

| Bm | Meaning |
| --- | --- |
| 0b0 | PMSFCR_EL1.B controls whether branch operations are recorded as part of a Boolean-OR filter with other masked operation type filter controls. |
| 0b1 | PMSFCR_EL1.B controls whether branch operations are recorded as part of a Boolean-AND filter with other unmasked operation type filter controls. |

This field is ignored by the PE when PMSFCR_EL1.FT is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### TYPEm encoding when FEAT_SPE_EFT is not implemented

| Bits | Field |
| --- | --- |
| `[4:0]` | RES0 |

#### Bits [4:0]

Reserved, **RES0**.

#### Bits [47:36]

Reserved, **RES0**.

#### nPBT, bit [35] when FEAT_SPE_PBTFILT is implemented

Previous branch target address packet sample disable. Disables recording of Previous branch target address packets.

| nPBT | Meaning |
| --- | --- |
| 0b0 | Previous branch target address packet recording is not disabled by this control. |
| 0b1 | Previous branch target address packet recording disabled. |

If this field is 0, then there might be **IMPLEMENTATION SPECIFIC** impacts on the performance of the PE while profiling is enabled.

For more information, see Controlling the data that is collected.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [34:21]

Reserved, **RES0**.

#### TYPE, bits [20:16]

### TYPE encoding

| Bits | Field |
| --- | --- |
| `[4]` | SIMD |
| `[3]` | FP |
| `[2]` | ST |
| `[1]` | LD |
| `[0]` | B |

#### SIMD, bit [4] when FEAT_SPE_EFT is implemented

SIMD filter enable.

| SIMD | Meaning |
| --- | --- |
| 0b0 | If PMSFCR_EL1.SIMDm is 1, then record only operations that are not SIMD operations.<br>Otherwise, do not record SIMD operations, unless allowed by another operation type filter. |
| 0b1 | If PMSFCR_EL1.SIMDm is 1, then record only operations that are SIMD operations.<br>Otherwise, record all SIMD operations. |

This field is ignored by the PE and no records are removed by this filter when any of the following apply:

- PMSFCR_EL1.FT is 0.
- PMSFCR_EL1.SIMDm is 0 and the values of the PMSFCR_EL1.{SIMD, FP, ST, LD, B} bits for which the corresponding PMSFCR_EL1.{SIMDm, FPm, STm, LDm, Bm} bit is zero are all zero.

For filtering purposes, SIMD operations means all Advanced SIMD, SVE, and SME SIMD operations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FP, bit [3] when FEAT_SPE_EFT is implemented

Floating-point filter enable.

| FP | Meaning |
| --- | --- |
| 0b0 | If PMSFCR_EL1.FPm is 1, then record only operations that are not floating-point operations.<br>Otherwise, do not record floating-point operations, unless allowed by another operation type filter. |
| 0b1 | If PMSFCR_EL1.FPm is 1, then record only operations that are floating-point operations.<br>Otherwise, record all floating-point operations. |

This field is ignored by the PE and no records are removed by this filter when any of the following apply:

- PMSFCR_EL1.FT is 0.
- PMSFCR_EL1.FPm is 0 and the values of the PMSFCR_EL1.{SIMD, FP, ST, LD, B} bits for which the corresponding PMSFCR_EL1.{SIMDm, FPm, STm, LDm, Bm} bit is zero are all zero.

For filtering purposes, floating-point operations means all scalar, Advanced SIMD, SVE, and SME floating-point operations, as defined by the FP_SPEC event.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ST, bit [2]

Store filter enable.

| ST | Meaning |
| --- | --- |
| 0b0 | If FEAT_SPE_EFT is implemented and PMSFCR_EL1.STm is 1, then record only operations that are not store operations.<br>Otherwise, do not record store operations, unless allowed by another operation type filter. |
| 0b1 | If FEAT_SPE_EFT is implemented and PMSFCR_EL1.STm is 1, then record only operations that are store operations.<br>Otherwise, record all store operations. |

This field is ignored by the PE and no records are removed by this filter when any of the following apply:

- PMSFCR_EL1.FT is 0.
- FEAT_SPE_EFT is implemented, PMSFCR_EL1.STm is 0, and the values of the PMSFCR_EL1.{SIMD, FP, ST, LD, B} bits for which the corresponding PMSFCR_EL1.{SIMDm, FPm, STm, LDm, Bm} bit is zero are all zero.

For filtering purposes, store operations includes vector stores and all atomic operations.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### LD, bit [1]

Load filter enable.

| LD | Meaning |
| --- | --- |
| 0b0 | If FEAT_SPE_EFT is implemented and PMSFCR_EL1.LDm is 1, then record only operations that are not load operations.<br>Otherwise, do not record load operations, unless allowed by another operation type filter. |
| 0b1 | If FEAT_SPE_EFT is implemented and PMSFCR_EL1.LDm is 1, then record only operations that are load operations.<br>Otherwise, record all load operations. |

This field is ignored by the PE and no records are removed by this filter when any of the following apply:

- PMSFCR_EL1.FT is 0.
- FEAT_SPE_EFT is implemented, PMSFCR_EL1.LDm is 0, and the values of the PMSFCR_EL1.{SIMD, FP, ST, LD, B} bits for which the corresponding PMSFCR_EL1.{SIMDm, FPm, STm, LDm, Bm} bit is zero are all zero.

For filtering purposes, load operations includes vector loads and atomic operations that return a value to the PE.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### B, bit [0]

Branch filter enable.

| B | Meaning |
| --- | --- |
| 0b0 | If FEAT_SPE_EFT is implemented and PMSFCR_EL1.Bm is 1, then record only operations that are not branch operations.<br>Otherwise, do not record branch operations. |
| 0b1 | If FEAT_SPE_EFT is implemented and PMSFCR_EL1.Bm is 1, then record only operations that are branch operations.<br>Otherwise, record all branch operations. |

This field is ignored by the PE and no records are removed by this filter when any of the following apply:

- PMSFCR_EL1.FT is 0.
- FEAT_SPE_EFT is implemented, PMSFCR_EL1.Bm is 0, and the values of the PMSFCR_EL1.{SIMD, FP, ST, LD, B} bits for which the corresponding PMSFCR_EL1.{SIMDm, FPm, STm, LDm, Bm} bit is zero are all zero.

For filtering purposes, branch operations includes exception returns.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [15:5]

Reserved, **RES0**.

#### FDS, bit [4] when FEAT_SPE_FDS is implemented

Filter by Data Source.

| FDS | Meaning |
| --- | --- |
| 0b0 | Data Source filtering disabled. |
| 0b1 | Data Source filtering enabled. Samples of load instructions reporting a Data Source not selected by [PMSDSFR_EL1](AArch64-pmsdsfr_el1.md) will not be recorded. |

If PMSFCR_EL1.FDS is 1 and [PMSDSFR_EL1](AArch64-pmsdsfr_el1.md) is zero, then no load operations with a Data Source will be recorded.

Load operations without a Data Source and other sampled operations are unaffected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FnE, bit [3] when FEAT_SPE_FnE is implemented

Filter by event, inverted.

| FnE | Meaning |
| --- | --- |
| 0b0 | Inverted event filtering disabled. |
| 0b1 | Inverted event filtering enabled. Samples including the events selected by [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md) will not be recorded. |

If any of the following are true, then for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded or the PE behaves as if PMSFCR_EL1.FnE is 0:

- PMSFCR_EL1.FnE is 1 and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md) is zero.
- PMSFCR_EL1.FnE is 1, PMSFCR_EL1.FE is 1, and there exists a value x such that [PMSEVFR_EL1](AArch64-pmsevfr_el1.md).E[x] is 1 and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[x] is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FL, bit [2]

Filter by latency.

| FL | Meaning |
| --- | --- |
| 0b0 | Latency filtering disabled. |
| 0b1 | Latency filtering enabled. Samples with a total latency less than PMSLATFR_EL1.MINLAT will not be recorded. |

If PMSFCR_EL1.FL is 1 and PMSLATFR_EL1.MINLAT is zero, then for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded or the PE behaves as if PMSFCR_EL1.FL is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### FT, bit [1]

Filter by type. The filter is controlled by the TYPE and, if FEAT_SPE_EFT is implemented, TYPEm fields.

| FT | Meaning |
| --- | --- |
| 0b0 | Type filtering disabled. |
| 0b1 | Type filtering enabled. Samples not one of the selected types will not be recorded. |

Type filtering filters according to the type of the sampled operation.

If FEAT_SPE_EFT is not implemented, PMSFCR_EL1.FT is 1, and the PMSFCR_EL1.{ST, LD, B} bits are all zero, then for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded or the PE behaves as if PMSFCR_EL1.FT is 0.

For more information, see Filtering by operation type.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### FE, bit [0]

Filter by event.

| FE | Meaning |
| --- | --- |
| 0b0 | Event filtering disabled. |
| 0b1 | Event filtering enabled. Samples not including the events selected by [PMSEVFR_EL1](AArch64-pmsevfr_el1.md) will not be recorded. |

If any of the following are true, then for each sampled operation, it is **CONSTRAINED UNPREDICTABLE** whether the sample is discarded or the PE behaves as if PMSFCR_EL1.FE is 0:

- PMSFCR_EL1.FE is 1 and [PMSEVFR_EL1](AArch64-pmsevfr_el1.md) is zero.
- FEAT_SPE_FnE is implemented, PMSFCR_EL1.FnE is 1, PMSFCR_EL1.FE is 1, and there exists a value x such that [PMSEVFR_EL1](AArch64-pmsevfr_el1.md).E[x] is 1 and [PMSNEVFR_EL1](AArch64-pmsnevfr_el1.md).E[x] is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMSFCR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1001, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_SPE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMSFCR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMS == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMSFCR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMSFCR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMSFCR_EL1();
end;
```

```asm
MSR PMSFCR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1001, CRm = 0b1001, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_SPE) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CheckMDCR_EL3_NSPBTrap() then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMSFCR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPMS == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMSFCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && CheckMDCR_EL3_NSPBTrap() then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMSFCR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PMSFCR_EL1() = X{64}(t);
end;
```
