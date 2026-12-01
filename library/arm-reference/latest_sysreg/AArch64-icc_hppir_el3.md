# ICC_HPPIR_EL3 — Interrupt Controller Physical Highest Priority Pending Interrupt Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_hppir_el3.html)

Reports the HPPI for the EL3 Interrupt Domain.

### Configuration

This register is present only when FEAT_GCIE is implemented, EL3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_HPPIR_EL3 are **UNDEFINED**.

### Attributes

ICC_HPPIR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | HPPIV |
| `[31:29]` | TYPE |
| `[28:24]` | RES0 |
| `[23:0]` | ID |

#### Bits [63:33]

Reserved, **RES0**.

#### HPPIV, bit [32]

HPPI valid.

There is an HPPI with Sufficient priority for the Interrupt Domain.

| HPPIV | Meaning |
| --- | --- |
| 0b0 | Invalid: There is no HPPI with Sufficient priority for the Interrupt Domain. |
| 0b1 | VALID: There is an HPPI with Sufficient priority for the Interrupt Domain. |

If ICC_HPPIR_EL3.HPPIV is 1, ID and TYPE together form the INTID of the HPPI for the Interrupt Domain.

#### TYPE, bits [31:29]

The encoding of this field depends on the value of HPPIV as described below:

- If ICC_HPPIR_EL3.HPPIV is 0, TYPE is **RES0**.
- If ICC_HPPIR_EL3.HPPIV is 1, TYPE specifies the Type of the interrupt.

| TYPE | Meaning |
| --- | --- |
| 0b001 | PPI |
| 0b010 | LPI |
| 0b011 | SPI |

All other values are reserved.

#### Bits [28:24]

Reserved, **RES0**.

#### ID, bits [23:0]

The encoding of this field depends on the value of HPPIV as described below:

- If ICC_HPPIR_EL3.HPPIV is 0, ID is **RES0**.
- If ICC_HPPIR_EL3.HPPIV is 1, ID specifies the interrupt ID.

## Access Instructions

This register is Read-only.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_HPPIR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1001, op2 = 0b001)`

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
    X{64}(t) = Read_ICC_HPPIR_EL3();
end;
```
