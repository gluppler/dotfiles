# TCO — Tag Check Override

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tco.html)

When FEAT_MTE is implemented, this register allows tag checks to be disabled globally.

When FEAT_MTE2 is not implemented, it is **IMPLEMENTATION DEFINED** if accesses to this register access PSTATE.TCO or are RAZ/WI.

### Configuration

This register is present only when FEAT_MTE is implemented. Otherwise, direct accesses to TCO are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

TCO is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:26]` | RES0 |
| `[25]` | TCO |
| `[24:0]` | RES0 |

#### Bits [63:26]

Reserved, **RES0**.

#### TCO, bit [25]

Allows memory tag checks to be globally disabled.

| TCO | Meaning |
| --- | --- |
| 0b0 | Loads and Stores are not affected by this control. |
| 0b1 | Loads and Stores are unchecked. |

#### Bits [24:0]

Reserved, **RES0**.

## Access Instructions

For information about the operation of the MSR (immediate) accessor, see MSR (immediate).

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TCO
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0010, op2 = 0b111)`

```asl
if !IsFeatureImplemented(FEAT_MTE) then
    Undefined();
elsif PSTATE.EL == EL0 then
    X{64}(t) = Zeros{38} :: PSTATE.TCO :: Zeros{25};
elsif PSTATE.EL == EL1 then
    X{64}(t) = Zeros{38} :: PSTATE.TCO :: Zeros{25};
elsif PSTATE.EL == EL2 then
    X{64}(t) = Zeros{38} :: PSTATE.TCO :: Zeros{25};
elsif PSTATE.EL == EL3 then
    X{64}(t) = Zeros{38} :: PSTATE.TCO :: Zeros{25};
end;
```

```asm
MSR TCO, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0010, op2 = 0b111)`

```asl
if !IsFeatureImplemented(FEAT_MTE) then
    Undefined();
elsif PSTATE.EL == EL0 then
    PSTATE.TCO = X{64}(t)[25];
elsif PSTATE.EL == EL1 then
    PSTATE.TCO = X{64}(t)[25];
elsif PSTATE.EL == EL2 then
    PSTATE.TCO = X{64}(t)[25];
elsif PSTATE.EL == EL3 then
    PSTATE.TCO = X{64}(t)[25];
end;
```

```asm
MSR TCO, #<imm>
```

Encoding: `(op0 = 0b00, op1 = 0b011, CRn = 0b0100, op2 = 0b100)`
