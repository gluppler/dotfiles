# GICR CDNMIA — Non-maskable Interrupt Acknowledge in the Current Interrupt Domain

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gicr-cdnmia.html)

Acknowledges the HPPI, if it is signaled with Superpriority and SCTLR_ELx.NMI is 1, in the Current Interrupt Domain.

### Configuration

This instruction is present only when FEAT_GCIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GICR CDNMIA are **UNDEFINED**.

### Attributes

GICR CDNMIA is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | VALID |
| `[31:29]` | TYPE |
| `[28:24]` | RES0 |
| `[23:0]` | ID |

#### Bits [63:33]

Reserved, **RES0**.

#### VALID, bit [32]

Indicates whether the instruction successfully acknowledged an NMI.

| VALID | Meaning |
| --- | --- |
| 0b0 | No interrupt was acknowledged. |
| 0b1 | The HPPI was acknowledged. |

When this field is 1, the instruction acknowledges an HPPI of Sufficient priority and all of the following are true:

- SCTLR_ELx.NMI is 1 for the current Exception level ELx.
- The HPPI is signaled with Superpriority.

#### TYPE, bits [31:29]

The type of the acknowledged interrupt.

| TYPE | Meaning |
| --- | --- |
| 0b001 | PPI |
| 0b010 | LPI |
| 0b011 | SPI |

If VALID is 0, this field is **RES0**.

All other values are reserved.

#### Bits [28:24]

Reserved, **RES0**.

#### ID, bits [23:0]

The ID of the acknowledged interrupt.

If VALID is 0, this field is **RES0**.

## Executing GICR CDNMIA

This system instruction is an alias of the SYSL instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
GICR <Xt>, CDNMIA
```

Encoding: `(op0 = 0b01, op1 = 0b000, CRn = 0b1100, CRm = 0b0011, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().IMO == '1' && IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1' then
        Undefined();
    elsif EL2Enabled() && ICH_HFGITR_EL2().GICRCDNMIA == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = AArch64_GICR(GICInstrDomain_CD, GICInstr_NMIA);
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = AArch64_GICR(GICInstrDomain_CD, GICInstr_NMIA);
elsif PSTATE.EL == EL3 then
    X{64}(t) = AArch64_GICR(GICInstrDomain_CD, GICInstr_NMIA);
end;
```
