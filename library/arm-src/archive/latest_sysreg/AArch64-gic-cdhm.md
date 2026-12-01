# GIC CDHM — Interrupt Handling mode state in the Current Interrupt Domain

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gic-cdhm.html)

Sets the Handling mode of the specified INTID in the Current Interrupt Domain.

If the Current Interrupt Domain is the Virtual Interrupt Domain this operation applies to the virtual INTID in the VM identified by the resident VPE.

### Configuration

This instruction is present only when FEAT_GCIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GIC CDHM are **UNDEFINED**.

### Attributes

GIC CDHM is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | HM |
| `[31:29]` | TYPE |
| `[28:24]` | RES0 |
| `[23:0]` | ID |

#### Bits [63:33]

Reserved, **RES0**.

#### HM, bit [32]

Handling mode

| HM | Meaning |
| --- | --- |
| 0b0 | Edge |
| 0b1 | Level |

#### TYPE, bits [31:29]

Type of the interrupt.

| TYPE | Meaning |
| --- | --- |
| 0b010 | LPI |
| 0b011 | SPI |

All other values are reserved.

#### Bits [28:24]

Reserved, **RES0**.

#### ID, bits [23:0]

The ID of the interrupt.

ID and TYPE together form an INTID.

The number of ID bits implemented is reported in ICC_IDR0_EL1.ID_BITS. Unimplemented upper bits are **RES0**.

## Executing GIC CDHM

This instruction has no effect if the INTID is unreachable

This instruction is treated as a NOP if the operation applies to the Virtual Interrupt Domain and there is no resident VPE.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
GIC CDHM{, <Xt>}
```

Encoding: `(op0 = 0b01, op1 = 0b000, CRn = 0b1100, CRm = 0b0010, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().IMO == '1' && IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1' then
        Undefined();
    elsif EL2Enabled() && ICH_HFGITR_EL2().GICCDHM == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        AArch64_GIC(X{64}(t), GICInstrDomain_CD, GICInstr_HM);
    end;
elsif PSTATE.EL == EL2 then
    AArch64_GIC(X{64}(t), GICInstrDomain_CD, GICInstr_HM);
elsif PSTATE.EL == EL3 then
    AArch64_GIC(X{64}(t), GICInstrDomain_CD, GICInstr_HM);
end;
```
