# ICH_CONTEXTR_EL2 — Interrupt Controller Virtual Context Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_contextr_el2.html)

Selects the current resident VPE.

### Configuration

This register is present only when FEAT_GCIE is implemented, (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_CONTEXTR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_CONTEXTR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | V |
| `[62]` | F |
| `[61]` | IRICHPPIDIS |
| `[60]` | DB |
| `[59:55]` | DBPM |
| `[54:48]` | RES0 |
| `[47:32]` | VPE |
| `[31:16]` | RES0 |
| `[15:0]` | VM |

#### V, bit [63]

Indicates whether a VPE is currently resident.

If EL2 is not enabled in the Security state identified by SCR_EL3.{NSE,NS}, the Effective value of this field is 0.

| V | Meaning |
| --- | --- |
| 0b0 | No VPE is resident. |
| 0b1 | A VPE is resident. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### F, bit [62]

Indicates whether the last write that set V to 1 succeeded in making a VPE resident.

| F | Meaning |
| --- | --- |
| 0b0 | Success |
| 0b1 | Fault |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### IRICHPPIDIS, bit [61]

Specifies whether the candidate HPPI presented by the IRI for the resident VPE is considered when selecting the HPPI for the Virtual Interrupt Domain.

When V is 0, this field is IGNORED.

| IRICHPPIDIS | Meaning |
| --- | --- |
| 0b0 | The CPU interface considers both the virtual PPIs and the candidate HPPI presented by the IRI when determining the HPPI for the Virtual Interrupt Domain. |
| 0b1 | The CPU interface only considers the virtual PPIs when determining the HPPI for the Virtual Interrupt Domain. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### DB, bit [60]

Specifies whether a VPE doorbell request is made when making a VPE non-resident.

| DB | Meaning |
| --- | --- |
| 0b0 | No doorbell requested. |
| 0b1 | Doorbell requested. |

On a write that changes V from 1 to 0, this field specifies whether a VPE doorbell request is made for the previously resident VPE.

For all other writes, this field is IGNORED.

On reads, this field is RAZ.

If the current value of SCR_EL3.{NSE,NS} is different from the value at the time the VPE was made resident, this field behaves as if set to 0.

This field has no effect if EL2 is not enabled in the Security state identified by SCR_EL3.{NSE,NS}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### DBPM, bits [59:55]

Doorbell priority mask.

On a write that changes V from 1 to 0, when DB is written as 1, this field specifies the minimum priority for a virtual interrupt to trigger the VPE's doorbell.

For all other writes, this field is IGNORED.

On reads, this field is RAZ.

This field has no effect if EL2 is not enabled in the Security state identified by SCR_EL3.{NSE,NS}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### Bits [54:48]

Reserved, **RES0**.

#### VPE, bits [47:32]

When V is 1, identifies the resident VPE.

When V is 0, this field is IGNORED.

This field has no effect if EL2 is not enabled in the Security state identified by SCR_EL3.{NSE,NS}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### Bits [31:16]

Reserved, **RES0**.

#### VM, bits [15:0]

When V is 1, identifies the resident VM.

When V is 0, this field is IGNORED.

This field has no effect if EL2 is not enabled in the Security state identified by SCR_EL3.{NSE,NS}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_CONTEXTR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1011, op2 = 0b110)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        X{64}(t) = NVMem(0xB08);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICH_CONTEXTR_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICH_CONTEXTR_EL2();
end;
```

```asm
MSR ICH_CONTEXTR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1011, op2 = 0b110)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        NVMem(0xB08) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    ICH_CONTEXTR_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    ICH_CONTEXTR_EL2() = X{64}(t);
end;
```
