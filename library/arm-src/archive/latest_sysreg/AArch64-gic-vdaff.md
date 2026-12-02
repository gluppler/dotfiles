# GIC VDAFF — Interrupt Set Target in the Virtual Interrupt Domain

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-gic-vdaff.html)

Sets the routing mode and target VPE for the specified INTID in the Virtual Interrupt Domain.

This operation applies to the virtual INTID in the VM identified by the resident VPE.

### Configuration

This instruction is present only when FEAT_GCIE is implemented, FEAT_AA64 is implemented, and EL2 is implemented. Otherwise, direct accesses to GIC VDAFF are **UNDEFINED**.

### Attributes

GIC VDAFF is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:32]` | IAFFID |
| `[31:29]` | TYPE |
| `[28]` | IRM |
| `[27:24]` | RES0 |
| `[23:0]` | ID |

#### Bits [63:48]

Reserved, **RES0**.

#### IAFFID, bits [47:32]

The interrupt Affinity value.

The IRS may support fewer than 16 bits of IAFFID. Unimplemented upper bits are treated as **RES0** by the IRS.

When IRM is 1, this field provides an IMPDEF hint to 1ofN selection algorithm. A value of 0 means that no hint is provided.

#### TYPE, bits [31:29]

Type of the interrupt

| TYPE | Meaning |
| --- | --- |
| 0b010 | LPI |
| 0b011 | SPI |

All other values are reserved.

#### IRM, bit [28]

Controls how the interrupt is routed.

If the GIC IRS does not support 1ofN distribution of the specified interrupt Type, this configuration is treated as **RES0**.

| IRM | Meaning |
| --- | --- |
| 0b0 | Targeted |
| 0b1 | 1ofN |

#### Bits [27:24]

Reserved, **RES0**.

#### ID, bits [23:0]

The ID of the interrupt.

ID and TYPE together form an INTID.

The number of ID bits implemented is reported in [ICC_IDR0_EL1](AArch64-icc_idr0_el1.md).ID_BITS. Unimplemented upper bits are **RES0**.

## Executing GIC VDAFF

This instruction has no effect if the INTID is unreachable.

This instruction is treated as a NOP if there is no resident VPE.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
GIC VDAFF{, <Xt>}
```

Encoding: `(op0 = 0b01, op1 = 0b100, CRn = 0b1100, CRm = 0b0001, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64) && HaveEL(EL2)) then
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
    AArch64_GIC(X{64}(t), GICInstrDomain_VD, GICInstr_AFF);
elsif PSTATE.EL == EL3 then
    if !EL2Enabled() then
        Undefined();
    else
        AArch64_GIC(X{64}(t), GICInstrDomain_VD, GICInstr_AFF);
    end;
end;
```
