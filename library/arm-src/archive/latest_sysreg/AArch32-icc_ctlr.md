# ICC_CTLR — Interrupt Controller Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-icc_ctlr.html)

Controls aspects of the behavior of the GIC CPU interface and provides information about the features implemented.

### Configuration

This register is banked between ICC_CTLR and ICC_CTLR_S and ICC_CTLR_NS.

AArch32 System register ICC_CTLR bits [31:0] (ICC_CTLR_S) are architecturally mapped to AArch64 System register [ICC_CTLR_EL1[31:0]](AArch64-icc_ctlr_el1.md) (ICC_CTLR_EL1_S).

AArch32 System register ICC_CTLR bits [31:0] (ICC_CTLR_NS) are architecturally mapped to AArch64 System register [ICC_CTLR_EL1[31:0]](AArch64-icc_ctlr_el1.md) (ICC_CTLR_EL1_NS).

This register is present only when FEAT_AA32EL1 is implemented and GICv3 is implemented. Otherwise, direct accesses to ICC_CTLR are **UNDEFINED**.

### Attributes

ICC_CTLR is a 32-bit register.

This register has the following instances:

- ICC_CTLR, when EL3 is not implemented or FEAT_AA64 is implemented.
- ICC_CTLR_S, when FEAT_AA32EL3 is implemented.
- ICC_CTLR_NS, when FEAT_AA32EL3 is implemented.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:20]` | RES0 |
| `[19]` | ExtRange |
| `[18]` | RSS |
| `[17:16]` | RES0 |
| `[15]` | A3V |
| `[14]` | SEIS |
| `[13:11]` | IDbits |
| `[10:8]` | PRIbits |
| `[7]` | RES0 |
| `[6]` | PMHE |
| `[5:2]` | RES0 |
| `[1]` | EOImode |
| `[0]` | CBPR |

#### Bits [31:20]

Reserved, **RES0**.

#### ExtRange, bit [19]

Extended INTID range.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ExtRange | Meaning |
| --- | --- |
| 0b0 | CPU interface does not support INTIDs in the range 1024..8191.<br>Behavior is **UNPREDICTABLE** if the IRI delivers an interrupt in the range 1024 to 8191 to the CPU interface.<br>Arm strongly recommends that the IRI is not configured to deliver interrupts in this range to a PE that does not support them. |
| 0b1 | CPU interface supports INTIDs in the range 1024..8191.<br>All INTIDs in the range 1024..8191 are treated as requiring deactivation. |

If EL3 is implemented, ICC_CTLR_EL1.ExtRange is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).ExtRange.

Access to this field is **RO**.

#### RSS, bit [18]

Range Selector Support.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RSS | Meaning |
| --- | --- |
| 0b0 | Targeted SGIs with affinity level 0 values of 0 - 15 are supported. |
| 0b1 | Targeted SGIs with affinity level 0 values of 0 - 255 are supported. |

Access to this field is **RO**.

#### Bits [17:16]

Reserved, **RES0**.

#### A3V, bit [15]

Affinity 3 Valid.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| A3V | Meaning |
| --- | --- |
| 0b0 | The CPU interface logic only supports zero values of Affinity 3 in SGI generation System registers. |
| 0b1 | The CPU interface logic supports nonzero values of Affinity 3 in SGI generation System registers. |

If EL3 is implemented and using AArch32, this bit is an alias of [ICC_MCTLR](AArch32-icc_mctlr.md).A3V.

If EL3 is implemented and using AArch64, this bit is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).A3V.

Access to this field is **RO**.

#### SEIS, bit [14]

SEI Support. Indicates whether the CPU interface supports local generation of SEIs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SEIS | Meaning |
| --- | --- |
| 0b0 | The CPU interface logic does not support local generation of SEIs. |
| 0b1 | The CPU interface logic supports local generation of SEIs. |

If EL3 is implemented and using AArch32, this bit is an alias of [ICC_MCTLR](AArch32-icc_mctlr.md).SEIS.

If EL3 is implemented and using AArch64, this bit is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).SEIS.

Access to this field is **RO**.

#### IDbits, bits [13:11]

Identifier bits. The number of physical interrupt identifier bits supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IDbits | Meaning |
| --- | --- |
| 0b000 | 16 bits. |
| 0b001 | 24 bits. |

All other values are reserved.

If EL3 is implemented and using AArch32, this field is an alias of [ICC_MCTLR](AArch32-icc_mctlr.md).IDbits.

If EL3 is implemented and using AArch64, this field is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).IDbits.

Access to this field is **RO**.

#### PRIbits, bits [10:8]

Priority bits. The number of priority bits implemented, minus one.

An implementation that supports two Security states must implement at least 32 levels of physical priority (5 priority bits).

An implementation that supports only a single Security state must implement at least 16 levels of physical priority (4 priority bits).

> This field always returns the number of priority bits implemented, regardless of the Security state of the access or the value of [GICD_CTLR](ext-gicd_ctlr.md).DS.

The division between group priority and subpriority is defined in the binary point registers [ICC_BPR0](AArch32-icc_bpr0.md) and [ICC_BPR1](AArch32-icc_bpr1.md).

If EL3 is implemented and using AArch32, physical accesses return the value from [ICC_MCTLR](AArch32-icc_mctlr.md).PRIbits.

If EL3 is implemented and using AArch64, physical accesses return the value from [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).PRIbits.

If EL3 is not implemented, physical accesses return the value from this field.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bit [7]

Reserved, **RES0**.

#### PMHE, bit [6]

Priority Mask Hint Enable. Controls whether the priority mask register is used as a hint for interrupt distribution:

| PMHE | Meaning |
| --- | --- |
| 0b0 | Disables use of [ICC_PMR](AArch32-icc_pmr.md) as a hint for interrupt distribution. |
| 0b1 | Enables use of [ICC_PMR](AArch32-icc_pmr.md) as a hint for interrupt distribution. |

If EL3 is implemented:

- If EL3 is using AArch32, this bit is an alias of [ICC_MCTLR](AArch32-icc_mctlr.md).PMHE.
- If EL3 is using AArch64, this bit is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).PMHE.
- If [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, this bit is read-only.
- If [GICD_CTLR](ext-gicd_ctlr.md).DS == 1, this bit is read/write.

If EL3 is not implemented, it is **IMPLEMENTATION DEFINED** whether this bit is read-only or read/write:

- If this bit is read-only, an implementation can choose to make this field RAZ/WI or RAO/WI.
- If this bit is read/write, it resets to zero.

#### Bits [5:2]

Reserved, **RES0**.

#### EOImode, bit [1]

EOI mode for the current Security state. Controls whether a write to an End of Interrupt register also deactivates the interrupt:

| EOImode | Meaning |
| --- | --- |
| 0b0 | [ICC_EOIR0](AArch32-icc_eoir0.md) and [ICC_EOIR1](AArch32-icc_eoir1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICC_DIR](AArch32-icc_dir.md) are **UNPREDICTABLE**. |
| 0b1 | [ICC_EOIR0](AArch32-icc_eoir0.md) and [ICC_EOIR1](AArch32-icc_eoir1.md) provide priority drop functionality only. [ICC_DIR](AArch32-icc_dir.md) provides interrupt deactivation functionality. |

If EL3 is implemented:

- If EL3 is using AArch32, this bit is an alias of [ICC_MCTLR](AArch32-icc_mctlr.md).EOImode_EL1{S, NS} where S or NS corresponds to the current Security state.
- If EL3 is using AArch64, this bit is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).EOImode_EL1{S, NS} where S or NS corresponds to the current Security state.

If EL3 is not implemented, it is **IMPLEMENTATION DEFINED** whether this bit is read-only or read/write:

- If this bit is read-only, an implementation can choose to make this field RAZ/WI or RAO/WI.
- If this bit is read/write, it resets to zero.

#### CBPR, bit [0]

Common Binary Point Register. Controls whether the same register is used for interrupt preemption of both Group 0 and Group 1 interrupts:

| CBPR | Meaning |
| --- | --- |
| 0b0 | [ICC_BPR0](AArch32-icc_bpr0.md) determines the preemption group for Group 0 interrupts only.<br>[ICC_BPR1](AArch32-icc_bpr1.md) determines the preemption group for Group 1 interrupts. |
| 0b1 | [ICC_BPR0](AArch32-icc_bpr0.md) determines the preemption group for both Group 0 and Group 1 interrupts. |

If EL3 is implemented:

- If EL3 is using AArch32, this bit is an alias of [ICC_MCTLR](AArch32-icc_mctlr.md).CBPR_EL1{S,NS} where S or NS corresponds to the current Security state.
- If EL3 is using AArch64, this bit is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).CBPR_EL1{S,NS} where S or NS corresponds to the current Security state.
- If [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, this bit is read-only.
- If [GICD_CTLR](ext-gicd_ctlr.md).DS == 1, this bit is read/write.

If EL3 is not implemented, it is **IMPLEMENTATION DEFINED** whether this bit is read-only or read/write:

- If this bit is read-only, an implementation can choose to make this field RAZ/WI or RAO/WI.
- If this bit is read/write, it resets to zero.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1100, CRm = 0b1100, opc2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_GICv3)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().[IRQ,FIQ] == '11' then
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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && ICH_HCR_EL2().TC == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && ICH_HCR().TC == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().FMO == '1' then
        R(t) = ICV_CTLR();
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().IMO == '1' then
        R(t) = ICV_CTLR();
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().FMO == '1' then
        R(t) = ICV_CTLR();
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().IMO == '1' then
        R(t) = ICV_CTLR();
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().[IRQ,FIQ] == '11' then
        Undefined();
    elsif HaveEL(EL3) then
        R(t) = ICC_CTLR_NS();
    else
        R(t) = ICC_CTLR();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_HSRE().SRE == '0' then
        Undefined();
    elsif HaveEL(EL3) && !ELUsingAArch32(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SCR().[IRQ,FIQ] == '11' then
        Undefined();
    elsif HaveEL(EL3) then
        R(t) = ICC_CTLR_NS();
    else
        R(t) = ICC_CTLR();
    end;
elsif PSTATE.EL == EL3 then
    if ICC_MSRE().SRE == '0' then
        Undefined();
    elsif SCR().[IRQ,FIQ] == '11' && PSTATE.M != M32_Monitor then
        Undefined();
    else
        if EffectiveSCR_EL3_NS() == '0' then
            R(t) = ICC_CTLR_S();
        else
            R(t) = ICC_CTLR_NS();
        end;
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1100, CRm = 0b1100, opc2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_GICv3)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().[IRQ,FIQ] == '11' then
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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && ICH_HCR_EL2().TC == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && ICH_HCR().TC == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().FMO == '1' then
        ICV_CTLR() = R(t);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().IMO == '1' then
        ICV_CTLR() = R(t);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().FMO == '1' then
        ICV_CTLR() = R(t);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().IMO == '1' then
        ICV_CTLR() = R(t);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && SCR().[IRQ,FIQ] == '11' then
        Undefined();
    elsif HaveEL(EL3) then
        ICC_CTLR_NS() = R(t);
    else
        ICC_CTLR() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if ICC_HSRE().SRE == '0' then
        Undefined();
    elsif HaveEL(EL3) && !ELUsingAArch32(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        end;
    elsif HaveEL(EL3) && ELUsingAArch32(EL3) && SCR().[IRQ,FIQ] == '11' then
        Undefined();
    elsif HaveEL(EL3) then
        ICC_CTLR_NS() = R(t);
    else
        ICC_CTLR() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if ICC_MSRE().SRE == '0' then
        Undefined();
    elsif SCR().[IRQ,FIQ] == '11' && PSTATE.M != M32_Monitor then
        Undefined();
    else
        if EffectiveSCR_EL3_NS() == '0' then
            ICC_CTLR_S() = R(t);
        else
            ICC_CTLR_NS() = R(t);
        end;
    end;
end;
```
