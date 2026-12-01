# ICH_HFGRTR_EL2 — Hypervisor GIC Fine-Grained Read Trap Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_hfgrtr_el2.html)

Provides controls for traps of MRS reads of GIC System registers.

### Configuration

This register is present only when FEAT_GCIE is implemented, (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_HFGRTR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_HFGRTR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:21]` | RES0 |
| `[20]` | ICC_PPI_ACTIVERn_EL1 |
| `[19]` | ICC_PPI_PRIORITYRn_EL1 |
| `[18]` | ICC_PPI_PENDRn_EL1 |
| `[17]` | ICC_PPI_ENABLERn_EL1 |
| `[16]` | ICC_PPI_HMRn_EL1 |
| `[15:8]` | RES0 |
| `[7]` | ICC_IAFFIDR_EL1 |
| `[6]` | ICC_ICSR_EL1 |
| `[5]` | ICC_PCR_EL1 |
| `[4]` | ICC_HPPIR_EL1 |
| `[3]` | RES1 |
| `[2]` | ICC_CR0_EL1 |
| `[1]` | ICC_IDRn_EL1 |
| `[0]` | ICC_APR_EL1 |

#### Bits [63:21]

Reserved, **RES0**.

#### ICC_PPI_ACTIVERn_EL1, bit [20]

Trap MRS reads of ICC_PPI_CACTIVER\<n\>_EL1, ICC_PPI_SACTIVER\<n\>_EL1, ICV_PPI_CACTIVER\<n\>_EL1 and ICV_PPI_SACTIVER\<n\>_EL1 at EL1 using AArch64 to EL2.

| ICC_PPI_ACTIVERn_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### ICC_PPI_PRIORITYRn_EL1, bit [19]

Trap MRS reads of ICC_PPI_PRIORITYR\<n\>_EL1 and ICV_PPI_PRIORITYR\<n\>_EL1 at EL1 using AArch64 to EL2.

| ICC_PPI_PRIORITYRn_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### ICC_PPI_PENDRn_EL1, bit [18]

Trap MRS reads of ICC_PPI_CPENDR\<n\>_EL1, ICC_PPI_SPENDR\<n\>_EL1 ICV_PPI_CPENDR\<n\>_EL1 and ICV_PPI_SPENDR\<n\>_EL1 at EL1 using AArch64 to EL2.

| ICC_PPI_PENDRn_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### ICC_PPI_ENABLERn_EL1, bit [17]

Trap MRS reads of ICC_PPI_ENABLER\<n\>_EL1 and ICV_PPI_ENABLER\<n\>_EL1 at EL1 using AArch64 to EL2.

| ICC_PPI_ENABLERn_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### ICC_PPI_HMRn_EL1, bit [16]

Trap MRS reads of ICC_PPI_HMR\<n\>_EL1 and ICV_PPI_HMR\<n\>_EL1 at EL1 using AArch64 to EL2.

| ICC_PPI_HMRn_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### Bits [15:8]

Reserved, **RES0**.

#### ICC_IAFFIDR_EL1, bit [7]

Trap MRS reads of ICC_IAFFIDR_EL1 at EL1 using AArch64 to EL2.

| ICC_IAFFIDR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### ICC_ICSR_EL1, bit [6]

Trap MRS reads of ICC_ICSR_EL1 at EL1 using AArch64 to EL2.

| ICC_ICSR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### ICC_PCR_EL1, bit [5]

Trap MRS reads of ICC_PCR_EL1 and ICV_PCR_EL1 at EL1 using AArch64 to EL2.

| ICC_PCR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### ICC_HPPIR_EL1, bit [4]

Trap MRS reads of ICC_HPPIR_EL1 and ICV_HPPIR_EL1 at EL1 using AArch64 to EL2.

| ICC_HPPIR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### Bit [3]

Reserved, **RES1**.

#### ICC_CR0_EL1, bit [2]

Trap MRS reads of ICC_CR0_EL1 and ICV_CR0_EL1 at EL1 using AArch64 to EL2.

| ICC_CR0_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### ICC_IDRn_EL1, bit [1]

Trap MRS reads of ICC_IDR0_EL1 at EL1 using AArch64 to EL2.

| ICC_IDRn_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

#### ICC_APR_EL1, bit [0]

Trap MRS reads of ICC_APR_EL1 and ICV_APR_EL1 at EL1 using AArch64 to EL2.

| ICC_APR_EL1 | Meaning |
| --- | --- |
| 0b0 | If EL2 is implemented and enabled in the current Security state, then MRS reads of the specified registers at EL1 using AArch64 are trapped to EL2 and reported with EC syndrome value `0x18`, unless the read generates a higher priority exception. |
| 0b1 | MRS reads of the specified registers are not trapped by this mechanism. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_HFGRTR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1001, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        X{64}(t) = NVMem(0xB18);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICH_HFGRTR_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICH_HFGRTR_EL2();
end;
```

```asm
MSR ICH_HFGRTR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1001, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        NVMem(0xB18) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    ICH_HFGRTR_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    ICH_HFGRTR_EL2() = X{64}(t);
end;
```
