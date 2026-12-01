# ICC_MCTLR — Interrupt Controller Monitor Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-icc_mctlr.html)

Controls aspects of the behavior of the GIC CPU interface and provides information about the features implemented.

### Configuration

This register is present only when FEAT_AA32EL3 is implemented, GICv3 is implemented, and EL3 is implemented. Otherwise, direct accesses to ICC_MCTLR are **UNDEFINED**.

### Attributes

ICC_MCTLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:20]` | RES0 |
| `[19]` | ExtRange |
| `[18]` | RSS |
| `[17]` | nDS |
| `[16]` | RES0 |
| `[15]` | A3V |
| `[14]` | SEIS |
| `[13:11]` | IDbits |
| `[10:8]` | PRIbits |
| `[7]` | RES0 |
| `[6]` | PMHE |
| `[5]` | RM |
| `[4]` | EOImode_EL1NS |
| `[3]` | EOImode_EL1S |
| `[2]` | EOImode_EL3 |
| `[1]` | CBPR_EL1NS |
| `[0]` | CBPR_EL1S |

#### Bits [31:20]

Reserved, **RES0**.

#### ExtRange, bit [19]

Extended INTID range.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ExtRange | Meaning |
| --- | --- |
| 0b0 | CPU interface does not support INTIDs in the range 1024..8191.<br>Behavior is **UNPREDICTABLE** if the IRI delivers an interrupt in the range 1024 to 8191 to the CPU interface.<br>Arm strongly recommends that the IRI is not configured to deliver interrupts in this range to a PE that does not support them. |
| 0b1 | CPU interface supports INTIDs in the range 1024..8191<br>All INTIDs in the range 1024..8191 are treated as requiring deactivation. |

Access to this field is **RO**.

#### RSS, bit [18]

Range Selector Support. Possible values are:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RSS | Meaning |
| --- | --- |
| 0b0 | Targeted SGIs with affinity level 0 values of 0 - 15 are supported. |
| 0b1 | Targeted SGIs with affinity level 0 values of 0 - 255 are supported. |

Access to this field is **RO**.

#### nDS, bit [17]

Disable Security not supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| nDS | Meaning |
| --- | --- |
| 0b0 | The CPU interface logic supports disabling of security. |
| 0b1 | The CPU interface logic does not support disabling of security, and requires that security is not disabled. |

Access to this field is **RO**.

#### Bit [16]

Reserved, **RES0**.

#### A3V, bit [15]

Affinity 3 Valid.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| A3V | Meaning |
| --- | --- |
| 0b0 | The CPU interface logic does not support nonzero values of the Aff3 field in SGI generation System registers. |
| 0b1 | The CPU interface logic supports nonzero values of the Aff3 field in SGI generation System registers. |

If EL3 is present, [ICC_CTLR](AArch32-icc_ctlr.md).A3V is an alias of ICC_MCTLR.A3V

Access to this field is **RO**.

#### SEIS, bit [14]

SEI Support. Indicates whether the CPU interface supports generation of SEIs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SEIS | Meaning |
| --- | --- |
| 0b0 | The CPU interface logic does not support generation of SEIs. |
| 0b1 | The CPU interface logic supports generation of SEIs. |

If EL3 is present, [ICC_CTLR](AArch32-icc_ctlr.md).SEIS is an alias of ICC_MCTLR.SEIS

Access to this field is **RO**.

#### IDbits, bits [13:11]

Identifier bits. Indicates the number of physical interrupt identifier bits supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IDbits | Meaning |
| --- | --- |
| 0b000 | 16 bits. |
| 0b001 | 24 bits. |

All other values are reserved.

If EL3 is present, [ICC_CTLR](AArch32-icc_ctlr.md).IDbits is an alias of ICC_MCTLR.IDbits

Access to this field is **RO**.

#### PRIbits, bits [10:8]

Priority bits. The number of priority bits implemented, minus one.

An implementation that supports two Security states must implement at least 32 levels of physical priority (5 priority bits).

An implementation that supports only a single Security state must implement at least 16 levels of physical priority (4 priority bits).

> This field always returns the number of priority bits implemented, regardless of the value of [SCR](AArch32-scr.md).NS or the value of [GICD_CTLR](ext-gicd_ctlr.md).DS.

The division between group priority and subpriority is defined in the binary point registers [ICC_BPR0](AArch32-icc_bpr0.md) and [ICC_BPR1](AArch32-icc_bpr1.md).

This field determines the minimum value of [ICC_BPR0](AArch32-icc_bpr0.md).

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bit [7]

Reserved, **RES0**.

#### PMHE, bit [6]

Priority Mask Hint Enable.

| PMHE | Meaning |
| --- | --- |
| 0b0 | Disables use of the priority mask register as a hint for interrupt distribution. |
| 0b1 | Enables use of the priority mask register as a hint for interrupt distribution. |

Software must write [ICC_PMR](AArch32-icc_pmr.md) to `0xFF` before clearing this field to 0.

An implementation might choose to make this field RAO/WI.

If EL3 is present, [ICC_CTLR](AArch32-icc_ctlr.md).PMHE is an alias of ICC_MCTLR.PMHE.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### RM, bit [5]

SBZ.

The equivalent bit in AArch64 is the Routing Modifier bit. This feature is not supported when EL3 is using AArch32.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EOImode_EL1NS, bit [4]

EOI mode for interrupts handled at Non-secure EL1 and EL2. Controls whether a write to an End of Interrupt register also deactivates the interrupt.

| EOImode_EL1NS | Meaning |
| --- | --- |
| 0b0 | [ICC_EOIR0](AArch32-icc_eoir0.md) and [ICC_EOIR1](AArch32-icc_eoir1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICC_DIR](AArch32-icc_dir.md) are **UNPREDICTABLE**. |
| 0b1 | [ICC_EOIR0](AArch32-icc_eoir0.md) and [ICC_EOIR1](AArch32-icc_eoir1.md) provide priority drop functionality only. [ICC_DIR](AArch32-icc_dir.md) provides interrupt deactivation functionality. |

If EL3 is present, [ICC_CTLR](AArch32-icc_ctlr.md)(NS).EOImode is an alias of ICC_MCTLR.EOImode_EL1NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EOImode_EL1S, bit [3]

EOI mode for interrupts handled at Secure EL1. Controls whether a write to an End of Interrupt register also deactivates the interrupt.

| EOImode_EL1S | Meaning |
| --- | --- |
| 0b0 | [ICC_EOIR0](AArch32-icc_eoir0.md) and [ICC_EOIR1](AArch32-icc_eoir1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICC_DIR](AArch32-icc_dir.md) are **UNPREDICTABLE**. |
| 0b1 | [ICC_EOIR0](AArch32-icc_eoir0.md) and [ICC_EOIR1](AArch32-icc_eoir1.md) provide priority drop functionality only. [ICC_DIR](AArch32-icc_dir.md) provides interrupt deactivation functionality. |

If EL3 is present, [ICC_CTLR](AArch32-icc_ctlr.md)(S).EOImode is an alias of ICC_MCTLR.EOImode_EL1S.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EOImode_EL3, bit [2]

EOI mode for interrupts handled at EL3. Controls whether a write to an End of Interrupt register also deactivates the interrupt.

| EOImode_EL3 | Meaning |
| --- | --- |
| 0b0 | [ICC_EOIR0](AArch32-icc_eoir0.md) and [ICC_EOIR1](AArch32-icc_eoir1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICC_DIR](AArch32-icc_dir.md) are **UNPREDICTABLE**. |
| 0b1 | [ICC_EOIR0](AArch32-icc_eoir0.md) and [ICC_EOIR1](AArch32-icc_eoir1.md) provide priority drop functionality only. [ICC_DIR](AArch32-icc_dir.md) provides interrupt deactivation functionality. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### CBPR_EL1NS, bit [1]

Common Binary Point Register, EL1 Non-secure. Controls whether the same register is used for interrupt preemption of both Group 0 and Group 1 Non-secure interrupts at EL1 and EL2.

| CBPR_EL1NS | Meaning |
| --- | --- |
| 0b0 | [ICC_BPR0](AArch32-icc_bpr0.md) determines the preemption group for Group 0 interrupts only.<br>[ICC_BPR1](AArch32-icc_bpr1.md) determines the preemption group for Non-secure Group 1 interrupts. |
| 0b1 | [ICC_BPR0](AArch32-icc_bpr0.md) determines the preemption group for Group 0 interrupts and Non-secure Group 1 interrupts. Non-secure accesses to [GICC_BPR](ext-gicc_bpr.md) and [ICC_BPR1](AArch32-icc_bpr1.md) access the state of [ICC_BPR0](AArch32-icc_bpr0.md). |

If EL3 is present, [ICC_CTLR](AArch32-icc_ctlr.md)(NS).CBPR is an alias of ICC_MCTLR.CBPR_EL1NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### CBPR_EL1S, bit [0]

Common Binary Point Register, EL1 Secure. Controls whether the same register is used for interrupt preemption of both Group 0 and Group 1 Secure interrupts in Secure non-Monitor modes.

| CBPR_EL1S | Meaning |
| --- | --- |
| 0b0 | [ICC_BPR0](AArch32-icc_bpr0.md) determines the preemption group for Group 0 interrupts only.<br>[ICC_BPR1](AArch32-icc_bpr1.md) determines the preemption group for Secure Group 1 interrupts. |
| 0b1 | [ICC_BPR0](AArch32-icc_bpr0.md) determines the preemption group for Group 0 interrupts and Secure Group 1 interrupts. Secure EL1 accesses, or EL3 accesses when not in Monitor mode, to [ICC_BPR1](AArch32-icc_bpr1.md) access the state of [ICC_BPR0](AArch32-icc_bpr0.md). |

If EL3 is present, [ICC_CTLR](AArch32-icc_ctlr.md)(S).CBPR is an alias of ICC_MCTLR.CBPR_EL1S.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

This register is only accessible when executing in Monitor mode.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b110, CRn = 0b1100, CRm = 0b1100, opc2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL3) && IsFeatureImplemented(FEAT_GICv3) && HaveEL(EL3)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if ICC_MSRE().SRE == '0' then
        Undefined();
    else
        R(t) = ICC_MCTLR();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b110, CRn = 0b1100, CRm = 0b1100, opc2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL3) && IsFeatureImplemented(FEAT_GICv3) && HaveEL(EL3)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if ICC_MSRE().SRE == '0' then
        Undefined();
    else
        ICC_MCTLR() = R(t);
    end;
end;
```
