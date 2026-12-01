# ICC_SRE_EL2 — Interrupt Controller System Register Enable Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_sre_el2.html)

Controls whether the System register interface or the memory-mapped interface to the GIC CPU interface is used for EL2.

### Configuration

AArch64 System register ICC_SRE_EL2 bits [31:0] are architecturally mapped to AArch32 System register [ICC_HSRE[31:0]](AArch32-icc_hsre.md).

This register is present only when (GICv3 is implemented or (FEAT_GCIE is implemented and EL2 is implemented)), (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_SRE_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

ICC_SRE_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:4]` | RES0 |
| `[3]` | Enable |
| `[2]` | DIB |
| `[1]` | DFB |
| `[0]` | SRE |

#### Bits [63:4]

Reserved, **RES0**.

#### Enable, bit [3]

Enable. Enables lower Exception level access to [ICC_SRE_EL1](AArch64-icc_sre_el1.md).

| Enable | Meaning |
| --- | --- |
| 0b0 | When EL2 is implemented and enabled in the current Security state, EL1 accesses to [ICC_SRE_EL1](AArch64-icc_sre_el1.md) trap to EL2. |
| 0b1 | EL1 accesses to [ICC_SRE_EL1](AArch64-icc_sre_el1.md) do not trap to EL2. |

If ICC_SRE_EL2.SRE is RAO/WI, an implementation is permitted to make the Enable bit RAO/WI.

If ICC_SRE_EL2.SRE is 0, the Enable bit behaves as 1 for all purposes other than reading the value of the bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

When FEAT_GCIE is implemented, access to this field is **RAO/WI**.

#### DIB, bit [2]

Disable IRQ bypass.

| DIB | Meaning |
| --- | --- |
| 0b0 | IRQ bypass enabled. |
| 0b1 | IRQ bypass disabled. |

If EL3 is implemented and [GICD_CTLR](ext-gicd_ctlr.md).DS is 0, this field is a read-only alias of [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DIB.

If EL3 is implemented and [GICD_CTLR](ext-gicd_ctlr.md).DS is 1, this field is a read/write alias of [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DIB.

In systems that do not support IRQ bypass, this bit is RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

When FEAT_GCIE is implemented, access to this field is **RAO/WI**.

#### DFB, bit [1]

Disable FIQ bypass.

| DFB | Meaning |
| --- | --- |
| 0b0 | FIQ bypass enabled. |
| 0b1 | FIQ bypass disabled. |

If EL3 is implemented and [GICD_CTLR](ext-gicd_ctlr.md).DS is 0, this field is a read-only alias of [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DFB.

If EL3 is implemented and [GICD_CTLR](ext-gicd_ctlr.md).DS is 1, this field is a read/write alias of [ICC_SRE_EL3](AArch64-icc_sre_el3.md).DFB.

In systems that do not support FIQ bypass, this bit is RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

When FEAT_GCIE is implemented, access to this field is **RAO/WI**.

#### SRE, bit [0]

System Register Enable.

| SRE | Meaning |
| --- | --- |
| 0b0 | The memory-mapped interface must be used. Access at EL2 to any ICH_* or ICC_* register other than [ICC_SRE_EL1](AArch64-icc_sre_el1.md) or ICC_SRE_EL2, is trapped to EL2. |
| 0b1 | The System register interface to the ICH_* registers and the EL1 and EL2 ICC_* registers is enabled for EL2. |

If software changes this bit from 1 to 0, the results are **UNPREDICTABLE**.

If an implementation supports only a System register interface to the GIC CPU interface, this bit is RAO/WI.

If EL3 is implemented and [ICC_SRE_EL3](AArch64-icc_sre_el3.md).SRE==0 this bit is RAZ/WI. If [ICC_SRE_EL3](AArch64-icc_sre_el3.md).SRE is changed from zero to one, this bit becomes **UNKNOWN**.

If Realm Management Extension is implemented, this field is RAO/WI.

FEAT_GICv3 implementations that do not require GICv2 compatibility might choose to make this bit RAO/WI, but this is only allowed if [ICC_SRE_EL3](AArch64-icc_sre_el3.md).SRE is also RAO/WI.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

When FEAT_GCIE is implemented, access to this field is **RAO/WI**.

## Access Instructions

Execution with [ICC_SRE_EL2](AArch64-icc_sre_el2.md).SRE set to 0 might make some System registers **UNKNOWN**.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_SRE_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1001, op2 = 0b101)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE) && HaveEL(EL2))) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && EffectiveICC_SRE_EL3_Enable() == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && EffectiveICC_SRE_EL3_Enable() == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ICC_SRE_EL2();
    end;
elsif PSTATE.EL == EL3 then
    if EffectiveSCR_EL3_NS() == '0' && (!IsFeatureImplemented(FEAT_SEL2) || (IsFeatureImplemented(FEAT_SEL2) && !IsSecureEL2Enabled())) then
        Undefined();
    else
        X{64}(t) = ICC_SRE_EL2();
    end;
end;
```

```asm
MSR ICC_SRE_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1001, op2 = 0b101)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE) && HaveEL(EL2))) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && EffectiveICC_SRE_EL3_Enable() == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && EffectiveICC_SRE_EL3_Enable() == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        ICC_SRE_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if EffectiveSCR_EL3_NS() == '0' && (!IsFeatureImplemented(FEAT_SEL2) || (IsFeatureImplemented(FEAT_SEL2) && !IsSecureEL2Enabled())) then
        Undefined();
    else
        ICC_SRE_EL2() = X{64}(t);
    end;
end;
```
