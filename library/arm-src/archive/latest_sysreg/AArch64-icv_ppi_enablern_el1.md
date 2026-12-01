# ICV_PPI_ENABLER<n>_EL1, n = 0 - 1 — Interrupt Controller Virtual PPI Enable Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icv_ppi_enablern_el1.html)

Access to Enabled state for virtual PPIs.

### Configuration

AArch64 System register ICV_PPI_ENABLER\<n\>_EL1 bits [63:0] are architecturally mapped to AArch64 System register [ICH_PPI_ENABLER\<n\>_EL2[63:0]](AArch64-ich_ppi_enablern_el2.md).

This register is present only when FEAT_GCIE is implemented, EL2 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to ICV_PPI_ENABLER\<n\>_EL1 are **UNDEFINED**.

### Attributes

ICV_PPI_ENABLER\<n\>_EL1 is a 64-bit register.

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

PPI <(n * 64) + x> Enable.

| EN\<x\> | Meaning |
| --- | --- |
| 0b0 | Disabled |
| 0b1 | Enabled |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When !IsPPIImplemented((n * 64) + x), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_PPI_ENABLER<n>_EL1 ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1010, op2 = 0b11:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().IMO == '1' && IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1' then
        Undefined();
    elsif EL2Enabled() && ICH_HFGRTR_EL2().ICC_PPI_ENABLERn_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().IMO == '1' then
        X{64}(t) = ICV_PPI_ENABLER_EL1(n);
    else
        X{64}(t) = ICC_PPI_ENABLER_EL1(n);
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICC_PPI_ENABLER_EL1(n);
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICC_PPI_ENABLER_EL1(n);
end;
```

```asm
MSR ICC_PPI_ENABLER<n>_EL1, <Xt> ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b1010, op2 = 0b11:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().IMO == '1' && IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '1' then
        Undefined();
    elsif EL2Enabled() && ICH_HFGWTR_EL2().ICC_PPI_ENABLERn_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && HCR_EL2().IMO == '1' then
        ICV_PPI_ENABLER_EL1(n) = X{64}(t);
    else
        ICC_PPI_ENABLER_EL1(n) = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    ICC_PPI_ENABLER_EL1(n) = X{64}(t);
elsif PSTATE.EL == EL3 then
    ICC_PPI_ENABLER_EL1(n) = X{64}(t);
end;
```
