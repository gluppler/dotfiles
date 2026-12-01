# ICV_CTLR_EL1 — Interrupt Controller Virtual Control Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icv_ctlr_el1.html)

Controls aspects of the behavior of the GIC virtual CPU interface and provides information about the features implemented.

### Configuration

AArch64 System register ICV_CTLR_EL1 bits [10:8] are architecturally mapped to AArch64 System register [ICH_VTR_EL2[31:29]](AArch64-ich_vtr_el2.md) when EL2 is implemented.

AArch64 System register ICV_CTLR_EL1 bits [13:11] are architecturally mapped to AArch64 System register [ICH_VTR_EL2[25:23]](AArch64-ich_vtr_el2.md) when EL2 is implemented.

AArch64 System register ICV_CTLR_EL1 bit [14] is architecturally mapped to AArch64 System register [ICH_VTR_EL2[22]](AArch64-ich_vtr_el2.md) when EL2 is implemented.

AArch64 System register ICV_CTLR_EL1 bit [15] is architecturally mapped to AArch64 System register [ICH_VTR_EL2[21]](AArch64-ich_vtr_el2.md) when EL2 is implemented.

AArch64 System register ICV_CTLR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ICV_CTLR[31:0]](AArch32-icv_ctlr.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented), EL2 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to ICV_CTLR_EL1 are **UNDEFINED**.

### Attributes

ICV_CTLR_EL1 is a 64-bit register.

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
| `[7:2]` | RES0 |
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

ICV_CTLR_EL1.ExtRange is an alias of [ICC_CTLR_EL1](AArch64-icc_ctlr_el1.md).ExtRange.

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

SEI Support. Indicates whether the virtual CPU interface supports local generation of SEIs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SEIS | Meaning |
| --- | --- |
| 0b0 | The virtual CPU interface logic does not support local generation of SEIs. |
| 0b1 | The virtual CPU interface logic supports local generation of SEIs. |

Access to this field is **RO**.

#### IDbits, bits [13:11]

Identifier bits. Indicates the number of virtual interrupt identifier bits supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IDbits | Meaning |
| --- | --- |
| 0b000 | 16 bits. |
| 0b001 | 24 bits. |

All other values are reserved.

Access to this field is **RO**.

#### PRIbits, bits [10:8]

Indicates the number of virtual priority bits implemented.

An implementation must implement at least 32 levels of virtual priority (5 priority bits).

The division between group priority and subpriority is defined in the binary point registers [ICV_BPR0_EL1](AArch64-icv_bpr0_el1.md) and [ICV_BPR1_EL1](AArch64-icv_bpr1_el1.md).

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
| 0b0 | [ICV_EOIR0_EL1](AArch64-icv_eoir0_el1.md) and [ICV_EOIR1_EL1](AArch64-icv_eoir1_el1.md) provide both priority drop and interrupt deactivation functionality. Accesses to [ICV_DIR_EL1](AArch64-icv_dir_el1.md) are **UNPREDICTABLE**. |
| 0b1 | [ICV_EOIR0_EL1](AArch64-icv_eoir0_el1.md) and [ICV_EOIR1_EL1](AArch64-icv_eoir1_el1.md) provide priority drop functionality only. [ICV_DIR_EL1](AArch64-icv_dir_el1.md) provides interrupt deactivation functionality. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### CBPR, bit [0]

Common Binary Point Register. Controls whether the same register is used for interrupt preemption of both virtual Group 0 and virtual Group 1 interrupts:

| CBPR | Meaning |
| --- | --- |
| 0b0 | [ICV_BPR1_EL1](AArch64-icv_bpr1_el1.md) determines the preemption group for virtual Group 1 interrupts. |
| 0b1 | Non-secure reads of [ICV_BPR1_EL1](AArch64-icv_bpr1_el1.md) return [ICV_BPR0_EL1](AArch64-icv_bpr0_el1.md) plus one, saturated to `0b111`. Non-secure writes to [ICV_BPR1_EL1](AArch64-icv_bpr1_el1.md) are ignored.<br>Secure reads of [ICV_BPR1_EL1](AArch64-icv_bpr1_el1.md) return [ICV_BPR0_EL1](AArch64-icv_bpr0_el1.md). Secure writes of [ICV_BPR1_EL1](AArch64-icv_bpr1_el1.md) modify [ICV_BPR0_EL1](AArch64-icv_bpr0_el1.md). |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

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
