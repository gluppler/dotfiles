# SDER32_EL3 — AArch32 Secure Debug Enable Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-sder32_el3.html)

Allows access to the AArch32 register [SDER](AArch32-sder.md) from AArch64 state only. Its value has no effect on execution in AArch64 state.

### Configuration

AArch64 System register SDER32_EL3 bits [63:0] are architecturally mapped to AArch64 System register [SDER32_EL2[63:0]](AArch64-sder32_el2.md) when EL3 is implemented, EL2 is implemented, and FEAT_SEL2 is implemented.

AArch64 System register SDER32_EL3 bits [31:0] are architecturally mapped to AArch32 System register [SDER[31:0]](AArch32-sder.md) when EL3 is implemented.

This register is present only when EL3 is implemented, FEAT_AA32EL1 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to SDER32_EL3 are **UNDEFINED**.

### Attributes

SDER32_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:2]` | RES0 |
| `[1]` | SUNIDEN |
| `[0]` | SUIDEN |

#### Bits [63:2]

Reserved, **RES0**.

#### SUNIDEN, bit [1]

Secure User Non-Invasive Debug Enable.

| SUNIDEN | Meaning |
| --- | --- |
| 0b0 | This bit has no effect on non-invasive debug. |
| 0b1 | Non-invasive debug is allowed in Secure EL0 using AArch32. |

When Secure EL1 is using AArch32, the forms of non-invasive debug affected by this control are:

- The PC Sample-based Profiling Extension. See About the PC Sample-based Profiling Extension.
- When `SelfHostedTraceEnabled()` == FALSE, processor trace.
- Performance Monitors.

When Secure EL1 is using AArch64, this bit has no effect.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### SUIDEN, bit [0]

Secure User Invasive Debug Enable.

| SUIDEN | Meaning |
| --- | --- |
| 0b0 | This bit does not affect the generation of debug exceptions at Secure EL0. |
| 0b1 | If EL1 is using AArch32, debug exceptions from Secure EL0 are enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SDER32_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0001, op2 = 0b001)`

```asl
if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = SDER32_EL3();
end;
```

```asm
MSR SDER32_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0001, op2 = 0b001)`

```asl
if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    SDER32_EL3() = X{64}(t);
end;
```
