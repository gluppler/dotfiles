# ICC_EOIR0_EL1 — Interrupt Controller End Of Interrupt Register 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_eoir0_el1.html)

A PE writes to this register to inform the CPU interface that it has completed the processing of the specified Group 0 interrupt.

### Configuration

AArch64 System register ICC_EOIR0_EL1 bits [31:0] performs the same function as AArch32 System register [ICC_EOIR0[31:0]](AArch32-icc_eoir0.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_EOIR0_EL1 are **UNDEFINED**.

### Attributes

ICC_EOIR0_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:24]` | RES0 |
| `[23:0]` | INTID |

#### Bits [63:24]

Reserved, **RES0**.

#### INTID, bits [23:0]

The INTID from the corresponding [ICC_IAR0_EL1](AArch64-icc_iar0_el1.md) access.

This field has either 16 or 24 bits implemented. The number of implemented bits can be found in [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).IDbits and [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).IDbits. If only 16 bits are implemented, bits [23:16] of this register are **RES0**.

If the EOImode bit for the current Exception level and Security state is 0, a write to this register drops the priority for the interrupt, and also deactivates the interrupt.

If the EOImode bit for the current Exception level and Security state is 1, a write to this register only drops the priority for the interrupt. Software must write to [ICC_DIR_EL1](AArch64-icc_dir_el1.md) to deactivate the interrupt.

The EOImode bit for the current Exception level and Security state is determined as follows:

- If EL3 is implemented and the software is executing at EL3, the appropriate bit is [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).EOImode_EL3.
- If EL3 is implemented and the software is not executing at EL3, the bit depends on the current Security state:
  - If the software is executing in Secure state, the bit is [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).EOImode_EL1S.
  - If the software is executing in Non-secure state, the bit is [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).EOImode_EL1NS.
- If EL3 is not implemented, the appropriate bit is [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).EOIMode.

## Access Instructions

A write to this register must correspond to the most recent valid read by this PE from an Interrupt Acknowledge Register, and must correspond to the INTID that was read from [ICC_IAR0_EL1](AArch64-icc_iar0_el1.md), otherwise the system behavior is **UNPREDICTABLE**. A valid read is a read that returns a valid INTID that is not a special INTID.

A write of a Special INTID is ignored. For more information, see 'Special INTIDs' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

Accesses to this register use the following encodings in the System register encoding space:

```asm
MSR ICC_EOIR0_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1000, op2 = 0b001)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().FIQ == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) && (ICH_VCTLR_EL2().V3 == '0' || !EL2Enabled() || !(ICH_HCR_EL2().TALL0 == '1' || HCR_EL2().FMO == '1')) then
        Undefined();
    elsif ICC_SRE_EL1().SRE == '0' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && ICH_HCR_EL2().TALL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().FMO == '1' then
        ICV_EOIR0_EL1() = X{64}(t);
    elsif HaveEL(EL3) && SCR_EL3().FIQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        ICC_EOIR0_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().FIQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        ICC_EOIR0_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        ICC_EOIR0_EL1() = X{64}(t);
    end;
end;
```
