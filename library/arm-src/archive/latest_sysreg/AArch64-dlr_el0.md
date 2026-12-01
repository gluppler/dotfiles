# DLR_EL0 — Debug Link Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dlr_el0.html)

In Debug state, holds the address to restart from.

### Configuration

AArch64 System register DLR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [DLR[31:0]](AArch32-dlr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DLR_EL0 are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

DLR_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | ADDR |

#### ADDR, bits [63:0]

Restart address.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, DLR_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0101, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif !Halted() then
    Undefined();
else
    X{64}(t) = DLR_EL0();
end;
```

```asm
MSR DLR_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0101, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif !Halted() then
    Undefined();
else
    DLR_EL0() = X{64}(t);
end;
```
