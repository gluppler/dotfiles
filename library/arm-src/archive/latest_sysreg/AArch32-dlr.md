# DLR — Debug Link Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dlr.html)

In Debug state, holds the address to restart from.

### Configuration

AArch32 System register DLR bits [31:0] are architecturally mapped to AArch64 System register [DLR_EL0[31:0]](AArch64-dlr_el0.md).

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to DLR are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

DLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | ADDR |

#### ADDR, bits [31:0]

Restart address.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b011, CRn = 0b0100, CRm = 0b0101, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32) then
    Undefined();
elsif !Halted() then
    Undefined();
else
    R(t) = DLR();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b011, CRn = 0b0100, CRm = 0b0101, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32) then
    Undefined();
elsif !Halted() then
    Undefined();
else
    DLR() = R(t);
end;
```
