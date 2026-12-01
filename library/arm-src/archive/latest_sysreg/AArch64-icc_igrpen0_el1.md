# ICC_IGRPEN0_EL1 — Interrupt Controller Interrupt Group 0 Enable Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_igrpen0_el1.html)

Controls whether Group 0 interrupts are enabled or not.

### Configuration

AArch64 System register ICC_IGRPEN0_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ICC_IGRPEN0[31:0]](AArch32-icc_igrpen0.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_IGRPEN0_EL1 are **UNDEFINED**.

### Attributes

ICC_IGRPEN0_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:1]` | RES0 |
| `[0]` | Enable |

#### Bits [63:1]

Reserved, **RES0**.

#### Enable, bit [0]

Enables Group 0 interrupts.

| Enable | Meaning |
| --- | --- |
| 0b0 | Group 0 interrupts are disabled. |
| 0b1 | Group 0 interrupts are enabled. |

Virtual accesses to this register update [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VENG0.

If the highest priority pending interrupt for that PE is a Group 0 interrupt using 1 of N model, then the interrupt will be targeted to another PE as a result of the Enable bit changing from 1 to 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_IGRPEN0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1100, op2 = 0b110)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().FIQ == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) && (ICH_VCTLR_EL2().V3 == '0' || !EL2Enabled() || !((IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().ICC_IGRPENn_EL1 == '1') || ICH_HCR_EL2().TALL0 == '1' || HCR_EL2().FMO == '1')) then
        Undefined();
    elsif ICC_SRE_EL1().SRE == '0' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().ICC_IGRPENn_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && ICH_HCR_EL2().TALL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().FMO == '1' then
        X{64}(t) = ICV_IGRPEN0_EL1();
    elsif HaveEL(EL3) && SCR_EL3().FIQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ICC_IGRPEN0_EL1();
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
        X{64}(t) = ICC_IGRPEN0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = ICC_IGRPEN0_EL1();
    end;
end;
```

```asm
MSR ICC_IGRPEN0_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1100, op2 = 0b110)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().FIQ == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) && (ICH_VCTLR_EL2().V3 == '0' || !EL2Enabled() || !((IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().ICC_IGRPENn_EL1 == '1') || ICH_HCR_EL2().TALL0 == '1' || HCR_EL2().FMO == '1')) then
        Undefined();
    elsif ICC_SRE_EL1().SRE == '0' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().ICC_IGRPENn_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && ICH_HCR_EL2().TALL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().FMO == '1' then
        ICV_IGRPEN0_EL1() = X{64}(t);
    elsif HaveEL(EL3) && SCR_EL3().FIQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        ICC_IGRPEN0_EL1() = X{64}(t);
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
        ICC_IGRPEN0_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        ICC_IGRPEN0_EL1() = X{64}(t);
    end;
end;
```
