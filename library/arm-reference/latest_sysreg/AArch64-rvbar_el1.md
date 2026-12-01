# RVBAR_EL1 — Reset Vector Base Address Register (if EL2 and EL3 not implemented)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-rvbar_el1.html)

If EL1 is the highest Exception level implemented, contains the **IMPLEMENTATION DEFINED** address that execution starts from after reset when executing in AArch64 state.

### Configuration

This register is present only when the highest implemented Exception level is EL1 and FEAT_AA64 is implemented. Otherwise, direct accesses to RVBAR_EL1 are **UNDEFINED**.

### Attributes

RVBAR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | ResetAddress |

#### ResetAddress, bits [63:0]

The **IMPLEMENTATION DEFINED** address that execution starts from after reset when executing in 64-bit state. Bits[1:0] of this register are 00, as this address must be aligned, and the address must be within the physical address size supported by the PE.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, RVBAR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b0000, op2 = 0b001)`

```asl
if !(IsHighestEL(EL1) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL1 && IsHighestEL(EL1) then
    X{64}(t) = RVBAR_EL1();
else
    Undefined();
end;
```
