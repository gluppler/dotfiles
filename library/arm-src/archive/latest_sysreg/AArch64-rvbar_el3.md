# RVBAR_EL3 — Reset Vector Base Address Register (if EL3 implemented)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-rvbar_el3.html)

If EL3 is the highest Exception level implemented, contains the **IMPLEMENTATION DEFINED** address that execution starts from after reset when executing in AArch64 state.

### Configuration

This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to RVBAR_EL3 are **UNDEFINED**.

Only implemented if the highest Exception level implemented is EL3.

### Attributes

RVBAR_EL3 is a 64-bit register.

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
MRS <Xt>, RVBAR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b0000, op2 = 0b001)`

```asl
if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL3 && IsHighestEL(EL3) then
    X{64}(t) = RVBAR_EL3();
else
    Undefined();
end;
```
