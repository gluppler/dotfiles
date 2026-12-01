# FPCR — Floating-point Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-fpcr.html)

Controls behavior of the floating-point instructions.

### Configuration

AArch64 System register FPCR bits [26:15] are architecturally mapped to AArch32 System register [FPSCR[26:15]](AArch32-fpscr.md).

AArch64 System register FPCR bits [12:8] are architecturally mapped to AArch32 System register [FPSCR[12:8]](AArch32-fpscr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to FPCR are **UNDEFINED**.

It is **IMPLEMENTATION DEFINED** whether the Len and Stride fields can be programmed to nonzero values, which will cause some AArch32 floating-point instruction encodings to be **UNDEFINED**, or whether these fields are RAZ.

This register is a Special-purpose register.

### Attributes

FPCR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:27]` | RES0 |
| `[26]` | AHP |
| `[25]` | DN |
| `[24]` | FZ |
| `[23:22]` | RMode |
| `[21:20]` | Stride |
| `[19]` | FZ16 |
| `[18:16]` | Len |
| `[15]` | IDE |
| `[14]` | RES0 |
| `[13]` | EBF |
| `[12]` | IXE |
| `[11]` | UFE |
| `[10]` | OFE |
| `[9]` | DZE |
| `[8]` | IOE |
| `[7:3]` | RES0 |
| `[2]` | NEP |
| `[1]` | AH |
| `[0]` | FIZ |

#### Bits [63:27]

Reserved, **RES0**.

#### AHP, bit [26]

Alternative half-precision control bit.

| AHP | Meaning |
| --- | --- |
| 0b0 | IEEE half-precision format selected. |
| 0b1 | Alternative half-precision format selected. |

This bit is used only for conversions between half-precision floating-point and other floating-point formats.

The data-processing instructions added as part of the FEAT_FP16 extension always use the IEEE half-precision format, and ignore the value of this bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### DN, bit [25]

Default NaN use for NaN propagation.

| DN | Meaning |
| --- | --- |
| 0b0 | NaN operands propagate through to the output of a floating-point operation. |
| 0b1 | Any operation involving one or more NaNs returns the default NaN.<br>This bit has no effect on the output of the `FABS` and `FNEG` instructions. This bit has no effect on the output of the `FMAX`, `FMAXP`, `FMAXV`, `FMIN`, `FMINP`, and `FMINV` instructions when FPCR.AH is 1. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### FZ, bit [24]

Flushing denormalized numbers to zero control bit.

| FZ | Meaning |
| --- | --- |
| 0b0 | If FPCR.AH is 0, the flushing to zero of single-precision and double-precision denormalized inputs to, and outputs of, floating-point instructions not enabled by this control, but other factors might cause the input denormalized numbers to be flushed to zero.<br>If FPCR.AH is 1, the flushing to zero of single-precision and double-precision denormalized outputs of floating-point instructions not enabled by this control, but other factors might cause the input denormalized numbers to be flushed to zero. |
| 0b1 | If FPCR.AH is 0, denormalized single-precision and double-precision inputs to, and outputs from, floating-point instructions are flushed to zero.<br>If FPCR.AH is 1, denormalized single-precision and double-precision outputs from floating-point instructions are flushed to zero. |

For more information, see 'Flushing denormalized numbers to zero' and the pseudocode of the floating-point instructions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### RMode, bits [23:22]

Rounding Mode control field.

| RMode | Meaning |
| --- | --- |
| 0b00 | Round to Nearest (RN) mode. |
| 0b01 | Round towards Plus Infinity (RP) mode. |
| 0b10 | Round towards Minus Infinity (RM) mode. |
| 0b11 | Round towards Zero (RZ) mode. |

The following instructions ignore this field and use Round to Nearest mode:

- All FP8 instructions, as described in 'Summary of FP8 instruction behaviors'.
- When FPCR.AH is 1, then the floating-point reciprocal estimate, step and exponent instructions, floating-point square root estimate and step instructions, and instructions that follow Alternate BFloat16 behaviors, as defined in 'Rounding'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Stride, bits [21:20]

This field has no function in AArch64 state, and nonzero values are ignored during execution in AArch64 state.

This field is included only for context saving and restoration of the AArch32 [FPSCR](AArch32-fpscr.md).Stride field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

When an implementation implements FPSCR.{Stride, Len} as RAZ, access to this field is **RAZ/WI**.

#### FZ16, bit [19] when FEAT_FP16 is implemented

Flushing denormalized numbers to zero control bit on half-precision data-processing instructions.

| FZ16 | Meaning |
| --- | --- |
| 0b0 | For some instructions, this bit disables flushing to zero of inputs and outputs that are half-precision denormalized numbers. |
| 0b1 | Flushing denormalized numbers to zero enabled.<br>For some instructions that do not convert a half-precision input to a higher precision output, this bit enables flushing to zero of inputs and outputs that are half-precision denormalized numbers. |

For more information, see 'Flushing denormalized numbers to zero' and the pseudocode of the floating-point instructions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Len, bits [18:16]

This field has no function in AArch64 state, and nonzero values are ignored during execution in AArch64 state.

This field is included only for context saving and restoration of the AArch32 [FPSCR](AArch32-fpscr.md).Len field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

When an implementation implements FPSCR.{Stride, Len} as RAZ, access to this field is **RAZ/WI**.

#### IDE, bit [15]

Input Denormal floating-point exception trap enable.

| IDE | Meaning |
| --- | --- |
| 0b0 | Untrapped exception handling selected. If the floating-point exception occurs, the [FPSR](AArch64-fpsr.md).IDC bit is set to 1. |
| 0b1 | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the [FPSR](AArch64-fpsr.md).IDC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.IDE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_TRAPFPE is not implemented.
  - floating-point exception traps are disabled.

#### Bit [14]

Reserved, **RES0**.

#### EBF, bit [13] when FEAT_EBF16 is implemented

The value of this bit controls the numeric behaviors of BFloat16 dot product calculations performed by the BFDOT, BFMMLA, BFMOPA, and BFMOPS instructions. If FEAT_SME2 is implemented, this also controls BFVDOT instruction.

When [ID_AA64ISAR1_EL1](AArch64-id_aa64isar1_el1.md).BF16 and [ID_AA64ZFR0_EL1](AArch64-id_aa64zfr0_el1.md).BF16 are `0b0010`, the PE supports the FPCR.EBF field. Otherwise, FPCR.EBF is **RES0**.

| EBF | Meaning |
| --- | --- |
| 0b0 | These instructions use the standard BFloat16 behaviors:<br>• Ignoring the FPCR.RMode control and using the rounding mode defined for BFloat16. For more information, see 'Round to Odd mode'.<br>• Flushing denormalized inputs and outputs to zero, as if the FPCR.FZ and FPCR.FIZ controls had the value '1'.<br>• Performing unfused multiplies and additions with intermediate rounding of all products and sums. |
| 0b1 | These instructions use the extended BFloat16 behaviors:<br>• Supporting all four IEEE 754 rounding modes selected by the FPCR.RMode control.<br>• Optionally, flushing denormalized inputs and outputs to zero, as governed by the FPCR.FZ and FPCR.FIZ controls.<br>• Performing a fused two-way sum-of-products for each pair of adjacent BFloat16 elements, without intermediate rounding of the products, but rounding the single-precision sum before addition to the accumulator.<br>• Generating the default NaN as intermediate sum-of-products when any multiplier input is a NaN, or any product is infinity × 0.0, or there are infinite products with differing signs.<br>• Generating an intermediate sum-of-products of the same infinity when there are infinite products all with the same sign. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### IXE, bit [12]

Inexact floating-point exception trap enable.

| IXE | Meaning |
| --- | --- |
| 0b0 | Untrapped exception handling selected. If the floating-point exception occurs, the [FPSR](AArch64-fpsr.md).IXC bit is set to 1. |
| 0b1 | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the [FPSR](AArch64-fpsr.md).IXC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.IXE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_TRAPFPE is not implemented.
  - floating-point exception traps are disabled.

#### UFE, bit [11]

Underflow floating-point exception trap enable.

| UFE | Meaning |
| --- | --- |
| 0b0 | Untrapped exception handling selected. If the floating-point exception occurs, the [FPSR](AArch64-fpsr.md).UFC bit is set to 1. |
| 0b1 | Trapped exception handling selected. If the floating-point exception occurs and Flush-to-zero is not enabled, the PE does not update the [FPSR](AArch64-fpsr.md).UFC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.UFE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_TRAPFPE is not implemented.
  - floating-point exception traps are disabled.

#### OFE, bit [10]

Overflow floating-point exception trap enable.

| OFE | Meaning |
| --- | --- |
| 0b0 | Untrapped exception handling selected. If the floating-point exception occurs, the [FPSR](AArch64-fpsr.md).OFC bit is set to 1. |
| 0b1 | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the [FPSR](AArch64-fpsr.md).OFC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.OFE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_TRAPFPE is not implemented.
  - floating-point exception traps are disabled.

#### DZE, bit [9]

Divide by Zero floating-point exception trap enable.

| DZE | Meaning |
| --- | --- |
| 0b0 | Untrapped exception handling selected. If the floating-point exception occurs, the [FPSR](AArch64-fpsr.md).DZC bit is set to 1. |
| 0b1 | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the [FPSR](AArch64-fpsr.md).DZC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.DZE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_TRAPFPE is not implemented.
  - floating-point exception traps are disabled.

#### IOE, bit [8]

Invalid Operation floating-point exception trap enable.

| IOE | Meaning |
| --- | --- |
| 0b0 | Untrapped exception handling selected. If the floating-point exception occurs, the [FPSR](AArch64-fpsr.md).IOC bit is set to 1. |
| 0b1 | Trapped exception handling selected. If the floating-point exception occurs, the PE does not update the [FPSR](AArch64-fpsr.md).IOC bit. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.IOE is treated as 0 for all purposes other than a direct read or write of the FPCR.

The Effective value of this bit controls both scalar and vector floating-point arithmetic.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_TRAPFPE is not implemented.
  - floating-point exception traps are disabled.

#### Bits [7:3]

Reserved, **RES0**.

#### NEP, bit [2] when FEAT_AFP is implemented

Controls how the output elements other than the lowest element of the vector are determined for Advanced SIMD scalar instructions.

| NEP | Meaning |
| --- | --- |
| 0b0 | Does not affect how the output elements other than the lowest are determined for Advanced SIMD scalar instructions. |
| 0b1 | The output elements other than the lowest are taken from the following registers:<br>• For 3-input scalar versions of the FMLA (by element) and FMLS (by element) instructions, the \<Hd\>, \<Sd\>, or \<Dd\> register.<br>• For 3-input versions of the FMADD, FMSUB, FNMADD, and FNMSUB instructions, the \<Ha\>, \<Sa\>, or \<Da\> register.<br>• For 2-input scalar versions of the FACGE, FACGT, FCMEQ (register), FCMGE (register), and FCMGT (register) instructions, the \<Hm\>, \<Sm\>, or \<Dm\> register.<br>• For 2-input scalar versions of the FABD, FADD (scalar), FDIV (scalar), FMAX (scalar), FMAXNM (scalar), FMIN (scalar), FMINNM (scalar), FMUL (by element), FMUL (scalar), FMULX (by element), FMULX, FNMUL (scalar), FRECPS, FRSQRTS, and FSUB (scalar) instructions, the \<Hn\>, \<Sn\>, or \<Dn\> register.<br>• For 1-input scalar versions of the following instructions, the \<Hd\>, \<Sd\>, or \<Dd\> register: The (vector) versions of the FCVTAS, FCVTAU, FCVTMS, FCVTMU, FCVTNS, FCVTNU, FCVTPS, and FCVTPU instructions. The (vector, fixed-point) and (vector, integer) versions of the FCVTZS, FCVTZU, SCVTF, and UCVTF instructions. The (scalar) versions of the FABS, FNEG, FRINT32X, FRINT32Z, FRINT64X, FRINT64Z, FRINTA, FRINTI, FRINTM, FRINTN, FRINTP, FRINTX, FRINTZ, and FSQRT instructions. The (scalar, fixed-point) and (scalar, integer) versions of the SCVTF and UCVTF instructions. The BFCVT, FCVT, FCVTXN, FRECPE, FRECPX, and FRSQRTE instructions. |

When the PE is in Streaming SVE mode, and FEAT_SME_FA64 is not implemented or not enabled, the value of FPCR.NEP is treated as 0 for all purposes other than a direct read or write of the FPCR.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### AH, bit [1] when FEAT_AFP is implemented

Alternate Handling. Controls alternate handling of floating-point numbers.

The Arm architecture supports two models for handling some of the corner cases of the floating-point behaviors, such as the nature of flushing of denormalized numbers, the detection of tininess and other exceptions and a range of other behaviors. The value of the FPCR.AH bit selects between these models.

For more information on the FPCR.AH bit, see 'Flushing denormalized numbers to zero', 'Floating-point exceptions and exception traps' and the pseudocode of the floating-point instructions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FIZ, bit [0] when FEAT_AFP is implemented

Flush Inputs to Zero. Controls whether single-precision, double-precision, and BFloat16 input operands that are denormalized numbers are flushed to zero.

| FIZ | Meaning |
| --- | --- |
| 0b0 | The flushing to zero of single-precision and double-precision denormalized inputs to floating-point instructions not enabled by this control, but other factors might cause the input denormalized numbers to be flushed to zero. |
| 0b1 | Denormalized single-precision and double-precision inputs to most floating-point instructions flushed to zero. |

For more information, see 'Flushing denormalized numbers to zero' and the pseudocode of the floating-point instructions.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, FPCR
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0100, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TFP == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0NotInHost() && CPACR_EL1().FPEN != '11' then
        if EL2Enabled() && EffectiveTGEforEL0Traps() == '1' then
            AArch64_SystemAccessTrap(EL2, 0x00);
        else
            AArch64_SystemAccessTrap(EL1, 0x07);
        end;
    elsif EffectivelyAtEL0InHost() && CPTR_EL2().FPEN != '11' then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x07);
        end;
    else
        X{64}(t) = FPCR();
    end;
elsif PSTATE.EL == EL1 then
    if CPACR_EL1().FPEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL1, 0x07);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x07);
        end;
    else
        X{64}(t) = FPCR();
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x07);
        end;
    else
        X{64}(t) = FPCR();
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TFP == '1' then
        AArch64_SystemAccessTrap(EL3, 0x07);
    else
        X{64}(t) = FPCR();
    end;
end;
```

```asm
MSR FPCR, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0100, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && CPTR_EL3().TFP == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0NotInHost() && CPACR_EL1().FPEN != '11' then
        if EL2Enabled() && EffectiveTGEforEL0Traps() == '1' then
            AArch64_SystemAccessTrap(EL2, 0x00);
        else
            AArch64_SystemAccessTrap(EL1, 0x07);
        end;
    elsif EffectivelyAtEL0InHost() && CPTR_EL2().FPEN != '11' then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x07);
        end;
    else
        FPCR() = X{64}(t);
    end;
elsif PSTATE.EL == EL1 then
    if CPACR_EL1().FPEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL1, 0x07);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x07);
        end;
    else
        FPCR() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().TFP == '1' then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif ELIsInHost(EL2) && CPTR_EL2().FPEN IN {'x0'} then
        AArch64_SystemAccessTrap(EL2, 0x07);
    elsif HaveEL(EL3) && CPTR_EL3().TFP == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x07);
        end;
    else
        FPCR() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TFP == '1' then
        AArch64_SystemAccessTrap(EL3, 0x07);
    else
        FPCR() = X{64}(t);
    end;
end;
```
