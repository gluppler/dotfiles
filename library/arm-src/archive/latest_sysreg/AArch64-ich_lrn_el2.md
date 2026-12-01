# ICH_LR<n>_EL2, n = 0 - 15 — Interrupt Controller List Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_lrn_el2.html)

Provides interrupt context information for the virtual CPU interface.

### Configuration

AArch64 System register ICH_LR\<n\>_EL2 bits [31:0] are architecturally mapped to AArch32 System register [ICH_LR\<n\>[31:0]](AArch32-ich_lrn.md).

AArch64 System register ICH_LR\<n\>_EL2 bits [63:32] are architecturally mapped to AArch32 System register [ICH_LRC\<n\>[31:0]](AArch32-ich_lrcn.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented), (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_LR\<n\>_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

If list register n is not implemented, then accesses to this register are **UNDEFINED**.

### Attributes

ICH_LR\<n\>_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:62]` | State |
| `[61]` | HW |
| `[60]` | Group |
| `[59]` | NMI |
| `[58:56]` | RES0 |
| `[55:48]` | Priority |
| `[47:45]` | RES0 |
| `[44:32]` | pINTID |
| `[31:0]` | vINTID |

#### State, bits [63:62]

The state of the interrupt:

| State | Meaning |
| --- | --- |
| 0b00 | Invalid (Inactive). |
| 0b01 | Pending. |
| 0b10 | Active. |
| 0b11 | Pending and active. |

The GIC updates these state bits as virtual interrupts proceed through the interrupt life cycle. When a virtual interrupt from a List register is acknowledged, the state is updated to the active state regardless of the interrupt type.

Entries in the invalid state are ignored, except for the purpose of generating virtual maintenance interrupts.

For hardware interrupts, the pending and active state is held in the physical Distributor rather than the virtual CPU interface. A hypervisor must only use the pending and active state for software originated interrupts, which are typically associated with virtual devices, or SGIs.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### HW, bit [61]

Indicates whether this virtual interrupt maps directly to a hardware interrupt, meaning that it corresponds to a physical interrupt. Deactivation of the virtual interrupt also causes the deactivation of the physical interrupt, if the physical interrupt is visible to EL2.

| HW | Meaning |
| --- | --- |
| 0b0 | The interrupt is triggered entirely by software. No notification is sent to the Distributor when the virtual interrupt is deactivated. |
| 0b1 | If FEAT_GICv3 is implemented, all of the following are true:<br>• The interrupt maps directly to a hardware interrupt. A deactivate interrupt request is sent to the Distributor when the virtual interrupt is deactivated, using the pINTID field from this register to indicate the physical interrupt ID.<br>• If [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VEOIM is 0, this request corresponds to a write to [ICC_EOIR0_EL1](AArch64-icc_eoir0_el1.md) or [ICC_EOIR1_EL1](AArch64-icc_eoir1_el1.md). Otherwise, it corresponds to a write to [ICC_DIR_EL1](AArch64-icc_dir_el1.md).<br>If FEAT_GCIE_LEGACY is implemented, the virtual interrupt also deactivates the physical interrupt specified in pINTID. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Group, bit [60]

Indicates the group for this virtual interrupt.

| Group | Meaning |
| --- | --- |
| 0b0 | This is a Group 0 virtual interrupt. [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VFIQEn determines whether it is signaled as a virtual IRQ or as a virtual FIQ, and [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VENG0 enables signaling of this interrupt to the virtual machine. |
| 0b1 | This is a Group 1 virtual interrupt, signaled as a virtual IRQ. [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VENG1 enables the signaling of this interrupt to the virtual machine.<br>If [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VCBPR is 0, then [ICC_BPR1_EL1](AArch64-icc_bpr1_el1.md) determines if a pending Group 1 interrupt has sufficient priority to preempt current execution. Otherwise, [ICH_LR\<n\>_EL2](AArch64-ich_lrn_el2.md) determines preemption. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### NMI, bit [59] when FEAT_GICv3_NMI is implemented or FEAT_GCIE_LEGACY is implemented

Indicates whether the virtual priority has the non-maskable property.

| NMI | Meaning |
| --- | --- |
| 0b0 | vINTID does not have the non-maskable interrupt property. |
| 0b1 | vINTID has the non-maskable interrupt property. |

Setting ICH_LR\<n\>_EL2.NMI to 1 when ICH_LR\<n\>_EL2.State is not Invalid is CONSTRAINTED **UNPREDICTABLE** if either ICH_LR\<n\>_EL2.vINTID indicates an LPI or ICH_LR\<n\>_EL2.Group is 0.

The permitted behaviors are:

- ICH_LR\<n\>_EL2.NMI is treated as 0 for all purposes other than a direct read of the register.
- The virtual interrupt is presented with superpriority.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [58:56]

Reserved, **RES0**.

#### Priority, bits [55:48]

The priority of this interrupt.

It is **IMPLEMENTATION DEFINED** how many bits of priority are implemented, though at least five bits must be implemented. Unimplemented bits are **RES0** and start from bit[48] up to bit[50]. The number of implemented bits can be discovered from [ICH_VTR_EL2](AArch64-ich_vtr_el2.md).PRIbits.

When ICH_LR\<n\>_EL2.NMI is set to 1, this field is **RES0** and the virtual interrupt's priority is treated as `0x00`.

If FEAT_GCIE_LEGACY is implemented, 5 bits of priority are implemented meaning that bits[50:48] are **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [47:45]

Reserved, **RES0**.

#### pINTID, bits [44:32] when FEAT_GCIE_LEGACY is implemented

Physical PPI INTID, for hardware interrupts.

When ICH_LR\<n\>_EL2.HW is 0 (there is no corresponding physical interrupt), this field has the following meaning:

- Bits[44:42]: **RES0**.
- Bit[41]: EOI. If this bit is 1, then when the interrupt identified by vINTID is deactivated, a maintenance interrupt is asserted.
- Bits[40:32]: **RES0**.

When ICH_LR\<n\>_EL2.HW is 1 (there is a corresponding physical interrupt):

- This field specifies the ID of a physical PPI in the Current Physical Interrupt Domain.
- This field is only required to implement enough bits to hold a valid value for the implemented physical PPIs. Any unused higher order bits are **RES0**.
- If pINTID specifies an unreachable PPI, no physical interrupt is deactivated.

#### Otherwise

Physical INTID, for hardware interrupts.

When ICH_LR\<n\>_EL2.HW is 0 (there is no corresponding physical interrupt), this field has the following meaning:

- Bits[44:42]: **RES0**.
- Bit[41]: EOI. If this bit is 1, then when the interrupt identified by vINTID is deactivated, a maintenance interrupt is asserted.
- Bits[40:32]: **RES0**.

When ICH_LR\<n\>_EL2.HW is 1 (there is a corresponding physical interrupt):

- This field indicates the physical INTID. This field is only required to implement enough bits to hold a valid value for the implemented INTID size. Any unused higher order bits are **RES0**.
- When [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).ExtRange is 0, then bits[44:42] of this field are **RES0**.
- If the value of pINTID is not a valid INTID, behavior is **UNPREDICTABLE**. If the value of pINTID indicates a PPI, this field applies to the PPI associated with this same physical PE ID as the virtual CPU interface requesting the deactivation.

A hardware physical identifier is only required in List Registers for interrupts that require deactivation. This means only 13 bits of Physical INTID are required, regardless of the number specified by [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).IDbits.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### vINTID, bits [31:0]

Virtual INTID of the interrupt.

If the value of vINTID is 1020-1023 and ICH_LR\<n\>_EL2.State!=`0b00` (Inactive), behavior is **UNPREDICTABLE**.

Behavior is **UNPREDICTABLE** if two or more List Registers specify the same vINTID when:

- ICH_LR\<n\>_EL2.State == `0b01`.
- ICH_LR\<n\>_EL2.State == `0b10`.
- ICH_LR\<n\>_EL2.State == `0b11`.

It is **IMPLEMENTATION DEFINED** how many bits are implemented, though at least 16 bits must be implemented. Unimplemented bits are **RES0**. The number of implemented bits can be discovered from [ICH_VTR_EL2](AArch64-ich_vtr_el2.md).IDbits.

When [ICC_SRE_EL1](AArch64-icc_sre_el1.md).SRE == 0, specifying a vINTID in the LPI range is **UNPREDICTABLE**

> When a VM is using memory-mapped access to the GIC, software must ensure that the correct source PE ID is provided in bits[12:10].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_LR<m>_EL2 ; Where m = 0-15
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b110:m[3], op2 = m[2:0])`

```asl
let m:integer = UInt(CRm[0] :: op2[2:0]);

if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif m >= NUM_GIC_LIST_REGS then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        X{64}(t) = NVMem(0x400 + (8 * m));
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = ICH_LR_EL2(m);
    end;
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = ICH_LR_EL2(m);
    end;
end;
```

```asm
MSR ICH_LR<m>_EL2, <Xt> ; Where m = 0-15
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b110:m[3], op2 = m[2:0])`

```asl
let m:integer = UInt(CRm[0] :: op2[2:0]);

if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif m >= NUM_GIC_LIST_REGS then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        NVMem(0x400 + (8 * m)) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        ICH_LR_EL2(m) = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        ICH_LR_EL2(m) = X{64}(t);
    end;
end;
```
