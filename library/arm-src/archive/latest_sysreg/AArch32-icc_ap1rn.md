# ICC_AP1R<n>, n = 0 - 3 — Interrupt Controller Active Priorities Group 1 Registers

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-icc_ap1rn.html)

Provides information about Group 1 active priorities.

### Configuration

This register is banked between ICC_AP1R\<n\> and ICC_AP1R\<n\>_S and ICC_AP1R\<n\>_NS.

AArch32 System register ICC_AP1R\<n\> bits [31:0] (ICC_AP1R\<n\>_S) are architecturally mapped to AArch64 System register [ICC_AP1R\<n\>_EL1[31:0]](AArch64-icc_ap1rn_el1.md) (ICC_AP1R\<n\>_EL1_S).

AArch32 System register ICC_AP1R\<n\> bits [31:0] (ICC_AP1R\<n\>_NS) are architecturally mapped to AArch64 System register [ICC_AP1R\<n\>_EL1[31:0]](AArch64-icc_ap1rn_el1.md) (ICC_AP1R\<n\>_EL1_NS).

This register is present only when FEAT_AA32EL1 is implemented and GICv3 is implemented. Otherwise, direct accesses to ICC_AP1R\<n\> are **UNDEFINED**.

### Attributes

ICC_AP1R\<n\> is a 32-bit register.

This register has the following instances:

- ICC_AP1R\<n\>, when EL3 is not implemented or FEAT_AA64 is implemented.
- ICC_AP1R\<n\>_S, when FEAT_AA32EL3 is implemented.
- ICC_AP1R\<n\>_NS, when FEAT_AA32EL3 is implemented.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a Warm reset, this field resets to the expression `0x00000000`.

#### Additional information

The contents of these registers are **IMPLEMENTATION DEFINED** with the one architectural requirement that the value `0x00000000` is consistent with no interrupts being active.

## Access Instructions

Writing to these registers with any value other than the last read value of the register (or `0x00000000` when there are no Group 1 active priorities) might result in **UNPREDICTABLE** behavior of the interrupt prioritization system, causing:

- Interrupts that should preempt execution to not preempt execution.
- Interrupts that should not preempt execution to preempt execution.

ICC_AP1R1 is implemented only in implementations that support 6 or more bits of preemption. ICC_AP1R2 and ICC_AP1R3 are implemented only in implementations that support 7 bits of preemption. Unimplemented registers are **UNDEFINED**.

> The number of bits of preemption is indicated by [ICH_VTR](AArch32-ich_vtr.md).PREbits.

Writing to the active priority registers in any order other than the following order will result in **UNPREDICTABLE** behavior:

- [ICC_AP0R\<n\>](AArch32-icc_ap0rn.md)
- Secure ICC_AP1R\<n\>
- Non-secure ICC_AP1R\<n\>

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-3
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1100, CRm = 0b1001, opc2 = 0b0:m[1:0])`

```asl
let m:integer = UInt(opc2[1:0]);

if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_GICv3)) then
    Undefined();
elsif m == 1 && NUM_GIC_PRIORITY_BITS < 6 then
    Undefined();
elsif (m == 2 || m == 3) && NUM_GIC_PRIORITY_BITS < 7 then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().IRQ == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().IRQ == '1' then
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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && ICH_HCR_EL2().TALL1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && ICH_HCR().TALL1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().IMO == '1' then
        R(t) = ICV_AP1R(m);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().IMO == '1' then
        R(t) = ICV_AP1R(m);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().IRQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().IRQ == '1' then
        Undefined();
    elsif HaveEL(EL3) then
        R(t) = ICC_AP1R_NS(m);
    else
        R(t) = ICC_AP1R(m);
    end;
elsif PSTATE.EL == EL2 then
    if ICC_HSRE().SRE == '0' then
        Undefined();
    elsif HaveEL(EL3) && !ELUsingAArch32(EL3) && SCR_EL3().IRQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SCR().IRQ == '1' then
        Undefined();
    elsif HaveEL(EL3) then
        R(t) = ICC_AP1R_NS(m);
    else
        R(t) = ICC_AP1R(m);
    end;
elsif PSTATE.EL == EL3 then
    if ICC_MSRE().SRE == '0' then
        Undefined();
    elsif SCR().IRQ == '1' && PSTATE.M != M32_Monitor then
        Undefined();
    else
        if EffectiveSCR_EL3_NS() == '0' then
            R(t) = ICC_AP1R_S(m);
        else
            R(t) = ICC_AP1R_NS(m);
        end;
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>} ; Where m = 0-3
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1100, CRm = 0b1001, opc2 = 0b0:m[1:0])`

```asl
let m:integer = UInt(opc2[1:0]);

if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_GICv3)) then
    Undefined();
elsif m == 1 && NUM_GIC_PRIORITY_BITS < 6 then
    Undefined();
elsif (m == 2 || m == 3) && NUM_GIC_PRIORITY_BITS < 7 then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().IRQ == '1' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().IRQ == '1' then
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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && ICH_HCR_EL2().TALL1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && ICH_HCR().TALL1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().IMO == '1' then
        ICV_AP1R(m) = R(t);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().IMO == '1' then
        ICV_AP1R(m) = R(t);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().IRQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().IRQ == '1' then
        Undefined();
    elsif HaveEL(EL3) then
        ICC_AP1R_NS(m) = R(t);
    else
        ICC_AP1R(m) = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if ICC_HSRE().SRE == '0' then
        Undefined();
    elsif HaveEL(EL3) && !ELUsingAArch32(EL3) && SCR_EL3().IRQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SCR().IRQ == '1' then
        Undefined();
    elsif HaveEL(EL3) then
        ICC_AP1R_NS(m) = R(t);
    else
        ICC_AP1R(m) = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if ICC_MSRE().SRE == '0' then
        Undefined();
    elsif SCR().IRQ == '1' && PSTATE.M != M32_Monitor then
        Undefined();
    else
        if EffectiveSCR_EL3_NS() == '0' then
            ICC_AP1R_S(m) = R(t);
        else
            ICC_AP1R_NS(m) = R(t);
        end;
    end;
end;
```
