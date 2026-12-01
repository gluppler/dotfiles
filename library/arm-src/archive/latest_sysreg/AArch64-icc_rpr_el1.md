# ICC_RPR_EL1 — Interrupt Controller Running Priority Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_rpr_el1.html)

Indicates the Running priority of the CPU interface.

### Configuration

AArch64 System register ICC_RPR_EL1 bits [31:0] performs the same function as AArch32 System register [ICC_RPR[31:0]](AArch32-icc_rpr.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_RPR_EL1 are **UNDEFINED**.

### Attributes

ICC_RPR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | NMI |
| `[62]` | NMI_NS |
| `[61:32]` | RES0 |
| `[31:8]` | RES0 |
| `[7:0]` | Priority |

#### NMI, bit [63] when FEAT_GICv3_NMI is implemented

Indicates whether the running priority is from a NMI.

| NMI | Meaning |
| --- | --- |
| 0b0 | When [GICD_CTLR](ext-gicd_ctlr.md).DS==1, there are no Active NMIs, or all Active NMIs have undergone priority drop.<br>When [GICD_CTLR](ext-gicd_ctlr.md).DS==0:<br>• For Non-secure and Realm reads, there are no Active Non-secure Group 1 NMIs, or all Active Non-secure Group 1 NMIs have undergone priority drop.<br>• For Secure and Root reads, there are no Active Secure Group 1 NMIs, or all Active Secure Group 1 NMIs have undergone priority drop. |
| 0b1 | When [GICD_CTLR](ext-gicd_ctlr.md).DS==1, there is an Active NMI.<br>When [GICD_CTLR](ext-gicd_ctlr.md).DS==0:<br>• For Non-secure and Realm reads, there is an Active Non-secure Group 1 NMI.<br>• For Secure and Root reads, there is an Active Secure Group 1 NMI. |

#### Otherwise

Reserved, **RES0**.

#### NMI_NS, bit [62] when FEAT_GICv3_NMI is implemented and EL3 is implemented

Indicates whether the running priority is from a Non-secure Group 1 NMI.

| NMI_NS | Meaning |
| --- | --- |
| 0b0 | There are no Active Non-secure Group 1 NMIs, or all Active Non-secure Group 1 NMIs have undergone priority drop. |
| 0b1 | There is an Active Non-secure Group 1 NMI which has not undergone priority drop. |

For Non-secure and Realm accesses, this field is **RES0**.

#### Otherwise

Reserved, **RES0**.

#### Bits [61:8]

Reserved, **RES0**.

#### Priority, bits [7:0]

The current running priority on the CPU interface. This is the group priority of the current active interrupt.

The group priority of a Secure NMI, or NMI when GICD_CTLR.DS is 1, is `0x00`. The group priority of a Non-secure NMI is `0x80`, saturated to `0x00` for Non-secure reads.

If there are no active interrupts on the CPU interface, or all active interrupts have undergone a priority drop, the value returned is the Idle priority.

The priority returned is the group priority as if the BPR for the current Exception level and Security state was set to the minimum value of BPR for the number of implemented priority bits.

> If 8 bits of priority are implemented the group priority is bits[7:1] of the priority.

## Access Instructions

Software cannot determine the number of implemented priority bits from a read of this register.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_RPR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1011, op2 = 0b011)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().[IRQ,FIQ] == '11' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) && (ICH_VCTLR_EL2().V3 == '0' || !EL2Enabled() || !(ICH_HCR_EL2().TC == '1' || HCR_EL2().FMO == '1' || HCR_EL2().IMO == '1')) then
        Undefined();
    elsif ICC_SRE_EL1().SRE == '0' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && ICH_HCR_EL2().TC == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().FMO == '1' then
        X{64}(t) = ICV_RPR_EL1();
    elsif EL2Enabled() && HCR_EL2().IMO == '1' then
        X{64}(t) = ICV_RPR_EL1();
    elsif HaveEL(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ICC_RPR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ICC_RPR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = ICC_RPR_EL1();
    end;
end;
```
