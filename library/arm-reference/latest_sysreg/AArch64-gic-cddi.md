# GIC CDDI — Interrupt Deactivate in the Current Interrupt Domain

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gic-cddi.html)

Clears the Active state of the specified INTID at the CPU interface in the Current Interrupt Domain.

This instruction applies to all interrupt types, including PPIs.

If the Current Interrupt Domain is the Virtual Interrupt Domain and the interrupt type is a PPI, this operation applies to the virtual PPI identified by the specified INTID.

If the Current Interrupt Domain is the Virtual Interrupt Domain and the interrupt type is not a PPI, this operation applies to the virtual INTID in the VM identified by the resident VPE.

### Configuration

This instruction is present only when FEAT_GCIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GIC CDDI are **UNDEFINED**.

### Attributes

GIC CDDI is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | Ignored |
| `[31:29]` | TYPE |
| `[28:24]` | RES0 |
| `[23:0]` | ID |

#### Bits [63:33]

Reserved, **RES0**.

#### Ignored, bit [32]

This field is ignored.

This field is WI to allow using the value returned from a GICR CDIA or GICR CDNMIA instruction unmodified when deactivating the corresponding interrupt.

Access to this field is **UNKNOWN/WI**.

#### TYPE, bits [31:29]

Type of the interrupt

| TYPE | Meaning |
| --- | --- |
| 0b001 | PPI |
| 0b010 | LPI |
| 0b011 | SPI |

All other values are reserved.

#### Bits [28:24]

Reserved, **RES0**.

#### ID, bits [23:0]

The ID of the interrupt.

ID and TYPE together form an INTID.

The number of ID bits implemented is reported in ICC_IDR0_EL1.ID_BITS. Unimplemented upper bits are **RES0**.

## Executing GIC CDDI

This instruction is treated as a NOP when any of the following are true:

- The INTID is unreachable.
- All of the following are true:
- The interrupt type is not a PPI.
- The operation applies to the Virtual Interrupt Domain.
- There is no resident VPE.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
GIC CDDI{, <Xt>}
```

Encoding: `(op0 = 0b01, op1 = 0b000, CRn = 0b1100, CRm = 0b0010, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().IMO == '1' && IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1' then
        Undefined();
    elsif EL2Enabled() && ICH_HFGITR_EL2().GICCDDI == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_GIC(X{64}(t), GICInstrDomain_CD, GICInstr_DI);
    end;
elsif PSTATE.EL == EL2 then
    AArch64_GIC(X{64}(t), GICInstrDomain_CD, GICInstr_DI);
elsif PSTATE.EL == EL3 then
    AArch64_GIC(X{64}(t), GICInstrDomain_CD, GICInstr_DI);
end;
```
