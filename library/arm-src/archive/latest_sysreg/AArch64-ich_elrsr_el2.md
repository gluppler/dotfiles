# ICH_ELRSR_EL2 — Interrupt Controller Empty List Register Status Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_elrsr_el2.html)

These registers can be used to locate a usable List register when the hypervisor is delivering an interrupt to a VM.

### Configuration

AArch64 System register ICH_ELRSR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [ICH_ELRSR[31:0]](AArch32-ich_elrsr.md).

This register is present only when (GICv3 is implemented or FEAT_GCIE_LEGACY is implemented), (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_ELRSR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_ELRSR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15]` | Status15 |
| `[14]` | Status14 |
| `[13]` | Status13 |
| `[12]` | Status12 |
| `[11]` | Status11 |
| `[10]` | Status10 |
| `[9]` | Status9 |
| `[8]` | Status8 |
| `[7]` | Status7 |
| `[6]` | Status6 |
| `[5]` | Status5 |
| `[4]` | Status4 |
| `[3]` | Status3 |
| `[2]` | Status2 |
| `[1]` | Status1 |
| `[0]` | Status0 |

#### Bits [63:16]

Reserved, **RES0**.

#### Status<n>, bit [n], for n = 15 to 0

Status bit for List register \<n\>, [ICH_LR\<n\>_EL2](AArch64-ich_lrn_el2.md):

| Status\<n\> | Meaning |
| --- | --- |
| 0b0 | List register [ICH_LR\<n\>_EL2](AArch64-ich_lrn_el2.md), if implemented, contains a valid interrupt. Using this List register can result in overwriting a valid interrupt. |
| 0b1 | List register [ICH_LR\<n\>_EL2](AArch64-ich_lrn_el2.md) does not contain a valid interrupt. The List register is empty and can be used without overwriting a valid interrupt or losing an EOI maintenance interrupt. |

For any List register \<n\>, the corresponding status bit is set to 1 if [ICH_LR\<n\>_EL2](AArch64-ich_lrn_el2.md).State is `0b00` and either [ICH_LR\<n\>_EL2](AArch64-ich_lrn_el2.md).HW is 1 or [ICH_LR\<n\>_EL2](AArch64-ich_lrn_el2.md).EOI (bit [41]) is 0.

Otherwise the status bit takes the value 0.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_ELRSR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1011, op2 = 0b101)`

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
        X{64}(t) = ICH_ELRSR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    if ICC_SRE_EL3().SRE == '0' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        X{64}(t) = ICH_ELRSR_EL2();
    end;
end;
```
