# PAN — Privileged Access Never

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pan.html)

Allows access to the Privileged Access Never bit.

### Configuration

This register is present only when FEAT_PAN is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PAN are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

PAN is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:23]` | RES0 |
| `[22]` | PAN |
| `[21:0]` | RES0 |

#### Bits [63:23]

Reserved, **RES0**.

#### PAN, bit [22]

Privileged Access Never.

| PAN | Meaning |
| --- | --- |
| 0b0 | Privileged reads and write are not disabled by this mechanism. |
| 0b1 | Disables privileged read and write accesses to addresses accessible at EL0 for an enabled stage 1 translation regime that defines the EL0 permissions. |

The value of this bit is usually preserved on taking an exception, except in the following situations:

- When the target of the exception is EL1, and the value of the [SCTLR_EL1](AArch64-sctlr_el1.md).SPAN bit is 0, this bit is set to 1.
- When the target of the exception is EL2, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, and the value of the [SCTLR_EL2](AArch64-sctlr_el2.md).SPAN bit is 0, this bit is set to 1.
- When the target of the exception is EL2, the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 0}, and the value of the [SCTLR_EL2](AArch64-sctlr_el2.md).SPAN bit is 0, the following applies:
  - If FEAT_NV3 is not implemented, it is **IMPLEMENTATION SPECIFIC** whether this bit is set to 1. Arm recommends that it is set to 1 in this case.
  - If FEAT_NV3 is implemented, this bit is set to 1.

#### Bits [21:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PAN
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0100, CRm = 0b0010, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_PAN) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    X{64}(t) = Zeros{41} :: PSTATE.PAN :: Zeros{22};
elsif PSTATE.EL == EL2 then
    X{64}(t) = Zeros{41} :: PSTATE.PAN :: Zeros{22};
elsif PSTATE.EL == EL3 then
    X{64}(t) = Zeros{41} :: PSTATE.PAN :: Zeros{22};
end;
```

```asm
MSR PAN, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0100, CRm = 0b0010, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_PAN) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    PSTATE.PAN = X{64}(t)[22];
elsif PSTATE.EL == EL2 then
    PSTATE.PAN = X{64}(t)[22];
elsif PSTATE.EL == EL3 then
    PSTATE.PAN = X{64}(t)[22];
end;
```

```asm
MSR PAN, #<imm>
```

Encoding: `(op0 = 0b00, op1 = 0b000, CRn = 0b0100, op2 = 0b100)`
