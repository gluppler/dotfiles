# ICC_AP1R<n>_EL1, n = 0 - 3 — Interrupt Controller Active Priorities Group 1 Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_ap1rn_el1.html)

Provides information about Group 1 active priorities.

### Configuration

This register is banked between ICC_AP1R\<n\>_EL1 and ICC_AP1R\<n\>_EL1_S and ICC_AP1R\<n\>_EL1_NS.

AArch64 System register ICC_AP1R\<n\>_EL1 bits [31:0] (ICC_AP1R\<n\>_EL1_S) are architecturally mapped to AArch32 System register [ICC_AP1R\<n\>[31:0]](AArch32-icc_ap1rn.md) (ICC_AP1R\<n\>_S).

AArch64 System register ICC_AP1R\<n\>_EL1 bits [31:0] (ICC_AP1R\<n\>_EL1_NS) are architecturally mapped to AArch32 System register [ICC_AP1R\<n\>[31:0]](AArch32-icc_ap1rn.md) (ICC_AP1R\<n\>_NS).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_AP1R\<n\>_EL1 are **UNDEFINED**.

### Attributes

ICC_AP1R\<n\>_EL1 is a 64-bit register.

This register has the following instances:

- ICC_AP1R\<n\>_EL1, when EL3 is not implemented.
- ICC_AP1R\<n\>_EL1_S, when EL3 is implemented.
- ICC_AP1R\<n\>_EL1_NS, when EL3 is implemented.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | NMI |
| `[62:32]` | RES0 |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### NMI, bit [63] when FEAT_GICv3_NMI is implemented and n == 0

Indicates whether there is an active NMI priority.

| NMI | Meaning |
| --- | --- |
| 0b0 | There is no active Group 1 NMI, or all active Group 1 NMIs have undergone priority drop. |
| 0b1 | There is an active Group 1 NMI. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bits [62:32]

Reserved, **RES0**.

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

ICC_AP1R1_EL1 is implemented only in implementations that support 6 or more bits of priority. ICC_AP1R2_EL1 and ICC_AP1R3_EL1 are implemented only in implementations that support 7 or more bits of priority. Unimplemented registers are **UNDEFINED**.

Writing to the active priority registers in any order other than the following order will result in **UNPREDICTABLE** behavior:

- [ICC_AP0R\<n\>_EL1](AArch64-icc_ap0rn_el1.md).
- Secure ICC_AP1R\<n\>_EL1.
- Non-secure ICC_AP1R\<n\>_EL1.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_AP1R<m>_EL1 ; Where m = 0-3
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1001, op2 = 0b0:m[1:0])`

```asl
let m:integer = UInt(op2[1:0]);

if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif m == 1 && NUM_GIC_PRIORITY_BITS < 6 then
    Undefined();
elsif (m == 2 || m == 3) && NUM_GIC_PRIORITY_BITS < 7 then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().IRQ == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) && (ICH_VCTLR_EL2().V3 == '0' || !EL2Enabled() || !(ICH_HCR_EL2().TALL1 == '1' || HCR_EL2().IMO == '1')) then
        Undefined();
    elsif ICC_SRE_EL1().SRE == '0' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && ICH_HCR_EL2().TALL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().IMO == '1' then
        X{64}(t) = ICV_AP1R_EL1(m);
    elsif HaveEL(EL3) && SCR_EL3().IRQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            X{64}(t) = ICC_AP1R_EL1_S(m);
        else
            X{64}(t) = ICC_AP1R_EL1_NS(m);
        end;
    else
        X{64}(t) = ICC_AP1R_EL1(m);
    end;
elsif PSTATE.EL == EL2 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().IRQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            X{64}(t) = ICC_AP1R_EL1_S(m);
        else
            X{64}(t) = ICC_AP1R_EL1_NS(m);
        end;
    else
        X{64}(t) = ICC_AP1R_EL1(m);
    end;
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        if EffectiveSCR_EL3_NS() == '0' then
            X{64}(t) = ICC_AP1R_EL1_S(m);
        else
            X{64}(t) = ICC_AP1R_EL1_NS(m);
        end;
    end;
end;
```

```asm
MSR ICC_AP1R<m>_EL1, <Xt> ; Where m = 0-3
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1001, op2 = 0b0:m[1:0])`

```asl
let m:integer = UInt(op2[1:0]);

if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif m == 1 && NUM_GIC_PRIORITY_BITS < 6 then
    Undefined();
elsif (m == 2 || m == 3) && NUM_GIC_PRIORITY_BITS < 7 then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().IRQ == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) && (ICH_VCTLR_EL2().V3 == '0' || !EL2Enabled() || !(ICH_HCR_EL2().TALL1 == '1' || HCR_EL2().IMO == '1')) then
        Undefined();
    elsif ICC_SRE_EL1().SRE == '0' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && ICH_HCR_EL2().TALL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().IMO == '1' then
        ICV_AP1R_EL1(m) = X{64}(t);
    elsif HaveEL(EL3) && SCR_EL3().IRQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            ICC_AP1R_EL1_S(m) = X{64}(t);
        else
            ICC_AP1R_EL1_NS(m) = X{64}(t);
        end;
    else
        ICC_AP1R_EL1(m) = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().IRQ == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            ICC_AP1R_EL1_S(m) = X{64}(t);
        else
            ICC_AP1R_EL1_NS(m) = X{64}(t);
        end;
    else
        ICC_AP1R_EL1(m) = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        if EffectiveSCR_EL3_NS() == '0' then
            ICC_AP1R_EL1_S(m) = X{64}(t);
        else
            ICC_AP1R_EL1_NS(m) = X{64}(t);
        end;
    end;
end;
```
