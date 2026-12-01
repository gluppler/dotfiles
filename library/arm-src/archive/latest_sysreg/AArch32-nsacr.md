# NSACR — Non-Secure Access Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-nsacr.html)

When EL3 is implemented and can use AArch32, defines the Non-secure access permissions to Trace, Advanced SIMD and floating-point functionality. Also includes **IMPLEMENTATION DEFINED** bits that can define Non-secure access permissions for **IMPLEMENTATION DEFINED** functionality.

### Configuration

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to NSACR are **UNDEFINED**.

> In AArch64 state, the NSACR controls are replaced by controls in [CPTR_EL3](AArch64-cptr_el3.md).

### Attributes

NSACR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:21]` | RES0 |
| `[20]` | NSTRCDIS |
| `[19]` | RES0 |
| `[18:16]` | IMPLEMENTATION DEFINED |
| `[15]` | NSASEDIS |
| `[14:12]` | RES0 |
| `[11]` | cp11 |
| `[10]` | cp10 |
| `[9:0]` | RES0 |

If EL3 is implemented and is using AArch64 then:

- Any read of the NSACR from Non-secure EL2 or Non-secure EL1 returns a value of `0x00000C00`.
- Any read or write to NSACR from Secure EL1 is trapped as an exception to EL3.

If EL3 is not implemented, then any read of the NSACR from EL2 or EL1 returns a value of `0x00000C00`.

#### Bits [31:21]

Reserved, **RES0**.

#### NSTRCDIS, bit [20]

Disables Non-secure System register accesses to all implemented trace System registers.

| NSTRCDIS | Meaning |
| --- | --- |
| 0b0 | This control has no effect on:<br>• System register access to implemented trace System registers.<br>• The behavior of [CPACR](AArch32-cpacr.md).TRCDIS and [HCPTR](AArch32-hcptr.md).TTA. |
| 0b1 | Non-secure System register accesses to all implemented trace System registers are disabled, meaning:<br>• [CPACR](AArch32-cpacr.md).TRCDIS behaves as RAO/WI in Non-secure state, regardless of its actual value.<br>• [HCPTR](AArch32-hcptr.md).TTA behaves as RAO/WI, regardless of its actual value. |

The implementation of this field must correspond to the implementation of the [CPACR](AArch32-cpacr.md).TRCDIS field:

- If [CPACR](AArch32-cpacr.md).TRCDIS is RAZ/WI, this field is RAZ/WI.
- If [CPACR](AArch32-cpacr.md).TRCDIS is RW, this field is RW.

> - FEAT_ETMv4 and FEAT_ETE do not permit EL0 to access the trace System registers. EL0 accesses to the trace System registers are **UNDEFINED**.
> - The Arm architecture does not provide Non-secure access controls on trace register accesses through the optional memory-mapped external debug interface.

System register accesses to the trace System registers can have side-effects. When a System register access is trapped, any side-effects that are normally associated with the access do not occur before the exception is taken.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Bit [19]

Reserved, **RES0**.

#### IMPLEMENTATION DEFINED, bits [18:16]

**IMPLEMENTATION DEFINED**.

#### NSASEDIS, bit [15]

Disables Non-secure access to the Advanced SIMD functionality.

| NSASEDIS | Meaning |
| --- | --- |
| 0b0 | This control has no effect on:<br>• Non-secure access to Advanced SIMD functionality.<br>• The behavior of [CPACR](AArch32-cpacr.md).ASEDIS and [HCPTR](AArch32-hcptr.md).TASE. |
| 0b1 | Non-secure access to the Advanced SIMD functionality is disabled, meaning:<br>• [CPACR](AArch32-cpacr.md).ASEDIS behaves as RAO/WI in Non-secure state, regardless of its actual value.<br>• [HCPTR](AArch32-hcptr.md).TASE behaves as RAO/WI, regardless of its actual value. |

The implementation of this field must correspond to the implementation of the [CPACR](AArch32-cpacr.md).ASEDIS field:

- If [CPACR](AArch32-cpacr.md).ASEDIS is **RES0**, this field is **RES0**. If the implementation does not include Advanced SIMD and floating-point functionality, this field is **RES0**.
- If [CPACR](AArch32-cpacr.md).ASEDIS is RAZ/WI, this field is RAZ/WI.
- If [CPACR](AArch32-cpacr.md).ASEDIS is RW, this field is RW.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Bits [14:12]

Reserved, **RES0**.

#### cp11, bit [11]

The value of this field is ignored. If this field is programmed with a different value to the cp10 field then this field is **UNKNOWN** on a direct read of the NSACR.

If the implementation does not include Advanced SIMD and floating-point functionality, this field is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### cp10, bit [10]

Enable Non-secure access to the Advanced SIMD and floating-point features. Possible values of the fields are:

| cp10 | Meaning |
| --- | --- |
| 0b0 | Advanced SIMD and floating-point features can be accessed only from Secure state. Any attempt to access this functionality from Non-secure state is **UNDEFINED**.<br>When the PE is in Non-secure state:<br>• The [CPACR](AArch32-cpacr.md).{cp11, cp10} fields ignore writes and read as `0b00`, access denied.<br>• The [HCPTR](AArch32-hcptr.md).{TCP11, TCP10} fields behave as RAO/WI, regardless of their actual values. |
| 0b1 | Advanced SIMD and floating-point features can be accessed from both Security states. |

If Non-secure access to the Advanced SIMD and floating-point functionality is enabled, the [CPACR](AArch32-cpacr.md) must be checked to determine the level of access that is permitted.

The Advanced SIMD and floating-point features controlled by these fields are:

- Execution of any floating-point or Advanced SIMD instruction.
- Any access to the Advanced SIMD and floating-point registers D0-D31 and their views as S0-S31 and Q0-Q15.
- Any access to the [FPSCR](AArch32-fpscr.md), [FPSID](AArch32-fpsid.md), [MVFR0](AArch32-mvfr0.md), [MVFR1](AArch32-mvfr1.md), [MVFR2](AArch32-mvfr2.md), or [FPEXC](AArch32-fpexc.md) System registers.

If the implementation does not include Advanced SIMD and floating-point functionality, this field is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [9:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0001, CRm = 0b0001, opc2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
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
    elsif !HaveEL(EL3) || (IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().NS == '1') then
        R(t) = Zeros{20} :: '1100' :: Zeros{8};
    else
        R(t) = NSACR();
    end;
elsif PSTATE.EL == EL2 then
    if !HaveEL(EL3) || (!ELUsingAArch32(EL3) && SCR_EL3().NS == '1') then
        R(t) = Zeros{20} :: '1100' :: Zeros{8};
    else
        R(t) = NSACR();
    end;
elsif PSTATE.EL == EL3 then
    R(t) = NSACR();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0001, CRm = 0b0001, opc2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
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
        NSACR() = R(t);
    end;
end;
```
