# ICC_PCR_EL3 — Interrupt Controller Interrupt Priority Control Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_pcr_el3.html)

Controls the Physical priority mask for the physical CPU interface for the EL3 Interrupt Domain.

### Configuration

This register is present only when FEAT_GCIE is implemented, EL3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_PCR_EL3 are **UNDEFINED**.

### Attributes

ICC_PCR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:5]` | RES0 |
| `[4:0]` | PRIORITY |

#### Bits [63:5]

Reserved, **RES0**.

#### PRIORITY, bits [4:0]

The priority mask for the EL3 Interrupt Domain.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_PCR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1000, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICC_PCR_EL3();
end;
```

```asm
MSR ICC_PCR_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1000, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    ICC_PCR_EL3() = X{64}(t);
end;
```
