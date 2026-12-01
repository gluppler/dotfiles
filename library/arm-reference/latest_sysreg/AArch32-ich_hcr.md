# ICH_HCR — Interrupt Controller Hyp Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ich_hcr.html)

Controls the environment for VMs.

### Configuration

AArch32 System register ICH_HCR bits [31:0] are architecturally mapped to AArch64 System register [ICH_HCR_EL2[31:0]](AArch64-ich_hcr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented, GICv3 is implemented, and (EL2 is implemented or EL3 is implemented). Otherwise, direct accesses to ICH_HCR are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_HCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:27]` | EOIcount |
| `[26:15]` | RES0 |
| `[14]` | TDIR |
| `[13]` | TSEI |
| `[12]` | TALL1 |
| `[11]` | TALL0 |
| `[10]` | TC |
| `[9]` | RES0 |
| `[8]` | vSGIEOICount |
| `[7]` | VGrp1DIE |
| `[6]` | VGrp1EIE |
| `[5]` | VGrp0DIE |
| `[4]` | VGrp0EIE |
| `[3]` | NPIE |
| `[2]` | LRENPIE |
| `[1]` | UIE |
| `[0]` | En |

#### EOIcount, bits [31:27]

This field is incremented whenever a successful write to a virtual EOIR or DIR register would have resulted in a virtual interrupt deactivation. That is either:

- A virtual write to EOIR with a valid interrupt identifier that is not in the LPI range (that is < 8192) when EOI mode is zero and no List Register was found.
- A virtual write to DIR with a valid interrupt identifier that is not in the LPI range (that is < 8192) when EOI mode is one and no List Register was found.

This allows software to manage more active interrupts than there are implemented List Registers.

It is **CONSTRAINED UNPREDICTABLE** whether a virtual write to EOIR that does not clear a bit in the Active Priorities registers ([ICH_AP0R\<n\>](AArch32-ich_ap0rn.md)/[ICH_AP1R\<n\>](AArch32-ich_ap1rn.md)) increments EOIcount. Permitted behaviors are:

- Increment EOIcount.
- Leave EOIcount unchanged.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'00000'`.

#### Bits [26:15]

Reserved, **RES0**.

#### TDIR, bit [14] when FEAT_GICv3_TDIR is implemented

Trap Non-secure EL1 writes to [ICC_DIR](AArch32-icc_dir.md) and [ICV_DIR](AArch32-icv_dir.md).

| TDIR | Meaning |
| --- | --- |
| 0b0 | Non-secure EL1 writes of [ICC_DIR](AArch32-icc_dir.md) and [ICV_DIR](AArch32-icv_dir.md) are not trapped to EL2, unless trapped by other mechanisms. |
| 0b1 | Non-secure EL1 writes of [ICV_DIR](AArch32-icv_dir.md) are trapped to EL2. It is **IMPLEMENTATION DEFINED** whether Non-secure writes of [ICC_DIR](AArch32-icc_dir.md) are trapped. Not trapping [ICC_DIR](AArch32-icc_dir.md) writes is DEPRECATED. |

Arm deprecates not including this trap bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### TSEI, bit [13]

Trap all locally generated SEIs. This bit allows the hypervisor to intercept locally generated SEIs that would otherwise be taken at Non-secure EL1.

| TSEI | Meaning |
| --- | --- |
| 0b0 | Locally generated SEIs do not cause a trap to EL2. |
| 0b1 | Locally generated SEIs trap to EL2. |

If [ICH_VTR](AArch32-ich_vtr.md).SEIS is 0, this bit is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### TALL1, bit [12]

Trap all Non-secure EL1 accesses to ICC_* and ICV_* System registers for Group 1 interrupts to EL2.

| TALL1 | Meaning |
| --- | --- |
| 0b0 | Non-secure EL1 accesses to ICC_* and ICV_* registers for Group 1 interrupts proceed as normal. |
| 0b1 | Non-secure EL1 accesses to ICC_* and ICV_* registers for Group 1 interrupts trap to EL2. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### TALL0, bit [11]

Trap all Non-secure EL1 accesses to ICC_* and ICV_* System registers for Group 0 interrupts to EL2.

| TALL0 | Meaning |
| --- | --- |
| 0b0 | Non-secure EL1 accesses to ICC_* and ICV_* registers for Group 0 interrupts proceed as normal. |
| 0b1 | Non-secure EL1 accesses to ICC_* and ICV_* registers for Group 0 interrupts trap to EL2. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### TC, bit [10]

Trap all Non-secure EL1 accesses to System registers that are common to Group 0 and Group 1 to EL2.

| TC | Meaning |
| --- | --- |
| 0b0 | Non-secure EL1 accesses to common registers proceed as normal. |
| 0b1 | Non-secure EL1 accesses to common registers trap to EL2. |

This affects accesses to [ICC_SGI0R](AArch32-icc_sgi0r.md), [ICC_SGI1R](AArch32-icc_sgi1r.md), [ICC_ASGI1R](AArch32-icc_asgi1r.md), [ICC_CTLR](AArch32-icc_ctlr.md), [ICC_DIR](AArch32-icc_dir.md), [ICC_PMR](AArch32-icc_pmr.md), [ICC_RPR](AArch32-icc_rpr.md), [ICV_CTLR](AArch32-icv_ctlr.md), [ICV_DIR](AArch32-icv_dir.md), [ICV_PMR](AArch32-icv_pmr.md), and [ICV_RPR](AArch32-icv_rpr.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Bit [9]

Reserved, **RES0**.

#### vSGIEOICount, bit [8] when GICv4.1 is implemented

Controls whether deactivation of virtual SGIs can increment ICH_HCR_EL2.EOIcount

| vSGIEOICount | Meaning |
| --- | --- |
| 0b0 | Deactivation of virtual SGIs can increment ICH_HCR.EOIcount. |
| 0b1 | Deactivation of virtual SGIs does not increment ICH_HCR.EOIcount. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### VGrp1DIE, bit [7]

VM Group 1 Disabled Interrupt Enable. Enables the signaling of a maintenance interrupt while signaling of Group 1 interrupts from the virtual CPU interface to the connected vPE is disabled:

| VGrp1DIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt signaled when [ICH_VMCR](AArch32-ich_vmcr.md).VENG1 is 0. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp1EIE, bit [6]

VM Group 1 Enabled Interrupt Enable. Enables the signaling of a maintenance interrupt while signaling of Group 1 interrupts from the virtual CPU interface to the connected vPE is enabled:

| VGrp1EIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt signaled when [ICH_VMCR](AArch32-ich_vmcr.md).VENG1 is 1. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp0DIE, bit [5]

VM Group 0 Disabled Interrupt Enable. Enables the signaling of a maintenance interrupt while signaling of Group 0 interrupts from the virtual CPU interface to the connected vPE is disabled:

| VGrp0DIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt signaled when [ICH_VMCR](AArch32-ich_vmcr.md).VENG0 is 0. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp0EIE, bit [4]

VM Group 0 Enabled Interrupt Enable. Enables the signaling of a maintenance interrupt while signaling of Group 0 interrupts from the virtual CPU interface to the connected vPE is enabled:

| VGrp0EIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt signaled when [ICH_VMCR](AArch32-ich_vmcr.md).VENG0 is 1. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### NPIE, bit [3]

No Pending Interrupt Enable. Enables the signaling of a maintenance interrupt when there are no List registers with the State field set to `0b01` (pending):

| NPIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt signaled while the List registers contain no interrupts in the pending state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### LRENPIE, bit [2]

List Register Entry Not Present Interrupt Enable. Enables the signaling of a maintenance interrupt while the virtual CPU interface does not have a corresponding valid List register entry for an EOI request:

| LRENPIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt is asserted while the EOIcount field is not 0. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### UIE, bit [1]

Underflow Interrupt Enable. Enables the signaling of a maintenance interrupt when the List registers are empty, or hold only one valid entry:

| UIE | Meaning |
| --- | --- |
| 0b0 | Maintenance interrupt disabled. |
| 0b1 | Maintenance interrupt is asserted if none, or only one, of the List register entries is marked as a valid interrupt. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### En, bit [0]

Enable. Global enable bit for the virtual CPU interface:

| En | Meaning |
| --- | --- |
| 0b0 | Virtual CPU interface operation disabled. |
| 0b1 | Virtual CPU interface operation enabled. |

When this field is set to 0:

- The virtual CPU interface does not signal any maintenance interrupts.
- The virtual CPU interface does not signal any virtual interrupts.
- A read of [ICV_IAR0](AArch32-icv_iar0.md), [ICV_IAR1](AArch32-icv_iar1.md), [GICV_IAR](ext-gicv_iar.md) or [GICV_AIAR](ext-gicv_aiar.md) returns a spurious interrupt ID.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b1011, opc2 = 0b000)`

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
        R(t) = ICH_HCR();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif ICC_MSRE().SRE == '0' then
        Undefined();
    else
        R(t) = ICH_HCR();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b1011, opc2 = 0b000)`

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
        ICH_HCR() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif ICC_MSRE().SRE == '0' then
        Undefined();
    else
        ICH_HCR() = R(t);
    end;
end;
```
