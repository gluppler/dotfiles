# ICH_HCR_EL2 — Interrupt Controller Hyp Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_hcr_el2.html)

Controls the environment for the virtual CPU interface.

### Configuration

AArch64 System register ICH_HCR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [ICH_HCR[31:0]](AArch32-ich_hcr.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented), (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_HCR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_HCR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:27]` | EOIcount |
| `[26:16]` | RES0 |
| `[15]` | DVIM |
| `[14]` | TDIR |
| `[13]` | TSEI |
| `[12]` | TALL1 |
| `[11]` | TALL0 |
| `[10]` | TC |
| `[9]` | RES0 |
| `[8]` | vSGIEOICount |
| `[7]` | VGrp1DIE |
| `[6]` | VGrp1EIE |
| `[5]` | VGrp0DIE |
| `[4]` | VGrp0EIE |
| `[3]` | NPIE |
| `[2]` | LRENPIE |
| `[1]` | UIE |
| `[0]` | En |

#### Bits [63:32]

Reserved, **RES0**.

#### EOIcount, bits [31:27]

This field is incremented whenever a successful write to a virtual EOIR or DIR register would have resulted in a virtual interrupt deactivation. That is either:

- A virtual write to EOIR with a valid interrupt identifier that is not in the LPI range (that is < 8192) when EOI mode is zero and no List Register was found.
- A virtual write to DIR with a valid interrupt identifier that is not in the LPI range (that is < 8192) when EOI mode is one and no List Register was found.

This allows software to manage more active interrupts than there are implemented List Registers.

It is **CONSTRAINED UNPREDICTABLE** whether a virtual write to EOIR that does not clear a bit in the Active Priorities registers ([ICH_AP0R\<n\>_EL2](AArch64-ich_ap0rn_el2.md)/[ICH_AP1R\<n\>_EL2](AArch64-ich_ap1rn_el2.md)) increments EOIcount. Permitted behaviors are:

- Increment EOIcount.
- Leave EOIcount unchanged.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'00000'`.

#### Bits [26:16]

Reserved, **RES0**.

#### DVIM, bit [15] when GICv3 is implemented and ICH_VTR_EL2.DVIM == '1'

Directly-injected Virtual Interrupt Mask.

| DVIM | Meaning |
| --- | --- |
| 0b0 | This control has no effect on the signaling of virtual interrupts. |
| 0b1 | Virtual interrupts received through direct-injection are not presented to the virtual CPU interface and not considered when determining the highest priority pending virtual interrupt. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### TDIR, bit [14] when ICH_VTR_EL2.TDS == '1'

Trap EL1 writes to [ICC_DIR_EL1](AArch64-icc_dir_el1.md) and [ICV_DIR_EL1](AArch64-icv_dir_el1.md).

| TDIR | Meaning |
| --- | --- |
| 0b0 | EL1 writes of [ICC_DIR_EL1](AArch64-icc_dir_el1.md) and [ICV_DIR_EL1](AArch64-icv_dir_el1.md) are not trapped to EL2, unless trapped by other mechanisms. |
| 0b1 | EL1 writes of [ICV_DIR_EL1](AArch64-icv_dir_el1.md) are trapped to EL2. It is **IMPLEMENTATION DEFINED** whether writes of [ICC_DIR_EL1](AArch64-icc_dir_el1.md) are trapped. Not trapping [ICC_DIR_EL1](AArch64-icc_dir_el1.md) writes is DEPRECATED. |

Arm deprecates not including this trap bit.

If EL2 is disabled in the current Security state, the Effective value of ICH_HCR_EL2.TDIR is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### TSEI, bit [13] when GICv3 is implemented

Trap all locally generated SEIs. This bit allows the hypervisor to intercept locally generated SEIs that would otherwise be taken at EL1.

| TSEI | Meaning |
| --- | --- |
| 0b0 | Locally generated SEIs do not cause a trap to EL2. |
| 0b1 | Locally generated SEIs trap to EL2. |

If [ICH_VTR_EL2](AArch64-ich_vtr_el2.md).SEIS is 0, this bit is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### TALL1, bit [12]

Trap all EL1 accesses to ICC_* and ICV_* System registers for Group 1 interrupts to EL2.

| TALL1 | Meaning |
| --- | --- |
| 0b0 | EL1 accesses to ICC_* and ICV_* registers for Group 1 interrupts proceed as normal. |
| 0b1 | EL1 accesses to ICC_* and ICV_* registers for Group 1 interrupts trap to EL2. |

If EL2 is disabled in the current Security state, the Effective value of ICH_HCR_EL2.TALL1 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### TALL0, bit [11]

Trap all EL1 accesses to ICC_* and ICV_* System registers for Group 0 interrupts to EL2.

| TALL0 | Meaning |
| --- | --- |
| 0b0 | EL1 accesses to ICC_* and ICV_* registers for Group 0 interrupts proceed as normal. |
| 0b1 | EL1 accesses to ICC_* and ICV_* registers for Group 0 interrupts trap to EL2. |

If EL2 is disabled in the current Security state, the Effective value of ICH_HCR_EL2.TALL0 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### TC, bit [10]

Trap all EL1 accesses to System registers that are common to Group 0 and Group 1 to EL2.

| TC | Meaning |
| --- | --- |
| 0b0 | EL1 accesses to common registers proceed as normal. |
| 0b1 | EL1 accesses to common registers trap to EL2. |

This affects accesses to [ICC_SGI0R_EL1](AArch64-icc_sgi0r_el1.md), [ICC_SGI1R_EL1](AArch64-icc_sgi1r_el1.md), [ICC_ASGI1R_EL1](AArch64-icc_asgi1r_el1.md), [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md), [ICC_DIR_EL1](AArch64-icc_dir_el1.md), [ICC_PMR_EL1](AArch64-icc_pmr_el1.md), [ICC_RPR_EL1](AArch64-icc_rpr_el1.md), [ICV_CTLR_EL1](AArch64-icv_ctlr_el1.md), [ICV_DIR_EL1](AArch64-icv_dir_el1.md), [ICV_PMR_EL1](AArch64-icv_pmr_el1.md), and [ICV_RPR_EL1](AArch64-icv_rpr_el1.md).

If EL2 is disabled in the current Security state, the Effective value of ICH_HCR_EL2.TALL0 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bit [9]

Reserved, **RES0**.

#### vSGIEOICount, bit [8] when GICv4.1 is implemented

Controls whether deactivation of virtual SGIs can increment ICH_HCR_EL2.EOIcount

| vSGIEOICount | Meaning |
| --- | --- |
| 0b0 | Deactivation of virtual SGIs can increment ICH_HCR_EL2.EOIcount. |
| 0b1 | Deactivation of virtual SGIs does not increment ICH_HCR_EL2.EOIcount. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### VGrp1DIE, bit [7]

VM Group 1 Disabled Interrupt Enable. Enables the signaling of a maintenance interrupt while signaling of Group 1 interrupts from the virtual CPU interface to the connected vPE is disabled:

| VGrp1DIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt signaled when [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VENG1 is 0. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp1EIE, bit [6]

VM Group 1 Enabled Interrupt Enable. Enables the signaling of a maintenance interrupt while signaling of Group 1 interrupts from the virtual CPU interface to the connected vPE is enabled:

| VGrp1EIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt signaled when [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VENG1 is 1. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp0DIE, bit [5]

VM Group 0 Disabled Interrupt Enable. Enables the signaling of a maintenance interrupt while signaling of Group 0 interrupts from the virtual CPU interface to the connected vPE is disabled:

| VGrp0DIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt signaled when [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VENG0 is 0. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp0EIE, bit [4]

VM Group 0 Enabled Interrupt Enable. Enables the signaling of a maintenance interrupt while signaling of Group 0 interrupts from the virtual CPU interface to the connected vPE is enabled:

| VGrp0EIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt signaled when [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VENG0 is 1. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### NPIE, bit [3]

No Pending Interrupt Enable. Enables the signaling of a maintenance interrupt when there are no List registers with the State field set to `0b01` (pending):

| NPIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt signaled while the List registers contain no interrupts in the pending state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### LRENPIE, bit [2]

List Register Entry Not Present Interrupt Enable. Enables the signaling of a maintenance interrupt while the virtual CPU interface does not have a corresponding valid List register entry for an EOI request:

| LRENPIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt is asserted while the EOIcount field is not 0. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### UIE, bit [1]

Underflow Interrupt Enable. Enables the signaling of a maintenance interrupt when the List registers are empty, or hold only one valid entry:

| UIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt is asserted if none, or only one, of the List register entries is marked as a valid interrupt. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### En, bit [0]

Enable. Global enable bit for the virtual CPU interface:

| En | Meaning |
| --- | --- |
| 0b0 | Virtual CPU interface operation disabled. |
| 0b1 | Virtual CPU interface operation enabled. |

If FEAT_GCIE_LEGACY is implemented and [ICH_VCTLR_EL2](AArch64-ich_vctlr_el2.md).V3 is 0, the Effective value of this field is 0.

When this field is set to 0:

- The virtual CPU interface does not signal any maintenance interrupts.
- The virtual CPU interface does not signal any virtual interrupts.
- A read of [ICV_IAR0_EL1](AArch64-icv_iar0_el1.md), [ICV_IAR1_EL1](AArch64-icv_iar1_el1.md), [ICV_NMIAR1_EL1](AArch64-icv_nmiar1_el1.md), [GICV_IAR](ext-gicv_iar.md) or [GICV_AIAR](ext-gicv_aiar.md) returns a spurious interrupt ID.

> This field is **RES0** when [SCR_EL3](AArch64-scr_el3.md).{NS,EEL2}=={0,0}

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_HCR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1011, op2 = 0b000)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        X{64}(t) = NVMem(0x4C0);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = ICH_HCR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = ICH_HCR_EL2();
    end;
end;
```

```asm
MSR ICH_HCR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1011, op2 = 0b000)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        NVMem(0x4C0) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        ICH_HCR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        ICH_HCR_EL2() = X{64}(t);
    end;
end;
```
