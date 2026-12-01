# ICH_VMCR_EL2 — Interrupt Controller Virtual Machine Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_vmcr_el2.html)

Enables the hypervisor to save and restore the virtual machine view of the GIC state.

### Configuration

AArch64 System register ICH_VMCR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [ICH_VMCR[31:0]](AArch32-ich_vmcr.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE is implemented), (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_VMCR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

ICH_VMCR_EL2 is a 64-bit register.

## Field descriptions

### GCIE variant when FEAT_GCIE is implemented and (FEAT_GCIE_LEGACY is not implemented or (FEAT_GCIE_LEGACY is implemented and ICH_VCTLR_EL2.V3 == '0')):

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:27]` | VPMR |
| `[26:1]` | RES0 |
| `[0]` | EN |

#### Bits [63:32]

Reserved, **RES0**.

#### VPMR, bits [31:27] (GCIE variant)

Virtual priority mask.

This field is an alias of ICV_PCR_EL1.Priority.

#### Bits [26:1]

Reserved, **RES0**.

#### EN, bit [0]

Enables interrupts for the Virtual Interrupt Domain. When this field is 0, there is no HPPI of Sufficient priority for the Virtual Interrupt Domain.

This field is an alias of ICV_CR0_EL1.EN.

### GICv3 variant otherwise:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:24]` | VPMR |
| `[23:21]` | VBPR0 |
| `[20:18]` | VBPR1 |
| `[17:10]` | RES0 |
| `[9]` | VEOIM |
| `[8:5]` | RES0 |
| `[4]` | VCBPR |
| `[3]` | VFIQEn |
| `[2]` | VAckCtl |
| `[1]` | VENG1 |
| `[0]` | VENG0 |

#### Bits [63:32]

Reserved, **RES0**.

#### VPMR, bits [31:24] (GICv3 variant)

Virtual Priority Mask. The priority mask level for the virtual CPU interface. If the priority of a pending virtual interrupt is higher than the value indicated by this field, the interface signals the virtual interrupt to the PE.

This field is an alias of [ICV_PMR_EL1](AArch64-icv_pmr_el1.md).Priority.

#### VBPR0, bits [23:21]

Virtual Binary Point Register, Group 0. Defines the point at which the priority value fields split into two parts, the group priority field and the subpriority field. The group priority field determines Group 0 interrupt preemption, and also determines Group 1 interrupt preemption if ICH_VMCR_EL2.VCBPR == 1.

This field is an alias of [ICV_BPR0_EL1](AArch64-icv_bpr0_el1.md).BinaryPoint.

The minimum value of this field is determined by [ICH_VTR_EL2](AArch64-ich_vtr_el2.md).PREbits. An attempt to program the binary point field to a value less than the minimum value sets the field to the minimum value.

#### VBPR1, bits [20:18]

Virtual Binary Point Register, Group 1. Defines the point at which the priority value fields split into two parts, the group priority field and the subpriority field. The group priority field determines Group 1 interrupt preemption if [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VCBPR == 0.

This field is an alias of [ICV_BPR1_EL1](AArch64-icv_bpr1_el1.md).BinaryPoint.

This field is always accessible to EL2 accesses, regardless of the setting of the ICH_VMCR_EL2.VCBPR field.

For Non-secure writes, the minimum value of this field is the minimum value of ICH_VMCR_EL2.VBPR0 plus one.

For Secure writes, the minimum value of this field is the minimum value of ICH_VMCR_EL2.VBPR0.

It is **IMPLEMENTATION DEFINED** whether writes at EL3 are treated as Secure, or are treated as belonging to the Security state selected by [SCR_EL3](AArch64-scr_el3.md).NS.

An attempt to program the binary point field to a value less than the minimum value sets the field to the minimum value.

#### Bits [17:10]

Reserved, **RES0**.

#### VEOIM, bit [9]

Virtual EOI mode. Controls whether a write to an End of Interrupt register also deactivates the virtual interrupt:

| VEOIM | Meaning |
| --- | --- |
| 0b0 | [ICV_EOIR0_EL1](AArch64-icv_eoir0_el1.md) and [ICV_EOIR1_EL1](AArch64-icv_eoir1_el1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICV_DIR_EL1](AArch64-icv_dir_el1.md) are **UNPREDICTABLE**. |
| 0b1 | [ICV_EOIR0_EL1](AArch64-icv_eoir0_el1.md) and [ICV_EOIR1_EL1](AArch64-icv_eoir1_el1.md) provide priority drop functionality only. [ICV_DIR_EL1](AArch64-icv_dir_el1.md) provides interrupt deactivation functionality. |

This bit is an alias of [ICV_CTLR_EL1](AArch64-icv_ctlr_el1.md).EOImode.

#### Bits [8:5]

Reserved, **RES0**.

#### VCBPR, bit [4]

Virtual Common Binary Point Register. Possible values of this bit are:

| VCBPR | Meaning |
| --- | --- |
| 0b0 | [ICV_BPR1_EL1](AArch64-icv_bpr1_el1.md) determines the preemption group for virtual Group 1 interrupts. |
| 0b1 | [ICV_BPR0_EL1](AArch64-icv_bpr0_el1.md) determines the preemption group for virtual Group 1 interrupts. |

This field is an alias of [ICV_CTLR_EL1](AArch64-icv_ctlr_el1.md).CBPR.

#### VFIQEn, bit [3]

Virtual FIQ enable. Possible values of this bit are:

| VFIQEn | Meaning |
| --- | --- |
| 0b0 | Group 0 virtual interrupts are presented as virtual IRQs. |
| 0b1 | Group 0 virtual interrupts are presented as virtual FIQs. |

This bit is an alias of [GICV_CTLR](ext-gicv_ctlr.md).FIQEn.

In implementations where the Non-secure copy of [ICC_SRE_EL1](AArch64-icc_sre_el1.md).SRE is always 1, this bit is **RES1**.

#### VAckCtl, bit [2]

Virtual AckCtl. Possible values of this bit are:

| VAckCtl | Meaning |
| --- | --- |
| 0b0 | If the highest priority pending interrupt is Group 1, a read of [GICV_IAR](ext-gicv_iar.md) or [GICV_HPPIR](ext-gicv_hppir.md) returns an INTID of 1022. |
| 0b1 | If the highest priority pending interrupt is Group 1, a read of [GICV_IAR](ext-gicv_iar.md) or [GICV_HPPIR](ext-gicv_hppir.md) returns the INTID of the corresponding interrupt. |

This bit is an alias of [GICV_CTLR](ext-gicv_ctlr.md).AckCtl.

This field is supported for backward compatibility with GICv2. Arm deprecates the use of this field.

In implementations where the Non-secure copy of [ICC_SRE_EL1](AArch64-icc_sre_el1.md).SRE is always 1, this bit is **RES0**.

#### VENG1, bit [1]

Virtual Group 1 interrupt enable. Possible values of this bit are:

| VENG1 | Meaning |
| --- | --- |
| 0b0 | Virtual Group 1 interrupts are disabled. |
| 0b1 | Virtual Group 1 interrupts are enabled. |

This bit is an alias of [ICV_IGRPEN1_EL1](AArch64-icv_igrpen1_el1.md).Enable.

#### VENG0, bit [0]

Virtual Group 0 interrupt enable. Possible values of this bit are:

| VENG0 | Meaning |
| --- | --- |
| 0b0 | Virtual Group 0 interrupts are disabled. |
| 0b1 | Virtual Group 0 interrupts are enabled. |

This bit is an alias of [ICV_IGRPEN0_EL1](AArch64-icv_igrpen0_el1.md).Enable.

## Access Instructions

When EL2 is using System register access, EL1 using either System register or memory-mapped access must be supported.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_VMCR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1011, op2 = 0b111)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE)) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x4C8);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = ICH_VMCR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = ICH_VMCR_EL2();
    end;
end;
```

```asm
MSR ICH_VMCR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1011, op2 = 0b111)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE)) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x4C8) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        ICH_VMCR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        ICH_VMCR_EL2() = X{64}(t);
    end;
end;
```
