# ICH_LRC<n>, n = 0 - 15 — Interrupt Controller List Registers

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ich_lrcn.html)

Provides interrupt context information for the virtual CPU interface.

### Configuration

AArch32 System register ICH_LRC\<n\> bits [31:0] are architecturally mapped to AArch64 System register [ICH_LR\<n\>_EL2[63:32]](AArch64-ich_lrn_el2.md).

This register is present only when FEAT_AA32EL2 is implemented, GICv3 is implemented, and (EL2 is implemented or EL3 is implemented). Otherwise, direct accesses to ICH_LRC\<n\> are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

If list register n is not implemented, then accesses to this register are **UNDEFINED**.

### Attributes

ICH_LRC\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:30]` | State |
| `[29]` | HW |
| `[28]` | Group |
| `[27:24]` | RES0 |
| `[23:16]` | Priority |
| `[15:13]` | RES0 |
| `[12:0]` | pINTID |

#### State, bits [31:30]

The state of the interrupt:

| State | Meaning |
| --- | --- |
| 0b00 | Invalid (Inactive). |
| 0b01 | Pending. |
| 0b10 | Active. |
| 0b11 | Pending and active. |

The GIC updates these state bits as virtual interrupts proceed through the interrupt life cycle. Entries in the invalid state are ignored, except for the purpose of generating virtual maintenance interrupts.

For hardware interrupts, the pending and active state is held in the physical Distributor rather than the virtual CPU interface. A hypervisor must only use the pending and active state for software originated interrupts, which are typically associated with virtual devices, or SGIs.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'00'`.

#### HW, bit [29]

Indicates whether this virtual interrupt maps directly to a hardware interrupt, meaning that it corresponds to a physical interrupt. Deactivation of the virtual interrupt also causes the deactivation of the physical interrupt, if the physical interrupt is visible to EL2.

| HW | Meaning |
| --- | --- |
| 0b0 | The interrupt is triggered entirely by software. No notification is sent to the Distributor when the virtual interrupt is deactivated. |
| 0b1 | The interrupt maps directly to a hardware interrupt. A deactivate interrupt request is sent to the Distributor when the virtual interrupt is deactivated, using the pINTID field from this register to indicate the physical INTID.<br>If [ICH_VMCR](AArch32-ich_vmcr.md).VEOIM is 0, this request corresponds to a write to [ICC_EOIR0](AArch32-icc_eoir0.md) or [ICC_EOIR1](AArch32-icc_eoir1.md). Otherwise, it corresponds to a write to [ICC_DIR](AArch32-icc_dir.md). |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Group, bit [28]

Indicates the group for this virtual interrupt.

| Group | Meaning |
| --- | --- |
| 0b0 | This is a Group 0 virtual interrupt. [ICH_VMCR](AArch32-ich_vmcr.md).VFIQEn determines whether it is signaled as a virtual IRQ or as a virtual FIQ, and [ICH_VMCR](AArch32-ich_vmcr.md).VENG0 enables signaling of this interrupt to the virtual machine. |
| 0b1 | This is a Group 1 virtual interrupt, signaled as a virtual IRQ. [ICH_VMCR](AArch32-ich_vmcr.md).VENG1 enables the signaling of this interrupt to the virtual machine.<br>If [ICH_VMCR](AArch32-ich_vmcr.md).VCBPR is 0, then [ICC_BPR1](AArch32-icc_bpr1.md) determines if a pending Group 1 interrupt has sufficient priority to preempt current execution. Otherwise, [ICH_LR\<n\>](AArch32-ich_lrn.md) determines preemption. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bits [27:24]

Reserved, **RES0**.

#### Priority, bits [23:16]

The priority of this interrupt.

It is **IMPLEMENTATION DEFINED** how many bits of priority are implemented, though at least five bits must be implemented. Unimplemented bits are **RES0** and start from bit[16] up to bit[18]. The number of implemented bits can be discovered from [ICH_VTR](AArch32-ich_vtr.md).PRIbits.

The reset behavior of this field is:

- On a Warm reset, this field resets to the expression `0x00`.

#### Bits [15:13]

Reserved, **RES0**.

#### pINTID, bits [12:0]

Physical INTID, for hardware interrupts.

When ICH_LRC\<n\>.HW is 0 (there is no corresponding physical interrupt), this field has the following meaning:

- Bits[12:10]: **RES0**.
- Bit[9]: EOI. If this bit is 1, then when the interrupt identified by vINTID is deactivated, an EOI maintenance interrupt is asserted.
- Bits[8:0]: Reserved, **RES0**.

When ICH_LRC\<n\>.HW is 1 (there is a corresponding physical interrupt):

- This field indicates the physical INTID. This field is only required to implement enough bits to hold a valid value for the implemented INTID size. Any unused higher order bits are **RES0**.
- When [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).ExtRange is 0, then bits[44:42] of this field are **RES0**.
- If the value of pINTID is not a valid INTID, behavior is **UNPREDICTABLE**. If the value of pINTID indicates a PPI, this field applies to the PPI associated with this same physical PE ID as the virtual CPU interface requesting the deactivation.

A hardware physical identifier is only required in List Registers for interrupts that require deactivation. This means only 13 bits of Physical INTID are required, regardless of the number specified by [ICC_CTLR](AArch32-icc_ctlr.md).IDbits.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0000000000000'`.

## Access Instructions

[ICH_LR\<n\>](AArch32-ich_lrn.md) and ICH_LRC\<n\> can be updated independently.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-15
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b111:m[3], opc2 = m[2:0])`

```asl
let m:integer = UInt(CRm[0] :: opc2[2:0]);

if !(IsFeatureImplemented(FEAT_AA32EL2) && IsFeatureImplemented(FEAT_GICv3) && (HaveEL(EL2) || HaveEL(EL3))) then
    Undefined();
elsif m >= NUM_GIC_LIST_REGS then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_HSRE().SRE == '0' then
        Undefined();
    else
        R(t) = ICH_LRC(m);
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif ICC_MSRE().SRE == '0' then
        Undefined();
    else
        R(t) = ICH_LRC(m);
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-15
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b111:m[3], opc2 = m[2:0])`

```asl
let m:integer = UInt(CRm[0] :: opc2[2:0]);

if !(IsFeatureImplemented(FEAT_AA32EL2) && IsFeatureImplemented(FEAT_GICv3) && (HaveEL(EL2) || HaveEL(EL3))) then
    Undefined();
elsif m >= NUM_GIC_LIST_REGS then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_HSRE().SRE == '0' then
        Undefined();
    else
        ICH_LRC(m) = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif ICC_MSRE().SRE == '0' then
        Undefined();
    else
        ICH_LRC(m) = R(t);
    end;
end;
```
