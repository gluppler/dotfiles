# RMR_EL2 — Reset Management Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-rmr_el2.html)

When this register is implemented:

- A write to the register at EL2 can request a Warm reset.
- If EL2 can use all Execution states, this register specifies the Execution state that the PE boots into on a Warm reset.

### Configuration

AArch64 System register RMR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [HRMR[31:0]](AArch32-hrmr.md).

This register is present only when the highest implemented Exception level is EL2 and FEAT_AA64 is implemented. Otherwise, direct accesses to RMR_EL2 are **UNDEFINED**.

When EL2 is the highest implemented Exception level:

- If EL2 can use all Execution states then this register must be implemented.
- If EL2 cannot use AArch32 then it is **IMPLEMENTATION DEFINED** whether the register is implemented.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

RMR_EL2 is a 64-bit register.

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
MRS <Xt>, RMR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b0000, op2 = 0b010)`

```asl
if !(IsHighestEL(EL2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL1 && IsHighestEL(EL2) && EffectiveHCR_EL2_NVx() IN {'xx1'} then
    AArch64_SystemAccessTrap(EL2, 0x18);
elsif PSTATE.EL == EL2 && IsHighestEL(EL2) then
    X{64}(t) = RMR_EL2();
else
    Undefined();
end;
```

```asm
MSR RMR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b0000, op2 = 0b010)`

```asl
if !(IsHighestEL(EL2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL1 && IsHighestEL(EL2) && EffectiveHCR_EL2_NVx() IN {'xx1'} then
    AArch64_SystemAccessTrap(EL2, 0x18);
elsif PSTATE.EL == EL2 && IsHighestEL(EL2) then
    RMR_EL2() = X{64}(t);
else
    Undefined();
end;
```
