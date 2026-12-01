# ICH_VTR — Interrupt Controller VGIC Type Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ich_vtr.html)

Reports supported GIC virtualization features.

### Configuration

AArch32 System register ICH_VTR bits [31:0] are architecturally mapped to AArch64 System register [ICH_VTR_EL2[31:0]](AArch64-ich_vtr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented, GICv3 is implemented, and (EL2 is implemented or EL3 is implemented). Otherwise, direct accesses to ICH_VTR are **UNDEFINED**.

If EL2 is not implemented, all bits in this register are **RES0** from EL3, except for nV4, which is **RES1** from EL3.

### Attributes

ICH_VTR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:29]` | PRIbits |
| `[28:26]` | PREbits |
| `[25:23]` | IDbits |
| `[22]` | SEIS |
| `[21]` | A3V |
| `[20]` | nV4 |
| `[19]` | TDS |
| `[18:5]` | RES0 |
| `[4:0]` | ListRegs |

#### PRIbits, bits [31:29]

Priority bits. The number of virtual priority bits implemented, minus one.

An implementation must implement at least 32 levels of virtual priority (5 priority bits).

This field is an alias of [ICV_CTLR](AArch32-icv_ctlr.md).PRIbits.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PRIbits | Meaning |
| --- | --- |
| 0b100..0b110 | The number of virtual priority bits implemented, minus one. |

Access to this field is **RO**.

#### PREbits, bits [28:26]

The number of virtual preemption bits implemented, minus one.

An implementation must implement at least 32 levels of virtual preemption priority (5 preemption bits).

The value of this field must be less than or equal to the value of ICH_VTR.PRIbits.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PREbits | Meaning |
| --- | --- |
| 0b000..0b110 | The number of virtual preemption bits implemented, minus one. |

Access to this field is **RO**.

#### IDbits, bits [25:23]

The number of virtual interrupt identifier bits supported:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IDbits | Meaning |
| --- | --- |
| 0b000 | 16 bits. |
| 0b001 | 24 bits. |

All other values are reserved.

This field is an alias of [ICV_CTLR](AArch32-icv_ctlr.md).IDbits.

Access to this field is **RO**.

#### SEIS, bit [22]

SEI Support. Indicates whether the virtual CPU interface supports generation of SEIs:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SEIS | Meaning |
| --- | --- |
| 0b0 | The virtual CPU interface logic does not support generation of SEIs. |
| 0b1 | The virtual CPU interface logic supports generation of SEIs. |

This bit is an alias of [ICV_CTLR](AArch32-icv_ctlr.md).SEIS.

Access to this field is **RO**.

#### A3V, bit [21]

Affinity 3 Valid. Possible values are:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| A3V | Meaning |
| --- | --- |
| 0b0 | The virtual CPU interface logic only supports zero values of Affinity 3 in SGI generation System registers. |
| 0b1 | The virtual CPU interface logic supports nonzero values of Affinity 3 in SGI generation System registers. |

This bit is an alias of [ICV_CTLR](AArch32-icv_ctlr.md).A3V.

Access to this field is **RO**.

#### nV4, bit [20]

Direct injection of virtual interrupts not supported. Possible values are:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| nV4 | Meaning |
| --- | --- |
| 0b0 | The CPU interface logic supports direct injection of virtual interrupts. |
| 0b1 | The CPU interface logic does not support direct injection of virtual interrupts. |

In GICv3, the only permitted value is 1.

Access to this field is **RO**.

#### TDS, bit [19]

Separate trapping of Non-secure EL1 writes to [ICV_DIR](AArch32-icv_dir.md) supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TDS | Meaning |
| --- | --- |
| 0b0 | Implementation does not support [ICH_HCR](AArch32-ich_hcr.md).TDIR. |
| 0b1 | Implementation supports [ICH_HCR](AArch32-ich_hcr.md).TDIR. |

FEAT_GICv3_TDIR implements the functionality added by the value 1.

Access to this field is **RO**.

#### Bits [18:5]

Reserved, **RES0**.

#### ListRegs, bits [4:0]

The number of implemented List registers, minus one. For example, a value of `0b01111` indicates that the maximum of 16 List registers are implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ListRegs | Meaning |
| --- | --- |
| 0b00000..0b01111 | The number of List registers implemented, minus one. |

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b1011, opc2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL2) && IsFeatureImplemented(FEAT_GICv3) && (HaveEL(EL2) || HaveEL(EL3))) then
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
    if ICC_HSRE().SRE == '0' then
        Undefined();
    else
        R(t) = ICH_VTR();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif ICC_MSRE().SRE == '0' then
        Undefined();
    else
        R(t) = ICH_VTR();
    end;
end;
```
