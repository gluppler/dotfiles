# ICC_IAFFIDR_EL1 — Interrupt Controller PE Interrupt Affinity ID Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_iaffidr_el1.html)

Reports the PE interrupt Affinity ID for the PE.

### Configuration

This register is present only when FEAT_GCIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_IAFFIDR_EL1 are **UNDEFINED**.

### Attributes

ICC_IAFFIDR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | IAFFID |

#### Bits [63:16]

Reserved, **RES0**.

#### IAFFID, bits [15:0]

PE interrupt Affinity ID.

## Access Instructions

This register is Read-only.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_IAFFIDR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1010, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().IMO == '1' && IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1' then
        Undefined();
    elsif EL2Enabled() && ICH_HFGRTR_EL2().ICC_IAFFIDR_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = ICC_IAFFIDR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICC_IAFFIDR_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICC_IAFFIDR_EL1();
end;
```
