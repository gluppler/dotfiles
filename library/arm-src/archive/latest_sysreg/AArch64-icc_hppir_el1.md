# ICC_HPPIR_EL1 — Interrupt Controller Physical Highest Priority Pending Interrupt Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_hppir_el1.html)

Reports the HPPI for the Physical Interrupt Domain associated with the Security state selected by SCR_EL3.{NS, NSE}.

### Configuration

This register is present only when FEAT_GCIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_HPPIR_EL1 are **UNDEFINED**.

Direct accesses at EL3 report the HPPI for the Physical Interrupt Domain selected as follows:

- When the Effective value of [SCR_EL3](AArch64-scr_el3.md).NS is 0, direct accesses return the HPPI for the Secure Interrupt Domain.
- When the Effective value of [SCR_EL3](AArch64-scr_el3.md).{NS,NSE} is {1,1}, direct accesses return the HPPI for the Realm Interrupt Domain.
- Otherwise, direct accesses return the HPPI for the Non-secure Interrupt Domain.

### Attributes

ICC_HPPIR_EL1 is a 64-bit register.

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

If ICC_HPPIR_EL1.HPPIV is 1, ID and TYPE together form the INTID of the HPPI for the Interrupt Domain.

#### TYPE, bits [31:29]

The encoding of this field depends on the value of HPPIV as described below:

- If ICC_HPPIR_EL1.HPPIV is 0, TYPE is **RES0**.
- If ICC_HPPIR_EL1.HPPIV is 1, TYPE specifies the Type of the interrupt.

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

- If ICC_HPPIR_EL1.HPPIV is 0, ID is **RES0**.
- If ICC_HPPIR_EL1.HPPIV is 1, ID specifies the interrupt ID.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_HPPIR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1010, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().IMO == '1' && IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1' then
        Undefined();
    elsif EL2Enabled() && ICH_HFGRTR_EL2().ICC_HPPIR_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().IMO == '1' then
        X{64}(t) = Read_ICV_HPPIR_EL1();
    else
        X{64}(t) = Read_ICC_HPPIR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = Read_ICC_HPPIR_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = Read_ICC_HPPIR_EL1();
end;
```
