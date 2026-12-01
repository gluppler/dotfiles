# ICH_VMCR — Interrupt Controller Virtual Machine Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ich_vmcr.html)

Enables the hypervisor to save and restore the virtual machine view of the GIC state.

### Configuration

AArch32 System register ICH_VMCR bits [31:0] are architecturally mapped to AArch64 System register [ICH_VMCR_EL2[31:0]](AArch64-ich_vmcr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented, GICv3 is implemented, and (EL2 is implemented or EL3 is implemented). Otherwise, direct accesses to ICH_VMCR are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_VMCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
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

#### VPMR, bits [31:24]

Virtual Priority Mask. The priority mask level for the virtual CPU interface. If the priority of a pending virtual interrupt is higher than the value indicated by this field, the interface signals the virtual interrupt to the PE.

This field is an alias of [ICV_PMR](AArch32-icv_pmr.md).Priority.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VBPR0, bits [23:21]

Virtual Binary Point Register, Group 0. Defines the point at which the priority value fields split into two parts, the group priority field and the subpriority field. The group priority field determines Group 0 interrupt preemption, and also determines Group 1 interrupt preemption if ICH_VMCR.VCBPR == 1.

This field is an alias of [ICV_BPR0](AArch32-icv_bpr0.md).BinaryPoint.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VBPR1, bits [20:18]

Virtual Binary Point Register, Group 1. Defines the point at which the priority value fields split into two parts, the group priority field and the subpriority field. The group priority field determines Group 1 interrupt preemption if [ICH_VMCR](AArch32-ich_vmcr.md).VCBPR == 0.

This field is an alias of [ICV_BPR1](AArch32-icv_bpr1.md).BinaryPoint.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [17:10]

Reserved, **RES0**.

#### VEOIM, bit [9]

Virtual EOI mode. Controls whether a write to an End of Interrupt register also deactivates the virtual interrupt:

| VEOIM | Meaning |
| --- | --- |
| 0b0 | [ICV_EOIR0](AArch32-icv_eoir0.md) and [ICV_EOIR1](AArch32-icv_eoir1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICV_DIR](AArch32-icv_dir.md) are **UNPREDICTABLE**. |
| 0b1 | [ICV_EOIR0](AArch32-icv_eoir0.md) and [ICV_EOIR1](AArch32-icv_eoir1.md) provide priority drop functionality only. [ICV_DIR](AArch32-icv_dir.md) provides interrupt deactivation functionality. |

This bit is an alias of [ICV_CTLR](AArch32-icv_ctlr.md).EOImode.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [8:5]

Reserved, **RES0**.

#### VCBPR, bit [4]

Virtual Common Binary Point Register. Possible values of this bit are:

| VCBPR | Meaning |
| --- | --- |
| 0b0 | [ICV_BPR0](AArch32-icv_bpr0.md) determines the preemption group for virtual Group 0 interrupts only.<br>[ICV_BPR1](AArch32-icv_bpr1.md) determines the preemption group for virtual Group 1 interrupts. |
| 0b1 | [ICV_BPR0](AArch32-icv_bpr0.md) determines the preemption group for both virtual Group 0 and virtual Group 1 interrupts.<br>Reads of [ICV_BPR1](AArch32-icv_bpr1.md) return [ICV_BPR0](AArch32-icv_bpr0.md) plus one, saturated to `0b111`. Writes to [ICV_BPR1](AArch32-icv_bpr1.md) are ignored. |

This field is an alias of [ICV_CTLR](AArch32-icv_ctlr.md).CBPR.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VFIQEn, bit [3]

Virtual FIQ enable. Possible values of this bit are:

| VFIQEn | Meaning |
| --- | --- |
| 0b0 | Group 0 virtual interrupts are presented as virtual IRQs. |
| 0b1 | Group 0 virtual interrupts are presented as virtual FIQs. |

This bit is an alias of [GICV_CTLR](ext-gicv_ctlr.md).FIQEn.

In implementations where the Non-secure copy of [ICC_SRE](AArch32-icc_sre.md).SRE is always 1, this bit is **RES1**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VAckCtl, bit [2]

Virtual AckCtl. Possible values of this bit are:

| VAckCtl | Meaning |
| --- | --- |
| 0b0 | If the highest priority pending interrupt is Group 1, a read of [GICV_IAR](ext-gicv_iar.md) or [GICV_HPPIR](ext-gicv_hppir.md) returns an INTID of 1022. |
| 0b1 | If the highest priority pending interrupt is Group 1, a read of [GICV_IAR](ext-gicv_iar.md) or [GICV_HPPIR](ext-gicv_hppir.md) returns the INTID of the corresponding interrupt. |

This bit is an alias of [GICV_CTLR](ext-gicv_ctlr.md).AckCtl.

This field is supported for backward compatibility with GICv2. Arm deprecates the use of this field.

In implementations where the Non-secure copy of [ICC_SRE](AArch32-icc_sre.md).SRE is always 1, this bit is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VENG1, bit [1]

Virtual Group 1 interrupt enable. Possible values of this bit are:

| VENG1 | Meaning |
| --- | --- |
| 0b0 | Virtual Group 1 interrupts are disabled. |
| 0b1 | Virtual Group 1 interrupts are enabled. |

This bit is an alias of [ICV_IGRPEN1](AArch32-icv_igrpen1.md).Enable.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### VENG0, bit [0]

Virtual Group 0 interrupt enable. Possible values of this bit are:

| VENG0 | Meaning |
| --- | --- |
| 0b0 | Virtual Group 0 interrupts are disabled. |
| 0b1 | Virtual Group 0 interrupts are enabled. |

This bit is an alias of [ICV_IGRPEN0](AArch32-icv_igrpen0.md).Enable.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When EL2 is using System register access, EL1 using either System register or memory-mapped access must be supported.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b1011, opc2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL2) && IsFeatureImplemented(FEAT_GICv3) && (HaveEL(EL2) || HaveEL(EL3))) then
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
        R(t) = ICH_VMCR();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif ICC_MSRE().SRE == '0' then
        Undefined();
    else
        R(t) = ICH_VMCR();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b1011, opc2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL2) && IsFeatureImplemented(FEAT_GICv3) && (HaveEL(EL2) || HaveEL(EL3))) then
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
        ICH_VMCR() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif ICC_MSRE().SRE == '0' then
        Undefined();
    else
        ICH_VMCR() = R(t);
    end;
end;
```
