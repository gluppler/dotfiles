# ICH_PPI_ACTIVER<n>_EL2, n = 0 - 1 — Interrupt Controller Virtual Interrupt Active Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_ppi_activern_el2.html)

Access to Active state for virtual PPIs.

### Configuration

AArch64 System register ICH_PPI_ACTIVER\<n\>_EL2 bits [63:0] are architecturally mapped to AArch64 System register [ICV_PPI_CACTIVER\<n\>_EL1[63:0]](AArch64-icv_ppi_cactivern_el1.md).

AArch64 System register ICH_PPI_ACTIVER\<n\>_EL2 bits [63:0] are architecturally mapped to AArch64 System register [ICV_PPI_SACTIVER\<n\>_EL1[63:0]](AArch64-icv_ppi_sactivern_el1.md).

This register is present only when FEAT_GCIE is implemented, (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_PPI_ACTIVER\<n\>_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_PPI_ACTIVER\<n\>_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | ACTIVE63 |
| `[62]` | ACTIVE62 |
| `[61]` | ACTIVE61 |
| `[60]` | ACTIVE60 |
| `[59]` | ACTIVE59 |
| `[58]` | ACTIVE58 |
| `[57]` | ACTIVE57 |
| `[56]` | ACTIVE56 |
| `[55]` | ACTIVE55 |
| `[54]` | ACTIVE54 |
| `[53]` | ACTIVE53 |
| `[52]` | ACTIVE52 |
| `[51]` | ACTIVE51 |
| `[50]` | ACTIVE50 |
| `[49]` | ACTIVE49 |
| `[48]` | ACTIVE48 |
| `[47]` | ACTIVE47 |
| `[46]` | ACTIVE46 |
| `[45]` | ACTIVE45 |
| `[44]` | ACTIVE44 |
| `[43]` | ACTIVE43 |
| `[42]` | ACTIVE42 |
| `[41]` | ACTIVE41 |
| `[40]` | ACTIVE40 |
| `[39]` | ACTIVE39 |
| `[38]` | ACTIVE38 |
| `[37]` | ACTIVE37 |
| `[36]` | ACTIVE36 |
| `[35]` | ACTIVE35 |
| `[34]` | ACTIVE34 |
| `[33]` | ACTIVE33 |
| `[32]` | ACTIVE32 |
| `[31]` | ACTIVE31 |
| `[30]` | ACTIVE30 |
| `[29]` | ACTIVE29 |
| `[28]` | ACTIVE28 |
| `[27]` | ACTIVE27 |
| `[26]` | ACTIVE26 |
| `[25]` | ACTIVE25 |
| `[24]` | ACTIVE24 |
| `[23]` | ACTIVE23 |
| `[22]` | ACTIVE22 |
| `[21]` | ACTIVE21 |
| `[20]` | ACTIVE20 |
| `[19]` | ACTIVE19 |
| `[18]` | ACTIVE18 |
| `[17]` | ACTIVE17 |
| `[16]` | ACTIVE16 |
| `[15]` | ACTIVE15 |
| `[14]` | ACTIVE14 |
| `[13]` | ACTIVE13 |
| `[12]` | ACTIVE12 |
| `[11]` | ACTIVE11 |
| `[10]` | ACTIVE10 |
| `[9]` | ACTIVE9 |
| `[8]` | ACTIVE8 |
| `[7]` | ACTIVE7 |
| `[6]` | ACTIVE6 |
| `[5]` | ACTIVE5 |
| `[4]` | ACTIVE4 |
| `[3]` | ACTIVE3 |
| `[2]` | ACTIVE2 |
| `[1]` | ACTIVE1 |
| `[0]` | ACTIVE0 |

#### ACTIVE<x>, bit [x], for x = 63 to 0

Virtual PPI <(n * 64) + x> Active state.

| ACTIVE\<x\> | Meaning |
| --- | --- |
| 0b0 | Inactive |
| 0b1 | Active |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When !IsPPIImplemented((n * 64) + x), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_PPI_ACTIVER<n>_EL2 ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1010, op2 = 0b11:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        X{64}(t) = NVMem(0xB30 + (8 * n));
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICH_PPI_ACTIVER_EL2(n);
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICH_PPI_ACTIVER_EL2(n);
end;
```

```asm
MSR ICH_PPI_ACTIVER<n>_EL2, <Xt> ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1010, op2 = 0b11:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        NVMem(0xB30 + (8 * n)) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    ICH_PPI_ACTIVER_EL2(n) = X{64}(t);
elsif PSTATE.EL == EL3 then
    ICH_PPI_ACTIVER_EL2(n) = X{64}(t);
end;
```
