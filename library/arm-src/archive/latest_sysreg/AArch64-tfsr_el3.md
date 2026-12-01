# TFSR_EL3 — Tag Fault Status Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tfsr_el3.html)

Holds accumulated Tag Check Faults occurring at EL3 that are not taken precisely.

### Configuration

This register is present only when FEAT_MTE_ASYNC is implemented or FEAT_MTE2 is implemented. Otherwise, direct accesses to TFSR_EL3 are **UNDEFINED**.

### Attributes

TFSR_EL3 is a 64-bit register.

## Field descriptions

### When FEAT_MTE_ASYNC is not implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RAZ |
| `[31:0]` | RAZ |

#### Bits [63:0]

Reserved, RAZ.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:1]` | RES0 |
| `[0]` | TF0 |

#### Bits [63:1]

Reserved, **RES0**.

#### TF0, bit [0]

Tag Check Fault. Asynchronously set to 1 when a Tag Check Fault using a virtual address with bit[55] == '0' occurs.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TFSR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0101, CRm = 0b0110, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = TFSR_EL3();
end;
```

```asm
MSR TFSR_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0101, CRm = 0b0110, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    TFSR_EL3() = X{64}(t);
end;
```
