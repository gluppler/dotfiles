# ICC_SRE_EL1 — Interrupt Controller System Register Enable Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_sre_el1.html)

Controls whether the System register interface or the memory-mapped interface to the GIC CPU interface is used for EL1.

### Configuration

This register is banked between ICC_SRE_EL1 and ICC_SRE_EL1_S and ICC_SRE_EL1_NS.

AArch64 System register ICC_SRE_EL1 bits [31:0] (ICC_SRE_EL1_S) are architecturally mapped to AArch32 System register [ICC_SRE[31:0]](AArch32-icc_sre.md) (ICC_SRE_S).

AArch64 System register ICC_SRE_EL1 bits [31:0] (ICC_SRE_EL1_NS) are architecturally mapped to AArch32 System register [ICC_SRE[31:0]](AArch32-icc_sre.md) (ICC_SRE_NS).

AArch64 System register ICC_SRE_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ICC_SRE[31:0]](AArch32-icc_sre.md).

This register is present only when (GICv3 is implemented or (FEAT_GCIE is implemented and EL2 is implemented)) and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_SRE_EL1 are **UNDEFINED**.

### Attributes

ICC_SRE_EL1 is a 64-bit register.

This register has the following instances:

- ICC_SRE_EL1, when EL3 is not implemented.
- ICC_SRE_EL1_S, when EL3 is implemented.
- ICC_SRE_EL1_NS, when EL3 is implemented.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:3]` | RES0 |
| `[2]` | DIB |
| `[1]` | DFB |
| `[0]` | SRE |

#### Bits [63:3]

Reserved, **RES0**.

#### DIB, bit [2]

Disable IRQ bypass.

| DIB | Meaning |
| --- | --- |
| 0b0 | IRQ bypass enabled. |
| 0b1 | IRQ bypass disabled. |

If EL3 is implemented and [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, this field is a read-only alias of [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DIB.

If EL3 is implemented and [GICD_CTLR](ext-gicd_ctlr.md).DS == 1, and EL2 is not implemented, this field is a read/write alias of [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DIB.

If EL3 is not implemented and EL2 is implemented, this field is a read-only alias of [ICC_SRE_EL2](AArch64-icc_sre_el2.md).DIB.

If [GICD_CTLR](ext-gicd_ctlr.md).DS == 1 and EL2 is implemented, this field is a read-only alias of [ICC_SRE_EL2](AArch64-icc_sre_el2.md).DIB.

In systems that do not support IRQ bypass, this field is RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

When FEAT_GCIE is implemented, access to this field is **RAO/WI**.

#### DFB, bit [1]

Disable FIQ bypass.

| DFB | Meaning |
| --- | --- |
| 0b0 | FIQ bypass enabled. |
| 0b1 | FIQ bypass disabled. |

If EL3 is implemented and [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, this field is a read-only alias of [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DFB.

If EL3 is implemented and [GICD_CTLR](ext-gicd_ctlr.md).DS == 1, and EL2 is not implemented, this field is a read/write alias of [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DFB.

If EL3 is not implemented and EL2 is implemented, this field is a read-only alias of [ICC_SRE_EL2](AArch64-icc_sre_el2.md).DFB.

If [GICD_CTLR](ext-gicd_ctlr.md).DS == 1 and EL2 is implemented, this field is a read-only alias of [ICC_SRE_EL2](AArch64-icc_sre_el2.md).DFB.

In systems that do not support FIQ bypass, this field is RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

When FEAT_GCIE is implemented, access to this field is **RAO/WI**.

#### SRE, bit [0]

System Register Enable.

| SRE | Meaning |
| --- | --- |
| 0b0 | The memory-mapped interface must be used. Access at EL1 to any ICC_* System register other than ICC_SRE_EL1 is trapped to EL1. |
| 0b1 | The System register interface for the current Security state is enabled. |

If software changes this bit from 1 to 0 in the Secure instance of this register, the results are **UNPREDICTABLE**.

If an implementation supports only a System register interface to the GIC CPU interface, this bit is RAO/WI.

If EL3 is implemented and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).SRE==0 the Secure copy of this bit is RAZ/WI. If [ICC_SRE_EL3](AArch64-icc_sre_el3.md).SRE is changed from zero to one, the Secure copy of this bit becomes **UNKNOWN**.

If EL2 is implemented and [ICC_SRE_EL2](AArch64-icc_sre_el2.md).SRE==0 the Non-secure copy of this bit is RAZ/WI. If [ICC_SRE_EL2](AArch64-icc_sre_el2.md).SRE is changed from zero to one, the Non-secure copy of this bit becomes **UNKNOWN**.

If EL3 is implemented and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).SRE==0 the Non-secure copy of this bit is RAZ/WI. If [ICC_SRE_EL3](AArch64-icc_sre_el3.md).SRE is changed from zero to one, the Non-secure copy of this bit becomes **UNKNOWN**.

If Realm Management Extension is implemented, this field is RAO/WI.

GICv3 implementations that do not require GICv2 compatibility might choose to make this bit RAO/WI. The following options are supported:

- The Non-secure copy of [ICC_SRE_EL1](AArch64-icc_sre_el1.md).SRE can be RAO/WI if [ICC_SRE_EL2](AArch64-icc_sre_el2.md).SRE is also RAO/WI. This means all Non-secure software, including VMs using only virtual interrupts, must access the GIC using System registers.
- The Secure copy of [ICC_SRE_EL1](AArch64-icc_sre_el1.md).SRE can be RAO/WI if [ICC_SRE_EL3](AArch64-icc_sre_el3.md).SRE and [ICC_SRE_EL2](AArch64-icc_sre_el2.md).SRE are also RAO/WI. This means that all Secure software must access the GIC using System registers and all Non-secure accesses to registers for physical interrupts must use System registers.

> A VM using only virtual interrupts might still use memory-mapped access if the Non-secure copy of [ICC_SRE_EL1](AArch64-icc_sre_el1.md).SRE is not RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

When FEAT_GCIE is implemented, access to this field is **RAO/WI**.

## Access Instructions

Execution with [ICC_SRE_EL1](AArch64-icc_sre_el1.md).SRE set to 0 might make some System registers **UNKNOWN**.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_SRE_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1100, op2 = 0b101)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE) && HaveEL(EL2))) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && EffectiveICC_SRE_EL3_Enable() == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && EffectiveICC_SRE_EL2_Enable() == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && EffectiveICC_SRE_EL3_Enable() == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            X{64}(t) = ICC_SRE_EL1_S();
        else
            X{64}(t) = ICC_SRE_EL1_NS();
        end;
    else
        X{64}(t) = ICC_SRE_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && EffectiveICC_SRE_EL3_Enable() == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            X{64}(t) = ICC_SRE_EL1_S();
        else
            X{64}(t) = ICC_SRE_EL1_NS();
        end;
    else
        X{64}(t) = ICC_SRE_EL1();
    end;
elsif PSTATE.EL == EL3 then
    if EffectiveSCR_EL3_NS() == '0' then
        X{64}(t) = ICC_SRE_EL1_S();
    else
        X{64}(t) = ICC_SRE_EL1_NS();
    end;
end;
```

```asm
MSR ICC_SRE_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1100, op2 = 0b101)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE) && HaveEL(EL2))) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && EffectiveICC_SRE_EL3_Enable() == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && EffectiveICC_SRE_EL2_Enable() == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && EffectiveICC_SRE_EL3_Enable() == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            ICC_SRE_EL1_S() = X{64}(t);
        else
            ICC_SRE_EL1_NS() = X{64}(t);
        end;
    else
        ICC_SRE_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && EffectiveICC_SRE_EL3_Enable() == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            ICC_SRE_EL1_S() = X{64}(t);
        else
            ICC_SRE_EL1_NS() = X{64}(t);
        end;
    else
        ICC_SRE_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if EffectiveSCR_EL3_NS() == '0' then
        ICC_SRE_EL1_S() = X{64}(t);
    else
        ICC_SRE_EL1_NS() = X{64}(t);
    end;
end;
```
