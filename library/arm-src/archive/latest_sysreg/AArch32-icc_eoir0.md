# ICC_EOIR0 — Interrupt Controller End Of Interrupt Register 0

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-icc_eoir0.html)

A PE writes to this register to inform the CPU interface that it has completed the processing of the specified Group 0 interrupt.

### Configuration

AArch32 System register ICC_EOIR0 bits [31:0] performs the same function as AArch64 System register [ICC_EOIR0_EL1[31:0]](AArch64-icc_eoir0_el1.md).

This register is present only when FEAT_AA32EL1 is implemented and GICv3 is implemented. Otherwise, direct accesses to ICC_EOIR0 are **UNDEFINED**.

### Attributes

ICC_EOIR0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:0]` | INTID |

#### Bits [31:24]

Reserved, **RES0**.

#### INTID, bits [23:0]

The INTID from the corresponding [ICC_IAR0](AArch32-icc_iar0.md) access.

This field has either 16 or 24 bits implemented. The number of implemented bits can be found in [ICC_CTLR](AArch32-icc_ctlr.md).IDbits and [ICC_MCTLR](AArch32-icc_mctlr.md).IDbits. If only 16 bits are implemented, bits [23:16] of this register are **RES0**.

If the EOImode bit for the current Exception level and Security state is 0, a write to this register drops the priority for the interrupt, and also deactivates the interrupt.

If the EOImode bit for the current Exception level and Security state is 1, a write to this register only drops the priority for the interrupt. Software must write to [ICC_DIR](AArch32-icc_dir.md) to deactivate the interrupt.

The appropriate EOImode bit varies as follows:

- If EL3 is implemented and the software is executing in Monitor mode, the appropriate bit is [ICC_MCTLR](AArch32-icc_mctlr.md).EOImode_EL3.
- If EL3 is implemented and the software is not executing in Monitor mode, the bit depends on the current Security state:
  - If the software is executing in Secure state, the bit is [ICC_CTLR](AArch32-icc_ctlr.md).EOImode in the Secure instance of [ICC_CTLR](AArch32-icc_ctlr.md). This is an alias of [ICC_MCTLR](AArch32-icc_mctlr.md).EOImode_EL1S.
  - If the software is executing in Non-secure state, the bit is [ICC_CTLR](AArch32-icc_ctlr.md).EOImode in the Non-secure instance of [ICC_CTLR](AArch32-icc_ctlr.md). This is an alias of [ICC_MCTLR](AArch32-icc_mctlr.md).EOImode_EL1NS.
- If EL3 is not implemented, the appropriate bit is [ICC_CTLR](AArch32-icc_ctlr.md).EOImode.

## Access Instructions

A write to this register must correspond to the most recent valid read by this PE from an Interrupt Acknowledge Register, and must correspond to the INTID that was read from [ICC_IAR0](AArch32-icc_iar0.md), otherwise the system behavior is **UNPREDICTABLE**. A valid read is a read that returns a valid INTID that is not a special INTID.

A write of a Special INTID is ignored. For more information, see 'Special INTIDs' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

Accesses to this register use the following encodings in the System register encoding space:

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1100, CRm = 0b1000, opc2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_GICv3)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().FIQ == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().FIQ == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif ICC_SRE().SRE == '0' then
        Undefined();
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && ICH_HCR_EL2().TALL0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && ICH_HCR().TALL0 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().FMO == '1' then
        ICV_EOIR0() = R(t);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().FMO == '1' then
        ICV_EOIR0() = R(t);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().FIQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().FIQ == '1' then
        Undefined();
    else
        ICC_EOIR0() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if ICC_HSRE().SRE == '0' then
        Undefined();
    elsif HaveEL(EL3) && !ELUsingAArch32(EL3) && SCR_EL3().FIQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SCR().FIQ == '1' then
        Undefined();
    else
        ICC_EOIR0() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if ICC_MSRE().SRE == '0' then
        Undefined();
    elsif SCR().FIQ == '1' && PSTATE.M != M32_Monitor then
        Undefined();
    else
        ICC_EOIR0() = R(t);
    end;
end;
```
