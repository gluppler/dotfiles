# ICH_HPPIR_EL2 — Interrupt Controller Hypervisor Highest Priority Pending Interrupt Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_hppir_el2.html)

Reports the HPPI for the Virtual Interrupt Domain.

### Configuration

AArch64 System register ICH_HPPIR_EL2 bits [63:0] are architecturally mapped to AArch64 System register [ICV_HPPIR_EL1[63:0]](AArch64-icv_hppir_el1.md).

This register is present only when FEAT_GCIE is implemented, (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_HPPIR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_HPPIR_EL2 is a 64-bit register.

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

If ICH_HPPIR_EL2.HPPIV is 1, ID and TYPE together form the INTID of the HPPI for the Interrupt Domain.

#### TYPE, bits [31:29]

The encoding of this field depends on the value of HPPIV as described below:

- If ICH_HPPIR_EL2.HPPIV is 0, TYPE is **RES0**.
- If ICH_HPPIR_EL2.HPPIV is 1, TYPE specifies the Type of the interrupt.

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

- If ICH_HPPIR_EL2.HPPIV is 0, ID is **RES0**.
- If ICH_HPPIR_EL2.HPPIV is 1, ID specifies the interrupt ID.

## Access Instructions

This register is Read-only.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_HPPIR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1000, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICH_HPPIR_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICH_HPPIR_EL2();
end;
```
