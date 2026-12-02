# ICH_PPI_DVIR<n>_EL2, n = 0 - 1 — Interrupt Controller PPI Direct-inject Virtual Interrupt Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_ppi_dvirn_el2.html)

Controls whether Pending physical PPIs are directly injected as virtual PPIs to the Virtual Interrupt Domain.

### Configuration

This register is present only when FEAT_GCIE is implemented, (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_PPI_DVIR\<n\>_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_PPI_DVIR\<n\>_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | DVI63 |
| `[62]` | DVI62 |
| `[61]` | DVI61 |
| `[60]` | DVI60 |
| `[59]` | DVI59 |
| `[58]` | DVI58 |
| `[57]` | DVI57 |
| `[56]` | DVI56 |
| `[55]` | DVI55 |
| `[54]` | DVI54 |
| `[53]` | DVI53 |
| `[52]` | DVI52 |
| `[51]` | DVI51 |
| `[50]` | DVI50 |
| `[49]` | DVI49 |
| `[48]` | DVI48 |
| `[47]` | DVI47 |
| `[46]` | DVI46 |
| `[45]` | DVI45 |
| `[44]` | DVI44 |
| `[43]` | DVI43 |
| `[42]` | DVI42 |
| `[41]` | DVI41 |
| `[40]` | DVI40 |
| `[39]` | DVI39 |
| `[38]` | DVI38 |
| `[37]` | DVI37 |
| `[36]` | DVI36 |
| `[35]` | DVI35 |
| `[34]` | DVI34 |
| `[33]` | DVI33 |
| `[32]` | DVI32 |
| `[31]` | DVI31 |
| `[30]` | DVI30 |
| `[29]` | DVI29 |
| `[28]` | DVI28 |
| `[27]` | DVI27 |
| `[26]` | DVI26 |
| `[25]` | DVI25 |
| `[24]` | DVI24 |
| `[23]` | DVI23 |
| `[22]` | DVI22 |
| `[21]` | DVI21 |
| `[20]` | DVI20 |
| `[19]` | DVI19 |
| `[18]` | DVI18 |
| `[17]` | DVI17 |
| `[16]` | DVI16 |
| `[15]` | DVI15 |
| `[14]` | DVI14 |
| `[13]` | DVI13 |
| `[12]` | DVI12 |
| `[11]` | DVI11 |
| `[10]` | DVI10 |
| `[9]` | DVI9 |
| `[8]` | DVI8 |
| `[7]` | DVI7 |
| `[6]` | DVI6 |
| `[5]` | DVI5 |
| `[4]` | DVI4 |
| `[3]` | DVI3 |
| `[2]` | DVI2 |
| `[1]` | DVI1 |
| `[0]` | DVI0 |

#### DVI<x>, bit [x], for x = 63 to 0

Controls whether physical PPI <(n * 64) + x> is directly injected to a virtual PPI in the Virtual Interrupt Domain.

| DVI\<x\> | Meaning |
| --- | --- |
| 0b0 | The physical PPI is not directly injected as a virtual PPI. |
| 0b1 | The physical PPI is directly injected as a virtual PPI. |

The Effective value of DVI<(n * 64) + x> is 0 if any of the following are true:

- The corresponding physical PPI is not assigned to Current Physical Interrupt Domain.
- The corresponding physical PPI is assigned to the EL3 Interrupt Domain.
- The corresponding physical PPI is assigned to the Secure Interrupt Domain and SCR_EL3.EEL2 is 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When !IsPPIImplemented((n * 64) + x), access to this field is **RAZ/WI**.
- Access to this field is **RAZ/WI** if all the following are true:
  - !IsPPIAssignedToCurrentDomain((n * 64) + x).
  - PSTATE.EL IN {EL2, EL1}.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_PPI_DVIR<n>_EL2 ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1010, op2 = 0b00:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        X{64}(t) = NVMem(0xB40 + (8 * n));
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICH_PPI_DVIR_EL2(n);
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICH_PPI_DVIR_EL2(n);
end;
```

```asm
MSR ICH_PPI_DVIR<n>_EL2, <Xt> ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1010, op2 = 0b00:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        NVMem(0xB40 + (8 * n)) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    ICH_PPI_DVIR_EL2(n) = X{64}(t);
elsif PSTATE.EL == EL3 then
    ICH_PPI_DVIR_EL2(n) = X{64}(t);
end;
```
