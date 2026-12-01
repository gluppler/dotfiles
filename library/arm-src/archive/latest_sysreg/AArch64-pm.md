# PM — Profiling Exception Mask

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pm.html)

Allows access to the Profiling exception Mask bit.

### Configuration

This register is present only when (FEAT_EBEP is implemented, or FEAT_SPE_EXC is implemented, or FEAT_TRBE_EXC is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to PM are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

PM is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | PM |
| `[31:0]` | RES0 |

#### Bits [63:33]

Reserved, **RES0**.

#### PM, bit [32]

PMU Exception Mask.

| PM | Meaning |
| --- | --- |
| 0b0 | Does not cause the Profiling exception to be masked. |
| 0b1 | Causes the Profiling exception to be masked. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [31:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PM
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0100, CRm = 0b0011, op2 = 0b001)`

```asl
if !((IsFeatureImplemented(FEAT_EBEP) || IsFeatureImplemented(FEAT_SPE_EXC) || IsFeatureImplemented(FEAT_TRBE_EXC)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    X{64}(t) = Zeros{31} :: PSTATE.PM :: Zeros{32};
elsif PSTATE.EL == EL2 then
    X{64}(t) = Zeros{31} :: PSTATE.PM :: Zeros{32};
elsif PSTATE.EL == EL3 then
    X{64}(t) = Zeros{31} :: PSTATE.PM :: Zeros{32};
end;
```

```asm
MSR PM, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0100, CRm = 0b0011, op2 = 0b001)`

```asl
if !((IsFeatureImplemented(FEAT_EBEP) || IsFeatureImplemented(FEAT_SPE_EXC) || IsFeatureImplemented(FEAT_TRBE_EXC)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    PSTATE.PM = X{64}(t)[32];
elsif PSTATE.EL == EL2 then
    PSTATE.PM = X{64}(t)[32];
elsif PSTATE.EL == EL3 then
    PSTATE.PM = X{64}(t)[32];
end;
```

```asm
MSR PM, #<imm>
```

Encoding: `(op0 = 0b00, op1 = 0b001, CRn = 0b0100, CRm = 0b001x, op2 = 0b000)`
