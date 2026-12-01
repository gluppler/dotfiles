# ELR_hyp — Exception Link Register (Hyp mode)

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-elr_hyp.html)

When taking an exception to Hyp mode, holds the address to return to.

### Configuration

AArch32 System register ELR_hyp bits [31:0] are architecturally mapped to AArch64 System register [ELR_EL2[31:0]](AArch64-elr_el2.md).

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to ELR_hyp are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

ELR_hyp is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | ADDR |

#### ADDR, bits [31:0]

Return address.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

ELR_hyp is accessible only at Hyp mode and Monitor mode.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS{<c>}{<q>} <Rd>, ELR_hyp
```

Encoding: `(R = 0b0, M = 0b1, M1 = 0b1110)`

```asm
MSR{<c>}{<q>} ELR_hyp, <Rn>
```

Encoding: `(R = 0b0, M = 0b1, M1 = 0b1110)`
