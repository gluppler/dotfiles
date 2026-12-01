# ICH_MISR — Interrupt Controller Maintenance Interrupt State Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ich_misr.html)

Indicates which maintenance interrupts are asserted.

### Configuration

AArch32 System register ICH_MISR bits [31:0] are architecturally mapped to AArch64 System register [ICH_MISR_EL2[31:0]](AArch64-ich_misr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented, GICv3 is implemented, and (EL2 is implemented or EL3 is implemented). Otherwise, direct accesses to ICH_MISR are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_MISR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7]` | VGrp1D |
| `[6]` | VGrp1E |
| `[5]` | VGrp0D |
| `[4]` | VGrp0E |
| `[3]` | NP |
| `[2]` | LRENP |
| `[1]` | U |
| `[0]` | EOI |

#### Bits [31:8]

Reserved, **RES0**.

#### VGrp1D, bit [7]

vPE Group 1 Disabled.

| VGrp1D | Meaning |
| --- | --- |
| 0b0 | vPE Group 1 Disabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 1 Disabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR](AArch32-ich_hcr.md).VGrp1DIE is 1 and [ICH_VMCR](AArch32-ich_vmcr.md).VENG0 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp1E, bit [6]

vPE Group 1 Enabled.

| VGrp1E | Meaning |
| --- | --- |
| 0b0 | vPE Group 1 Enabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 1 Enabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR](AArch32-ich_hcr.md).VGrp1EIE is 1 and [ICH_VMCR](AArch32-ich_vmcr.md).VENG1 is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp0D, bit [5]

vPE Group 0 Disabled.

| VGrp0D | Meaning |
| --- | --- |
| 0b0 | vPE Group 0 Disabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 0 Disabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR](AArch32-ich_hcr.md).VGrp0DIE is 1 and [ICH_VMCR](AArch32-ich_vmcr.md).VENG0 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### VGrp0E, bit [4]

vPE Group 0 Enabled.

| VGrp0E | Meaning |
| --- | --- |
| 0b0 | vPE Group 0 Enabled maintenance interrupt not asserted. |
| 0b1 | vPE Group 0 Enabled maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR](AArch32-ich_hcr.md).VGrp0EIE is 1 and [ICH_VMCR](AArch32-ich_vmcr.md).VENG0 is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### NP, bit [3]

No Pending.

| NP | Meaning |
| --- | --- |
| 0b0 | No Pending maintenance interrupt not asserted. |
| 0b1 | No Pending maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR](AArch32-ich_hcr.md).NPIE is 1 and no List register is in pending state.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### LRENP, bit [2]

List Register Entry Not Present.

| LRENP | Meaning |
| --- | --- |
| 0b0 | List Register Entry Not Present maintenance interrupt not asserted. |
| 0b1 | List Register Entry Not Present maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR](AArch32-ich_hcr.md).LRENPIE is 1 and [ICH_HCR](AArch32-ich_hcr.md).EOIcount is nonzero.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### U, bit [1]

Underflow.

| U | Meaning |
| --- | --- |
| 0b0 | Underflow maintenance interrupt not asserted. |
| 0b1 | Underflow maintenance interrupt asserted. |

This maintenance interrupt is asserted when [ICH_HCR](AArch32-ich_hcr.md).UIE is 1 and zero or one of the List register entries are marked as a valid interrupt, that is, if the corresponding [ICH_LRC\<n\>](AArch32-ich_lrcn.md).State bits do not equal `0x0`.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### EOI, bit [0]

End Of Interrupt.

| EOI | Meaning |
| --- | --- |
| 0b0 | End Of Interrupt maintenance interrupt not asserted. |
| 0b1 | End Of Interrupt maintenance interrupt asserted. |

This maintenance interrupt is asserted when at least one bit in [ICH_EISR](AArch32-ich_eisr.md) is 1.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b1011, opc2 = 0b010)`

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
        R(t) = ICH_MISR();
    end;
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif ICC_MSRE().SRE == '0' then
        Undefined();
    else
        R(t) = ICH_MISR();
    end;
end;
```
