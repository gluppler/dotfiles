# SP_EL3 — Stack Pointer (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-sp_el3.html)

Holds the stack pointer associated with EL3. The value of [SPSel](AArch64-spsel.md).SP determines the current stack pointer.

### Configuration

This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SP_EL3 are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

SP_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | StackPointer |

#### StackPointer, bits [63:0]

Stack pointer.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

This register is not accessible using MRS and MSR instructions.

When the value of [SPSel](AArch64-spsel.md).SP is 1, this register is accessible at EL3 as the current stack pointer.

> When the value of [SPSel](AArch64-spsel.md).SP is 0, [SP_EL0](AArch64-sp_el0.md) is used as the current stack pointer at all Exception levels.
