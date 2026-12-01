# DAIF — Interrupt Mask Bits

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-daif.html)

Allows access to the interrupt mask bits.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DAIF are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

DAIF is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:10]` | RES0 |
| `[9]` | D |
| `[8]` | A |
| `[7]` | I |
| `[6]` | F |
| `[5:0]` | RES0 |

#### Bits [63:10]

Reserved, **RES0**.

#### D, bit [9]

Process state D mask.

| D | Meaning |
| --- | --- |
| 0b0 | Watchpoint, Breakpoint, and Software Step exceptions targeted at the current Exception level are not masked. |
| 0b1 | Watchpoint, Breakpoint, and Software Step exceptions targeted at the current Exception level are masked. |

When the target Exception level of the debug exception is higher than the current Exception level, the exception is not masked by this bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

#### A, bit [8]

SError exception mask bit.

| A | Meaning |
| --- | --- |
| 0b0 | Exception not masked. |
| 0b1 | Exception masked. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

#### I, bit [7]

IRQ mask bit.

| I | Meaning |
| --- | --- |
| 0b0 | Exception not masked. |
| 0b1 | Exception masked. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

#### F, bit [6]

FIQ mask bit.

| F | Meaning |
| --- | --- |
| 0b0 | Exception not masked. |
| 0b1 | Exception masked. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

#### Bits [5:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, DAIF
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0010, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0InHost() || SCTLR_EL1().UMA == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        X{64}(t) = Zeros{54} :: PSTATE.[D,A,I,F] :: Zeros{6};
    end;
elsif PSTATE.EL == EL1 then
    X{64}(t) = Zeros{54} :: PSTATE.[D,A,I,F] :: Zeros{6};
elsif PSTATE.EL == EL2 then
    X{64}(t) = Zeros{54} :: PSTATE.[D,A,I,F] :: Zeros{6};
elsif PSTATE.EL == EL3 then
    X{64}(t) = Zeros{54} :: PSTATE.[D,A,I,F] :: Zeros{6};
end;
```

```asm
MSR DAIF, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0010, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    if EffectivelyAtEL0InHost() || SCTLR_EL1().UMA == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        PSTATE.[D,A,I,F] = X{64}(t)[9:6];
    end;
elsif PSTATE.EL == EL1 then
    PSTATE.[D,A,I,F] = X{64}(t)[9:6];
elsif PSTATE.EL == EL2 then
    PSTATE.[D,A,I,F] = X{64}(t)[9:6];
elsif PSTATE.EL == EL3 then
    PSTATE.[D,A,I,F] = X{64}(t)[9:6];
end;
```

```asm
MSR DAIFSet, #<imm>
```

Encoding: `(op0 = 0b00, op1 = 0b011, CRn = 0b0100, op2 = 0b110)`

```asm
MSR DAIFClr, #<imm>
```

Encoding: `(op0 = 0b00, op1 = 0b011, CRn = 0b0100, op2 = 0b111)`
