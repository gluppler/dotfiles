# ICH_VTR_EL2 — Interrupt Controller VGIC Type Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_vtr_el2.html)

Reports supported GIC virtualization features.

### Configuration

AArch64 System register ICH_VTR_EL2 bits [31:29] are architecturally mapped to AArch64 System register [ICV_CTLR_EL1[10:8]](AArch64-icv_ctlr_el1.md) when EL2 is implemented.

AArch64 System register ICH_VTR_EL2 bits [25:23] are architecturally mapped to AArch64 System register [ICV_CTLR_EL1[13:11]](AArch64-icv_ctlr_el1.md) when EL2 is implemented.

AArch64 System register ICH_VTR_EL2 bit [22] is architecturally mapped to AArch64 System register [ICV_CTLR_EL1[14]](AArch64-icv_ctlr_el1.md) when EL2 is implemented.

AArch64 System register ICH_VTR_EL2 bit [21] is architecturally mapped to AArch64 System register [ICV_CTLR_EL1[15]](AArch64-icv_ctlr_el1.md) when EL2 is implemented.

AArch64 System register ICH_VTR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [ICH_VTR[31:0]](AArch32-ich_vtr.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented), (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_VTR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3, except for nV4, which is **RES1** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

ICH_VTR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:29]` | PRIbits |
| `[28:26]` | PREbits |
| `[25:23]` | IDbits |
| `[22]` | SEIS |
| `[21]` | A3V |
| `[20]` | nV4 |
| `[19]` | TDS |
| `[18]` | DVIM |
| `[17:5]` | RES0 |
| `[4:0]` | ListRegs |

#### Bits [63:32]

Reserved, **RES0**.

#### PRIbits, bits [31:29]

Priority bits. Indicates the number of virtual priority bits implemented, minus one.

An implementation must implement at least 32 levels of virtual priority (5 priority bits).

This field is an alias of [ICV_CTLR_EL1](AArch64-icv_ctlr_el1.md).PRIbits.

If FEAT_GCIE_LEGACY is implemented, this field returns 4 (5 bits of priority).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PRIbits | Meaning |
| --- | --- |
| 0b100..0b110 | The number of virtual priority bits implemented, minus one. |

Access to this field is **RO**.

#### PREbits, bits [28:26]

Preemption bits. Indicates the number of virtual preemption bits implemented, minus one.

An implementation must implement at least 32 levels of virtual preemption priority (5 preemption bits).

The value of this field must be less than or equal to the value of ICH_VTR_EL2.PRIbits.

This field determines the minimum value of [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VBPR0.

If FEAT_GCIE_LEGACY is implemented, this field returns 4 (5 bits of preemption).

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

This field is an alias of [ICV_CTLR_EL1](AArch64-icv_ctlr_el1.md).IDbits.

Access to this field is **RO**.

#### SEIS, bit [22] when FEAT_GCIE_LEGACY is implemented

SEI Support. The virtual CPU interface does not support generation of SEIs.

Reads as `0b0`.

Access to this field is **RO**.

#### Otherwise

SEI Support. Indicates whether the virtual CPU interface supports generation of SEIs:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SEIS | Meaning |
| --- | --- |
| 0b0 | The virtual CPU interface logic does not support generation of SEIs. |
| 0b1 | The virtual CPU interface logic supports generation of SEIs. |

This bit is an alias of [ICV_CTLR_EL1](AArch64-icv_ctlr_el1.md).SEIS.

Access to this field is **RO**.

#### A3V, bit [21]

Affinity 3 Valid.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| A3V | Meaning |
| --- | --- |
| 0b0 | The virtual CPU interface logic only supports zero values of Affinity 3 in SGI generation System registers. |
| 0b1 | The virtual CPU interface logic supports nonzero values of Affinity 3 in SGI generation System registers. |

This bit is an alias of [ICV_CTLR_EL1](AArch64-icv_ctlr_el1.md).A3V.

Access to this field is **RO**.

#### nV4, bit [20] when FEAT_GCIE_LEGACY is implemented

Direct injection of legacy virtual CPU interface interrupts not supported.

Reads as `0b1`.

Access to this field is **RO**.

#### Otherwise

Direct injection of virtual interrupts not supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| nV4 | Meaning |
| --- | --- |
| 0b0 | The CPU interface logic supports direct injection of virtual interrupts. |
| 0b1 | The CPU interface logic does not support direct injection of virtual interrupts. |

If GICv4 is implemented, the only permitted value is 0, otherwise the only permitted value is 1.

Access to this field is **RO**.

#### TDS, bit [19] when FEAT_GICv3_TDIR is implemented

Separate trapping of EL1 writes to [ICV_DIR_EL1](AArch64-icv_dir_el1.md) supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TDS | Meaning |
| --- | --- |
| 0b0 | Implementation does not support [ICH_HCR_EL2](AArch64-ich_hcr_el2.md).TDIR. |
| 0b1 | Implementation supports [ICH_HCR_EL2](AArch64-ich_hcr_el2.md).TDIR. |

FEAT_GICv3_TDIR implements the functionality added by the value 1.

Access to this field is **RO**.

#### when FEAT_GCIE_LEGACY is implemented

Separate trapping of EL1 writes to [ICV_DIR_EL1](AArch64-icv_dir_el1.md) supported.

Implementation supports [ICH_HCR_EL2](AArch64-ich_hcr_el2.md).TDIR.

Reads as `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### DVIM, bit [18] when FEAT_GCIE_LEGACY is implemented

Masking of directly-injected virtual interrupts not supported.

Reads as `0b0`.

Access to this field is **RO**.

#### Otherwise

Masking of directly-injected virtual interrupts.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DVIM | Meaning |
| --- | --- |
| 0b0 | Masking of Directly-injected Virtual Interrupts not supported. |
| 0b1 | Masking of Directly-injected Virtual Interrupts is supported. |

When a PE implements the Realm Management Extension, this field is RAO/WI.

Access to this field is **RO**.

#### Bits [17:5]

Reserved, **RES0**.

#### ListRegs, bits [4:0]

List Registers. Indicates the number of List registers implemented, minus one.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ListRegs | Meaning |
| --- | --- |
| 0b00000..0b01111 | The number of List registers implemented, minus one. |

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_VTR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1011, op2 = 0b001)`

```asl
if !((IsFeatureImplemented(FEAT_GICv3) || IsFeatureImplemented(FEAT_GCIE_LEGACY)) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} && (IsFeatureImplemented(FEAT_GICv3) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ICC_SRE_EL2().SRE == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = ICH_VTR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = ICH_VTR_EL2();
    end;
end;
```
