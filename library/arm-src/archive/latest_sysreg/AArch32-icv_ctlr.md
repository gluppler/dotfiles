# ICV_CTLR — Interrupt Controller Virtual Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-icv_ctlr.html)

Controls aspects of the behavior of the GIC virtual CPU interface and provides information about the features implemented.

### Configuration

AArch32 System register ICV_CTLR bits [31:0] are architecturally mapped to AArch64 System register [ICV_CTLR_EL1[31:0]](AArch64-icv_ctlr_el1.md).

This register is present only when FEAT_AA32EL1 is implemented, GICv3 is implemented, and EL2 is implemented. Otherwise, direct accesses to ICV_CTLR are **UNDEFINED**.

### Attributes

ICV_CTLR is a 32-bit register.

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
| `[7:2]` | RES0 |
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

ICV_CTLR.ExtRange is an alias of [ICC_CTLR](AArch32-icc_ctlr.md).ExtRange.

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
| 0b0 | The virtual CPU interface logic only supports zero values of Affinity 3 in SGI generation System registers. |
| 0b1 | The virtual CPU interface logic supports nonzero values of Affinity 3 in SGI generation System registers. |

Access to this field is **RO**.

#### SEIS, bit [14]

SEI Support. Indicates whether the virtual CPU interface supports local generation of SEIs:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SEIS | Meaning |
| --- | --- |
| 0b0 | The virtual CPU interface logic does not support local generation of SEIs. |
| 0b1 | The virtual CPU interface logic supports local generation of SEIs. |

Access to this field is **RO**.

#### IDbits, bits [13:11]

Identifier bits. The number of virtual interrupt identifier bits supported:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IDbits | Meaning |
| --- | --- |
| 0b000 | 16 bits. |
| 0b001 | 24 bits. |

All other values are reserved.

Access to this field is **RO**.

#### PRIbits, bits [10:8]

Priority bits. The number of virtual priority bits implemented, minus one.

An implementation must implement at least 32 levels of virtual priority (5 priority bits).

The division between group priority and subpriority is defined in the binary point registers [ICV_BPR0](AArch32-icv_bpr0.md) and [ICV_BPR1](AArch32-icv_bpr1.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PRIbits | Meaning |
| --- | --- |
| 0b100..0b110 | The number of virtual priority bits implemented, minus one. |

Access to this field is **RO**.

#### Bits [7:2]

Reserved, **RES0**.

#### EOImode, bit [1]

Virtual EOI mode. Controls whether a write to an End of Interrupt register also deactivates the virtual interrupt:

| EOImode | Meaning |
| --- | --- |
| 0b0 | [ICV_EOIR0](AArch32-icv_eoir0.md) and [ICV_EOIR1](AArch32-icv_eoir1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICV_DIR](AArch32-icv_dir.md) are **UNPREDICTABLE**. |
| 0b1 | [ICV_EOIR0](AArch32-icv_eoir0.md) and [ICV_EOIR1](AArch32-icv_eoir1.md) provide priority drop functionality only. [ICV_DIR](AArch32-icv_dir.md) provides interrupt deactivation functionality. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### CBPR, bit [0]

Common Binary Point Register. Controls whether the same register is used for interrupt preemption of both virtual Group 0 and virtual Group 1 interrupts:

| CBPR | Meaning |
| --- | --- |
| 0b0 | [ICV_BPR0](AArch32-icv_bpr0.md) determines the preemption group for virtual Group 0 interrupts only.<br>[ICV_BPR1](AArch32-icv_bpr1.md) determines the preemption group for virtual Group 1 interrupts. |
| 0b1 | Non-secure reads of [ICV_BPR1](AArch32-icv_bpr1.md) return [ICV_BPR0](AArch32-icv_bpr0.md) plus one, saturated to `0b111`. Non-secure writes to [ICV_BPR1](AArch32-icv_bpr1.md) are ignored.<br>Secure reads of [ICV_BPR1](AArch32-icv_bpr1.md) return [ICV_BPR0](AArch32-icv_bpr0.md). Secure writes of [ICV_BPR1](AArch32-icv_bpr1.md) modify [ICV_BPR0](AArch32-icv_bpr0.md). |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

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
