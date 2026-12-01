# ICV_PPI_HMR<n>_EL1, n = 0 - 1 — Interrupt Controller Virtual PPI Handling mode Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icv_ppi_hmrn_el1.html)

Report whether virtual PPIs are Edge or Level.

### Configuration

This register is present only when FEAT_GCIE is implemented, EL2 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to ICV_PPI_HMR\<n\>_EL1 are **UNDEFINED**.

### Attributes

ICV_PPI_HMR\<n\>_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | HM63 |
| `[62]` | HM62 |
| `[61]` | HM61 |
| `[60]` | HM60 |
| `[59]` | HM59 |
| `[58]` | HM58 |
| `[57]` | HM57 |
| `[56]` | HM56 |
| `[55]` | HM55 |
| `[54]` | HM54 |
| `[53]` | HM53 |
| `[52]` | HM52 |
| `[51]` | HM51 |
| `[50]` | HM50 |
| `[49]` | HM49 |
| `[48]` | HM48 |
| `[47]` | HM47 |
| `[46]` | HM46 |
| `[45]` | HM45 |
| `[44]` | HM44 |
| `[43]` | HM43 |
| `[42]` | HM42 |
| `[41]` | HM41 |
| `[40]` | HM40 |
| `[39]` | HM39 |
| `[38]` | HM38 |
| `[37]` | HM37 |
| `[36]` | HM36 |
| `[35]` | HM35 |
| `[34]` | HM34 |
| `[33]` | HM33 |
| `[32]` | HM32 |
| `[31]` | HM31 |
| `[30]` | HM30 |
| `[29]` | HM29 |
| `[28]` | HM28 |
| `[27]` | HM27 |
| `[26]` | HM26 |
| `[25]` | HM25 |
| `[24]` | HM24 |
| `[23]` | HM23 |
| `[22]` | HM22 |
| `[21]` | HM21 |
| `[20]` | HM20 |
| `[19]` | HM19 |
| `[18]` | HM18 |
| `[17]` | HM17 |
| `[16]` | HM16 |
| `[15]` | HM15 |
| `[14]` | HM14 |
| `[13]` | HM13 |
| `[12]` | HM12 |
| `[11]` | HM11 |
| `[10]` | HM10 |
| `[9]` | HM9 |
| `[8]` | HM8 |
| `[7]` | HM7 |
| `[6]` | HM6 |
| `[5]` | HM5 |
| `[4]` | HM4 |
| `[3]` | HM3 |
| `[2]` | HM2 |
| `[1]` | HM1 |
| `[0]` | HM0 |

#### HM<x>, bit [x], for x = 63 to 0

PPI <(n * 64) + x> Handling mode.

| HM\<x\> | Meaning |
| --- | --- |
| 0b0 | Edge |
| 0b1 | Level |

Accessing this field has the following behavior:

- When !IsPPIImplemented((n * 64) + x), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RO**.

## Access Instructions

This register is Read-only.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_PPI_HMR<n>_EL1 ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1010, op2 = 0b00:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().IMO == '1' && IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1' then
        Undefined();
    elsif EL2Enabled() && ICH_HFGRTR_EL2().ICC_PPI_HMRn_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().IMO == '1' then
        X{64}(t) = ICV_PPI_HMR_EL1(n);
    else
        X{64}(t) = ICC_PPI_HMR_EL1(n);
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICC_PPI_HMR_EL1(n);
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICC_PPI_HMR_EL1(n);
end;
```
