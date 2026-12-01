# ICC_CTLR_EL3 — Interrupt Controller Control Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_ctlr_el3.html)

Controls aspects of the behavior of the GIC CPU interface and provides information about the features implemented.

### Configuration

AArch64 System register ICC_CTLR_EL3 bits [19, 15:8, 6] are architecturally mapped to AArch64 System register [ICC_CTLR_EL1[19, 15:8, 6]](AArch64-icc_ctlr_el1.md) (ICC_CTLR_EL1_S) when EL3 is implemented.

AArch64 System register ICC_CTLR_EL3 bits [19, 15:8, 6] are architecturally mapped to AArch64 System register [ICC_CTLR_EL1[19, 15:8, 6]](AArch64-icc_ctlr_el1.md) (ICC_CTLR_EL1_NS) when EL3 is implemented.

AArch64 System register ICC_CTLR_EL3 bit [3] is architecturally mapped to AArch64 System register [ICC_CTLR_EL1[1]](AArch64-icc_ctlr_el1.md) (ICC_CTLR_EL1_S) when EL3 is implemented.

AArch64 System register ICC_CTLR_EL3 bit [4] is architecturally mapped to AArch64 System register [ICC_CTLR_EL1[1]](AArch64-icc_ctlr_el1.md) (ICC_CTLR_EL1_NS) when EL3 is implemented.

AArch64 System register ICC_CTLR_EL3 bit [0] is architecturally mapped to AArch64 System register [ICC_CTLR_EL1[0]](AArch64-icc_ctlr_el1.md) (ICC_CTLR_EL1_S) when EL3 is implemented.

AArch64 System register ICC_CTLR_EL3 bit [1] is architecturally mapped to AArch64 System register [ICC_CTLR_EL1[0]](AArch64-icc_ctlr_el1.md) (ICC_CTLR_EL1_NS) when EL3 is implemented.

This register is present only when GICv3 is implemented, EL3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_CTLR_EL3 are **UNDEFINED**.

### Attributes

ICC_CTLR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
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

#### Bits [63:20]

Reserved, **RES0**.

#### ExtRange, bit [19]

Extended INTID range.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ExtRange | Meaning |
| --- | --- |
| 0b0 | CPU interface does not support INTIDs in the range 1024..8191.<br>• Behavior is **UNPREDICTABLE** if the IRI delivers an interrupt in the range 1024 to 8191 to the CPU interface.<br>Arm strongly recommends that the IRI is not configured to deliver interrupts in this range to a PE that does not support them. |
| 0b1 | CPU interface supports INTIDs in the range 1024..8191<br>• All INTIDs in the range 1024..8191 are treated as requiring deactivation. |

Access to this field is **RO**.

#### RSS, bit [18]

Range Selector Support.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RSS | Meaning |
| --- | --- |
| 0b0 | Targeted SGIs with affinity level 0 values of 0-15 are supported. |
| 0b1 | Targeted SGIs with affinity level 0 values of 0-255 are supported. |

Access to this field is **RO**.

#### nDS, bit [17]

Disable Security not supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| nDS | Meaning |
| --- | --- |
| 0b0 | The CPU interface logic supports disabling of security. |
| 0b1 | The CPU interface logic does not support disabling of security, and requires that security is not disabled. |

When a PE implements FEAT_RME and FEAT_SEL2, this field is RAO/WI.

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

If EL3 is present, [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).A3V is an alias of ICC_CTLR_EL3.A3V

Access to this field is **RO**.

#### SEIS, bit [14]

SEI Support. Indicates whether the CPU interface supports generation of SEIs:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SEIS | Meaning |
| --- | --- |
| 0b0 | The CPU interface logic does not support generation of SEIs. |
| 0b1 | The CPU interface logic supports generation of SEIs. |

If EL3 is present, [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).SEIS is an alias of ICC_CTLR_EL3.SEIS

Access to this field is **RO**.

#### IDbits, bits [13:11]

Identifier bits. Indicates the number of physical interrupt identifier bits supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IDbits | Meaning |
| --- | --- |
| 0b000 | 16 bits. |
| 0b001 | 24 bits. |

All other values are reserved.

If EL3 is present, [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).IDbits is an alias of ICC_CTLR_EL3.IDbits

Access to this field is **RO**.

#### PRIbits, bits [10:8]

Priority bits. The number of priority bits implemented, minus one.

An implementation that supports two Security states must implement at least 32 levels of physical priority (5 priority bits).

An implementation that supports only a single Security state must implement at least 16 levels of physical priority (4 priority bits).

> This field always returns the number of priority bits implemented, regardless of the value of SCR_EL3.NS or the value of [GICD_CTLR](ext-gicd_ctlr.md).DS.

The division between group priority and subpriority is defined in the binary point registers [ICC_BPR0_EL1](AArch64-icc_bpr0_el1.md) and [ICC_BPR1_EL1](AArch64-icc_bpr1_el1.md).

This field determines the minimum value of ICC_BPR0_EL1.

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

Software must write [ICC_PMR_EL1](AArch64-icc_pmr_el1.md) to `0xFF` before clearing this field to 0.

- An implementation might choose to make this field RAO/WI if priority-based routing is always used
- An implementation might choose to make this field RAZ/WI if priority-based routing is never used

If EL3 is present, [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).PMHE is an alias of ICC_CTLR_EL3.PMHE.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### RM, bit [5]

Routing Modifier. This bit controls whether EL3 can acknowledge, or observe as the Highest Priority Pending Interrupt, Secure Group 0 and Non-secure Group 1 interrupts.

| RM | Meaning |
| --- | --- |
| 0b0 | Secure Group 0 and Non-secure Group 1 interrupts can be acknowledged and observed as the highest priority interrupt at EL3. |
| 0b1 | Secure Group 0 and Non-secure Group 1 interrupts cannot be acknowledged and observed as the highest priority interrupt at EL3.<br>Secure Group 0 interrupts return a special INTID value of 1020. This affects accesses to [ICC_IAR0_EL1](AArch64-icc_iar0_el1.md) and [ICC_HPPIR0_EL1](AArch64-icc_hppir0_el1.md).<br>Non-secure Group 1 interrupts return a special INTID value of 1021. This affects accesses to [ICC_IAR1_EL1](AArch64-icc_iar1_el1.md) and [ICC_HPPIR1_EL1](AArch64-icc_hppir1_el1.md). |

> The Routing Modifier bit is supported in AArch64 only. In systems without EL3 the behavior is as if the value is 0. Software must ensure this bit is 0 when the Secure copy of [ICC_SRE_EL1](AArch64-icc_sre_el1.md).SRE is 1, otherwise system behavior is **UNPREDICTABLE**. In systems without EL3 or where the Secure copy of [ICC_SRE_EL1](AArch64-icc_sre_el1.md).SRE is RAO/WI, this bit is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EOImode_EL1NS, bit [4]

EOI mode for interrupts handled at Non-secure EL1 and EL2. Controls whether a write to an End of Interrupt register also deactivates the interrupt.

| EOImode_EL1NS | Meaning |
| --- | --- |
| 0b0 | [ICC_EOIR0_EL1](AArch64-icc_eoir0_el1.md) and [ICC_EOIR1_EL1](AArch64-icc_eoir1_el1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICC_DIR_EL1](AArch64-icc_dir_el1.md) are **UNPREDICTABLE**. |
| 0b1 | [ICC_EOIR0_EL1](AArch64-icc_eoir0_el1.md) and [ICC_EOIR1_EL1](AArch64-icc_eoir1_el1.md) provide priority drop functionality only. [ICC_DIR_EL1](AArch64-icc_dir_el1.md) provides interrupt deactivation functionality. |

If EL3 is present, [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md)(NS).EOImode is an alias of ICC_CTLR_EL3.EOImode_EL1NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EOImode_EL1S, bit [3]

EOI mode for interrupts handled at Secure EL1 and EL2. Controls whether a write to an End of Interrupt register also deactivates the interrupt.

| EOImode_EL1S | Meaning |
| --- | --- |
| 0b0 | [ICC_EOIR0_EL1](AArch64-icc_eoir0_el1.md) and [ICC_EOIR1_EL1](AArch64-icc_eoir1_el1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICC_DIR_EL1](AArch64-icc_dir_el1.md) are **UNPREDICTABLE**. |
| 0b1 | [ICC_EOIR0_EL1](AArch64-icc_eoir0_el1.md) and [ICC_EOIR1_EL1](AArch64-icc_eoir1_el1.md) provide priority drop functionality only. [ICC_DIR_EL1](AArch64-icc_dir_el1.md) provides interrupt deactivation functionality. |

If EL3 is present, [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md)(S).EOImode is an alias of ICC_CTLR_EL3.EOImode_EL1S.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EOImode_EL3, bit [2]

EOI mode for interrupts handled at EL3. Controls whether a write to an End of Interrupt register also deactivates the interrupt.

| EOImode_EL3 | Meaning |
| --- | --- |
| 0b0 | [ICC_EOIR0_EL1](AArch64-icc_eoir0_el1.md) and [ICC_EOIR1_EL1](AArch64-icc_eoir1_el1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICC_DIR_EL1](AArch64-icc_dir_el1.md) are **UNPREDICTABLE**. |
| 0b1 | [ICC_EOIR0_EL1](AArch64-icc_eoir0_el1.md) and [ICC_EOIR1_EL1](AArch64-icc_eoir1_el1.md) provide priority drop functionality only. [ICC_DIR_EL1](AArch64-icc_dir_el1.md) provides interrupt deactivation functionality. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### CBPR_EL1NS, bit [1]

Common Binary Point Register, EL1 Non-secure. Controls whether the same register is used for interrupt preemption of both Group 0 and Group 1 Non-secure interrupts at EL1 and EL2.

| CBPR_EL1NS | Meaning |
| --- | --- |
| 0b0 | [ICC_BPR0_EL1](AArch64-icc_bpr0_el1.md) determines the preemption group for Group 0 interrupts only.<br>[ICC_BPR1_EL1](AArch64-icc_bpr1_el1.md) determines the preemption group for Non-secure Group 1 interrupts. |
| 0b1 | [ICC_BPR0_EL1](AArch64-icc_bpr0_el1.md) determines the preemption group for Group 0 interrupts and Non-secure Group 1 interrupts. Non-secure accesses to [GICC_BPR](ext-gicc_bpr.md) and [ICC_BPR1_EL1](AArch64-icc_bpr1_el1.md) access the state of [ICC_BPR0_EL1](AArch64-icc_bpr0_el1.md). |

If EL3 is present, [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md)(NS).CBPR is an alias of ICC_CTLR_EL3.CBPR_EL1NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### CBPR_EL1S, bit [0]

Common Binary Point Register, EL1 Secure. Controls whether the same register is used for interrupt preemption of both Group 0 and Group 1 Secure interrupts at EL1 and EL2.

| CBPR_EL1S | Meaning |
| --- | --- |
| 0b0 | [ICC_BPR0_EL1](AArch64-icc_bpr0_el1.md) determines the preemption group for Group 0 interrupts only.<br>[ICC_BPR1_EL1](AArch64-icc_bpr1_el1.md) determines the preemption group for Secure Group 1 interrupts. |
| 0b1 | [ICC_BPR0_EL1](AArch64-icc_bpr0_el1.md) determines the preemption group for Group 0 interrupts and Secure Group 1 interrupts. Secure EL1 and Secure EL2 accesses to [ICC_BPR1_EL1](AArch64-icc_bpr1_el1.md) access the state of [ICC_BPR0_EL1](AArch64-icc_bpr0_el1.md). |

If EL3 is present, [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md)(S).CBPR is an alias of ICC_CTLR_EL3.CBPR_EL1S.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_CTLR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1100, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_GICv3) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = ICC_CTLR_EL3();
    end;
end;
```

```asm
MSR ICC_CTLR_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1100, op2 = 0b100)`

```asl
if !(IsFeatureImplemented(FEAT_GICv3) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        ICC_CTLR_EL3() = X{64}(t);
    end;
end;
```
