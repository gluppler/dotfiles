# ICH_MISR_EL2 — Interrupt Controller Maintenance Interrupt State Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_misr_el2.html)

Indicates which maintenance interrupts are asserted.

### Configuration

AArch64 System register ICH_MISR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [ICH_MISR[31:0]](AArch32-ich_misr.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented), (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_MISR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_MISR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:8]` | RES0 |
| `[7]` | VGrp1D |
| `[6]` | VGrp1E |
| `[5]` | VGrp0D |
| `[4]` | VGrp0E |
| `[3]` | NP |
| `[2]` | LRENP |
| `[1]` | U |
| `[0]` | EOI |

#### Bits [63:8]

Reserved, **RES0**.

#### VGrp1D, bit [7]

vPE Group 1 Disabled.

| VGrp1D | Meaning |
| --- | --- |
| 0b0 | vPE Group 1 Disabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 1 Disabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR_EL2](AArch64-ich_hcr_el2.md).VGrp1DIE==1 and [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VENG1==is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp1E, bit [6]

vPE Group 1 Enabled.

| VGrp1E | Meaning |
| --- | --- |
| 0b0 | vPE Group 1 Enabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 1 Enabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR_EL2](AArch64-ich_hcr_el2.md).VGrp1EIE==1 and [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VENG1==is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp0D, bit [5]

vPE Group 0 Disabled.

| VGrp0D | Meaning |
| --- | --- |
| 0b0 | vPE Group 0 Disabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 0 Disabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR_EL2](AArch64-ich_hcr_el2.md).VGrp0DIE==1 and [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VENG0==0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp0E, bit [4]

vPE Group 0 Enabled.

| VGrp0E | Meaning |
| --- | --- |
| 0b0 | vPE Group 0 Enabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 0 Enabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR_EL2](AArch64-ich_hcr_el2.md).VGrp0EIE==1 and [ICH_VMCR_EL2](AArch64-ich_vmcr_el2.md).VENG0==1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### NP, bit [3]

No Pending.

| NP | Meaning |
| --- | --- |
| 0b0 | No Pending maintenance interrupt not asserted. |
| 0b1 | No Pending maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR_EL2](AArch64-ich_hcr_el2.md).NPIE==1 and no List register is in pending state.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### LRENP, bit [2]

List Register Entry Not Present.

| LRENP | Meaning |
| --- | --- |
| 0b0 | List Register Entry Not Present maintenance interrupt not asserted. |
| 0b1 | List Register Entry Not Present maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR_EL2](AArch64-ich_hcr_el2.md).LRENPIE==1 and [ICH_HCR_EL2](AArch64-ich_hcr_el2.md).EOIcount is nonzero.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### U, bit [1]

Underflow.

| U | Meaning |
| --- | --- |
| 0b0 | Underflow maintenance interrupt not asserted. |
| 0b1 | Underflow maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR_EL2](AArch64-ich_hcr_el2.md).UIE==1 and zero or one of the List register entries are marked as a valid interrupt, that is, if the corresponding [ICH_LR\<n\>_EL2](AArch64-ich_lrn_el2.md).State bits do not equal `0x0`.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### EOI, bit [0]

End Of Interrupt.

| EOI | Meaning |
| --- | --- |
| 0b0 | End Of Interrupt maintenance interrupt not asserted. |
| 0b1 | End Of Interrupt maintenance interrupt asserted. |

This maintenance interrupt is asserted when at least one bit in [ICH_EISR_EL2](AArch64-ich_eisr_el2.md) is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Additional information

The U and NP bits do not include the status of any pending/active 'VSet (IRI)' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069) packets because these bits control generation of interrupts that allow software management of the contents of the List Registers (which are not affected by 'VSet (IRI)' packets).

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_MISR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1011, op2 = 0b010)`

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
        X{64}(t) = ICH_MISR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = ICH_MISR_EL2();
    end;
end;
```
