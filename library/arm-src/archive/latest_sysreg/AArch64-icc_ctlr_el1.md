# ICC_CTLR_EL1 — Interrupt Controller Control Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_ctlr_el1.html)

Controls aspects of the behavior of the GIC CPU interface and provides information about the features implemented.

### Configuration

This register is banked between ICC_CTLR_EL1 and ICC_CTLR_EL1_S and ICC_CTLR_EL1_NS.

AArch64 System register ICC_CTLR_EL1 bits [31:0] (ICC_CTLR_EL1_S) are architecturally mapped to AArch32 System register [ICC_CTLR[31:0]](AArch32-icc_ctlr.md) (ICC_CTLR_S).

AArch64 System register ICC_CTLR_EL1 bits [31:0] (ICC_CTLR_EL1_NS) are architecturally mapped to AArch32 System register [ICC_CTLR[31:0]](AArch32-icc_ctlr.md) (ICC_CTLR_NS).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_CTLR_EL1 are **UNDEFINED**.

### Attributes

ICC_CTLR_EL1 is a 64-bit register.

This register has the following instances:

- ICC_CTLR_EL1, when EL3 is not implemented.
- ICC_CTLR_EL1_S, when EL3 is implemented.
- ICC_CTLR_EL1_NS, when EL3 is implemented.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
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

#### Bits [63:20]

Reserved, **RES0**.

#### ExtRange, bit [19]

Extended INTID range.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ExtRange | Meaning |
| --- | --- |
| 0b0 | CPU interface does not support INTIDs in the range 1024..8191.<br>• Behavior is **UNPREDICTABLE** if the IRI delivers an interrupt in the range 1024 to 8191 to the CPU interface.<br>Arm strongly recommends that the IRI is not configured to deliver interrupts in this range to a PE that does not support them. |
| 0b1 | CPU interface supports INTIDs in the range 1024..8191<br>• All INTIDs in the range 1024..8191 are treated as requiring deactivation. |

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

If EL3 is implemented, this bit is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).A3V.

Access to this field is **RO**.

#### SEIS, bit [14]

SEI Support. Indicates whether the CPU interface supports local generation of SEIs:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SEIS | Meaning |
| --- | --- |
| 0b0 | The CPU interface logic does not support local generation of SEIs. |
| 0b1 | The CPU interface logic supports local generation of SEIs. |

If EL3 is implemented, this bit is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).SEIS.

Access to this field is **RO**.

#### IDbits, bits [13:11]

Identifier bits. The number of physical interrupt identifier bits supported:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IDbits | Meaning |
| --- | --- |
| 0b000 | 16 bits. |
| 0b001 | 24 bits. |

All other values are reserved.

If EL3 is implemented, this field is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).IDbits.

Access to this field is **RO**.

#### PRIbits, bits [10:8]

Priority bits. The number of priority bits implemented, minus one.

An implementation that supports two Security states must implement at least 32 levels of physical priority (5 priority bits).

An implementation that supports only a single Security state must implement at least 16 levels of physical priority (4 priority bits).

> This field always returns the number of priority bits implemented, regardless of the Security state of the access or the value of [GICD_CTLR](ext-gicd_ctlr.md).DS.

For physical accesses, this field determines the minimum value of [ICC_BPR0_EL1](AArch64-icc_bpr0_el1.md).

If EL3 is implemented, physical accesses return the value from [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).PRIbits.

If EL3 is not implemented, physical accesses return the value from this field.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bit [7]

Reserved, **RES0**.

#### PMHE, bit [6]

Priority Mask Hint Enable. Controls whether the priority mask register is used as a hint for interrupt distribution:

| PMHE | Meaning |
| --- | --- |
| 0b0 | Disables use of [ICC_PMR_EL1](AArch64-icc_pmr_el1.md) as a hint for interrupt distribution. |
| 0b1 | Enables use of [ICC_PMR_EL1](AArch64-icc_pmr_el1.md) as a hint for interrupt distribution. |

If EL3 is implemented, this bit is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).PMHE. Whether this bit can be written as part of an access to this register depends on the value of [GICD_CTLR](ext-gicd_ctlr.md).DS:

- If [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, this bit is read-only.
- If [GICD_CTLR](ext-gicd_ctlr.md).DS == 1, this bit is read/write.

If EL3 is not implemented, it is **IMPLEMENTATION DEFINED** whether this bit is read-only or read/write:

- If this bit is read-only, an implementation can choose to make this field RAZ/WI or RAO/WI.
- If this bit is read/write, it resets to zero.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - EL3 is implemented.
  - GICD_CTLR.DS == '0'.
- Access to this field is **RW** if all the following are true:
  - EL3 is implemented.
  - GICD_CTLR.DS == '1'.

#### Bits [5:2]

Reserved, **RES0**.

#### EOImode, bit [1]

EOI mode for the current Security state. Controls whether a write to an End of Interrupt register also deactivates the interrupt:

| EOImode | Meaning |
| --- | --- |
| 0b0 | [ICC_EOIR0_EL1](AArch64-icc_eoir0_el1.md) and [ICC_EOIR1_EL1](AArch64-icc_eoir1_el1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICC_DIR_EL1](AArch64-icc_dir_el1.md) are **UNPREDICTABLE**. |
| 0b1 | [ICC_EOIR0_EL1](AArch64-icc_eoir0_el1.md) and [ICC_EOIR1_EL1](AArch64-icc_eoir1_el1.md) provide priority drop functionality only. [ICC_DIR_EL1](AArch64-icc_dir_el1.md) provides interrupt deactivation functionality. |

The Secure [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).EOImode is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).EOImode_EL1S.

The Non-secure [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).EOImode is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).EOImode_EL1NS

#### CBPR, bit [0]

Common Binary Point Register. Controls whether the same register is used for interrupt preemption of both Group 0 and Group 1 interrupts:

| CBPR | Meaning |
| --- | --- |
| 0b0 | [ICC_BPR0_EL1](AArch64-icc_bpr0_el1.md) determines the preemption group for Group 0 interrupts only.<br>[ICC_BPR1_EL1](AArch64-icc_bpr1_el1.md) determines the preemption group for Group 1 interrupts. |
| 0b1 | [ICC_BPR0_EL1](AArch64-icc_bpr0_el1.md) determines the preemption group for both Group 0 and Group 1 interrupts. |

If EL3 is implemented:

- This bit is an alias of [ICC_CTLR_EL3](AArch64-icc_ctlr_el3.md).CBPR_EL1{S,NS} where S or NS corresponds to the current Security state.
- If [GICD_CTLR](ext-gicd_ctlr.md).DS == 0, this bit is read-only.
- If [GICD_CTLR](ext-gicd_ctlr.md).DS == 1, this bit is read/write.

If EL3 is not implemented, this bit is read/write.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is **RO** if all the following are true:
  - EL3 is implemented.
  - GICD_CTLR.DS == '0'.
- Access to this field is **RW** if all the following are true:
  - EL3 is implemented.
  - GICD_CTLR.DS == '1'.
- When EL3 is not implemented, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_CTLR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1100, op2 = 0b100)`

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
        X{64}(t) = ICV_CTLR_EL1();
    elsif EL2Enabled() && HCR_EL2().IMO == '1' then
        X{64}(t) = ICV_CTLR_EL1();
    elsif HaveEL(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            X{64}(t) = ICC_CTLR_EL1_S();
        else
            X{64}(t) = ICC_CTLR_EL1_NS();
        end;
    else
        X{64}(t) = ICC_CTLR_EL1();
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
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            X{64}(t) = ICC_CTLR_EL1_S();
        else
            X{64}(t) = ICC_CTLR_EL1_NS();
        end;
    else
        X{64}(t) = ICC_CTLR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        if EffectiveSCR_EL3_NS() == '0' then
            X{64}(t) = ICC_CTLR_EL1_S();
        else
            X{64}(t) = ICC_CTLR_EL1_NS();
        end;
    end;
end;
```

```asm
MSR ICC_CTLR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1100, op2 = 0b100)`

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
        ICV_CTLR_EL1() = X{64}(t);
    elsif EL2Enabled() && HCR_EL2().IMO == '1' then
        ICV_CTLR_EL1() = X{64}(t);
    elsif HaveEL(EL3) && SCR_EL3().[IRQ,FIQ] == '11' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            ICC_CTLR_EL1_S() = X{64}(t);
        else
            ICC_CTLR_EL1_NS() = X{64}(t);
        end;
    else
        ICC_CTLR_EL1() = X{64}(t);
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
    elsif HaveEL(EL3) then
        if EffectiveSCR_EL3_NS() == '0' then
            ICC_CTLR_EL1_S() = X{64}(t);
        else
            ICC_CTLR_EL1_NS() = X{64}(t);
        end;
    else
        ICC_CTLR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_GCIE_LEGACY) then
        Undefined();
    elsif ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        if EffectiveSCR_EL3_NS() == '0' then
            ICC_CTLR_EL1_S() = X{64}(t);
        else
            ICC_CTLR_EL1_NS() = X{64}(t);
        end;
    end;
end;
```
