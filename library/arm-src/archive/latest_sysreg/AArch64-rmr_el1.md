# RMR_EL1 — Reset Management Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-rmr_el1.html)

When this register is implemented:

- A write to the register at EL1 can request a Warm reset.
- If EL1 can use all Execution states, this register specifies the Execution state that the PE boots into on a Warm reset.

### Configuration

AArch64 System register RMR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [RMR[31:0]](AArch32-rmr.md) when the highest implemented Exception level is EL1.

This register is present only when the highest implemented Exception level is EL1 and FEAT_AA64 is implemented. Otherwise, direct accesses to RMR_EL1 are **UNDEFINED**.

When EL1 is the highest implemented Exception level:

- If EL1 can use all Execution states then this register must be implemented.
- If EL1 cannot use AArch32 then it is **IMPLEMENTATION DEFINED** whether the register is implemented.

### Attributes

RMR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:2]` | RES0 |
| `[1]` | RR |
| `[0]` | AA64 |

#### Bits [63:2]

Reserved, **RES0**.

#### RR, bit [1]

Reset Request. Setting this bit to 1 requests a Warm reset.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### AA64, bit [0] when Implementation can reset into AArch32 state

Determines which Execution state the PE boots into after a Warm reset:

| AA64 | Meaning |
| --- | --- |
| 0b0 | AArch32. |
| 0b1 | AArch64. |

On coming out of the Warm reset, execution starts at the **IMPLEMENTATION DEFINED** reset vector address of the specified Execution state.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'1'`.

#### Otherwise

Reserved, RAO/WI.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, RMR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b0000, op2 = 0b010)`

```asl
if !(IsHighestEL(EL1) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL1 && IsHighestEL(EL1) then
    X{64}(t) = RMR_EL1();
else
    Undefined();
end;
```

```asm
MSR RMR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b0000, op2 = 0b010)`

```asl
if !(IsHighestEL(EL1) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL1 && IsHighestEL(EL1) then
    RMR_EL1() = X{64}(t);
else
    Undefined();
end;
```
