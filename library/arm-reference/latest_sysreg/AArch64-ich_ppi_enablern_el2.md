# ICH_PPI_ENABLER<n>_EL2, n = 0 - 1 — Interrupt Controller Virtual Interrupt Enable Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_ppi_enablern_el2.html)

Access to Enable state for virtual PPIs.

### Configuration

AArch64 System register ICH_PPI_ENABLER\<n\>_EL2 bits [63:0] are architecturally mapped to AArch64 System register [ICV_PPI_ENABLER\<n\>_EL1[63:0]](AArch64-icv_ppi_enablern_el1.md).

This register is present only when FEAT_GCIE is implemented, (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_PPI_ENABLER\<n\>_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_PPI_ENABLER\<n\>_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | EN63 |
| `[62]` | EN62 |
| `[61]` | EN61 |
| `[60]` | EN60 |
| `[59]` | EN59 |
| `[58]` | EN58 |
| `[57]` | EN57 |
| `[56]` | EN56 |
| `[55]` | EN55 |
| `[54]` | EN54 |
| `[53]` | EN53 |
| `[52]` | EN52 |
| `[51]` | EN51 |
| `[50]` | EN50 |
| `[49]` | EN49 |
| `[48]` | EN48 |
| `[47]` | EN47 |
| `[46]` | EN46 |
| `[45]` | EN45 |
| `[44]` | EN44 |
| `[43]` | EN43 |
| `[42]` | EN42 |
| `[41]` | EN41 |
| `[40]` | EN40 |
| `[39]` | EN39 |
| `[38]` | EN38 |
| `[37]` | EN37 |
| `[36]` | EN36 |
| `[35]` | EN35 |
| `[34]` | EN34 |
| `[33]` | EN33 |
| `[32]` | EN32 |
| `[31]` | EN31 |
| `[30]` | EN30 |
| `[29]` | EN29 |
| `[28]` | EN28 |
| `[27]` | EN27 |
| `[26]` | EN26 |
| `[25]` | EN25 |
| `[24]` | EN24 |
| `[23]` | EN23 |
| `[22]` | EN22 |
| `[21]` | EN21 |
| `[20]` | EN20 |
| `[19]` | EN19 |
| `[18]` | EN18 |
| `[17]` | EN17 |
| `[16]` | EN16 |
| `[15]` | EN15 |
| `[14]` | EN14 |
| `[13]` | EN13 |
| `[12]` | EN12 |
| `[11]` | EN11 |
| `[10]` | EN10 |
| `[9]` | EN9 |
| `[8]` | EN8 |
| `[7]` | EN7 |
| `[6]` | EN6 |
| `[5]` | EN5 |
| `[4]` | EN4 |
| `[3]` | EN3 |
| `[2]` | EN2 |
| `[1]` | EN1 |
| `[0]` | EN0 |

#### EN<x>, bit [x], for x = 63 to 0

Virtual PPI <(n * 64) + x> Enable.

Accessing this field has the following behavior:

- When !IsPPIImplemented((n * 64) + x), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_PPI_ENABLER<n>_EL2 ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1010, op2 = 0b01:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        X{64}(t) = NVMem(0xB50 + (8 * n));
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICH_PPI_ENABLER_EL2(n);
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICH_PPI_ENABLER_EL2(n);
end;
```

```asm
MSR ICH_PPI_ENABLER<n>_EL2, <Xt> ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1010, op2 = 0b01:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        NVMem(0xB50 + (8 * n)) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    ICH_PPI_ENABLER_EL2(n) = X{64}(t);
elsif PSTATE.EL == EL3 then
    ICH_PPI_ENABLER_EL2(n) = X{64}(t);
end;
```
