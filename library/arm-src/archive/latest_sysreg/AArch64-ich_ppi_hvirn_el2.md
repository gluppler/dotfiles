# ICH_PPI_HVIR<n>_EL2, n = 0 - 1 — Interrupt Controller PPI Hide Virtual Interrupt Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_ppi_hvirn_el2.html)

Controls whether an implemented PPI is hidden from the Virtual Interrupt Domain.

### Configuration

This register is present only when FEAT_GCIE is implemented, (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_PPI_HVIR\<n\>_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_PPI_HVIR\<n\>_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | HVI63 |
| `[62]` | HVI62 |
| `[61]` | HVI61 |
| `[60]` | HVI60 |
| `[59]` | HVI59 |
| `[58]` | HVI58 |
| `[57]` | HVI57 |
| `[56]` | HVI56 |
| `[55]` | HVI55 |
| `[54]` | HVI54 |
| `[53]` | HVI53 |
| `[52]` | HVI52 |
| `[51]` | HVI51 |
| `[50]` | HVI50 |
| `[49]` | HVI49 |
| `[48]` | HVI48 |
| `[47]` | HVI47 |
| `[46]` | HVI46 |
| `[45]` | HVI45 |
| `[44]` | HVI44 |
| `[43]` | HVI43 |
| `[42]` | HVI42 |
| `[41]` | HVI41 |
| `[40]` | HVI40 |
| `[39]` | HVI39 |
| `[38]` | HVI38 |
| `[37]` | HVI37 |
| `[36]` | HVI36 |
| `[35]` | HVI35 |
| `[34]` | HVI34 |
| `[33]` | HVI33 |
| `[32]` | HVI32 |
| `[31]` | HVI31 |
| `[30]` | HVI30 |
| `[29]` | HVI29 |
| `[28]` | HVI28 |
| `[27]` | HVI27 |
| `[26]` | HVI26 |
| `[25]` | HVI25 |
| `[24]` | HVI24 |
| `[23]` | HVI23 |
| `[22]` | HVI22 |
| `[21]` | HVI21 |
| `[20]` | HVI20 |
| `[19]` | HVI19 |
| `[18]` | HVI18 |
| `[17]` | HVI17 |
| `[16]` | HVI16 |
| `[15]` | HVI15 |
| `[14]` | HVI14 |
| `[13]` | HVI13 |
| `[12]` | HVI12 |
| `[11]` | HVI11 |
| `[10]` | HVI10 |
| `[9]` | HVI9 |
| `[8]` | HVI8 |
| `[7]` | HVI7 |
| `[6]` | HVI6 |
| `[5]` | HVI5 |
| `[4]` | HVI4 |
| `[3]` | HVI3 |
| `[2]` | HVI2 |
| `[1]` | HVI1 |
| `[0]` | HVI0 |

#### HVI<x>, bit [x], for x = 63 to 0

Hide virtual PPI <(n * 64) + x> in the Virtual Interrupt Domain.

When a virtual PPI is hidden, direct reads and writes to ICV_ register fields corresponding to the virtual PPI are RAZ/WI.

| HVI\<x\> | Meaning |
| --- | --- |
| 0b0 | Accesses to ICV_ register fields corresponding to virtual PPI <(n * 64) + x> are not affected by this control. |
| 0b1 | Direct reads and writes to ICV_ register fields corresponding to virtual PPI <(n * 64) + x> are RAZ/WI. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When !IsPPIImplemented((n * 64) + x), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_PPI_HVIR<n>_EL2 ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b0111, op2 = 0b00:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        X{64}(t) = NVMem(0xC00 + (8 * n));
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICH_PPI_HVIR_EL2(n);
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICH_PPI_HVIR_EL2(n);
end;
```

```asm
MSR ICH_PPI_HVIR<n>_EL2, <Xt> ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b0111, op2 = 0b00:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        NVMem(0xC00 + (8 * n)) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    ICH_PPI_HVIR_EL2(n) = X{64}(t);
elsif PSTATE.EL == EL3 then
    ICH_PPI_HVIR_EL2(n) = X{64}(t);
end;
```
