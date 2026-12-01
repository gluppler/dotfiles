# ICH_PPI_PENDR<n>_EL2, n = 0 - 1 — Interrupt Controller Virtual Interrupt Pending State Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ich_ppi_pendrn_el2.html)

Pending state for virtual PPIs.

### Configuration

AArch64 System register ICH_PPI_PENDR\<n\>_EL2 bits [63:0] are architecturally mapped to AArch64 System register [ICV_PPI_CPENDR\<n\>_EL1[63:0]](AArch64-icv_ppi_cpendrn_el1.md).

AArch64 System register ICH_PPI_PENDR\<n\>_EL2 bits [63:0] are architecturally mapped to AArch64 System register [ICV_PPI_SPENDR\<n\>_EL1[63:0]](AArch64-icv_ppi_spendrn_el1.md).

This register is present only when FEAT_GCIE is implemented, (EL2 is implemented or EL3 is implemented), and FEAT_AA64 is implemented. Otherwise, direct accesses to ICH_PPI_PENDR\<n\>_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

ICH_PPI_PENDR\<n\>_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | PEND63 |
| `[62]` | PEND62 |
| `[61]` | PEND61 |
| `[60]` | PEND60 |
| `[59]` | PEND59 |
| `[58]` | PEND58 |
| `[57]` | PEND57 |
| `[56]` | PEND56 |
| `[55]` | PEND55 |
| `[54]` | PEND54 |
| `[53]` | PEND53 |
| `[52]` | PEND52 |
| `[51]` | PEND51 |
| `[50]` | PEND50 |
| `[49]` | PEND49 |
| `[48]` | PEND48 |
| `[47]` | PEND47 |
| `[46]` | PEND46 |
| `[45]` | PEND45 |
| `[44]` | PEND44 |
| `[43]` | PEND43 |
| `[42]` | PEND42 |
| `[41]` | PEND41 |
| `[40]` | PEND40 |
| `[39]` | PEND39 |
| `[38]` | PEND38 |
| `[37]` | PEND37 |
| `[36]` | PEND36 |
| `[35]` | PEND35 |
| `[34]` | PEND34 |
| `[33]` | PEND33 |
| `[32]` | PEND32 |
| `[31]` | PEND31 |
| `[30]` | PEND30 |
| `[29]` | PEND29 |
| `[28]` | PEND28 |
| `[27]` | PEND27 |
| `[26]` | PEND26 |
| `[25]` | PEND25 |
| `[24]` | PEND24 |
| `[23]` | PEND23 |
| `[22]` | PEND22 |
| `[21]` | PEND21 |
| `[20]` | PEND20 |
| `[19]` | PEND19 |
| `[18]` | PEND18 |
| `[17]` | PEND17 |
| `[16]` | PEND16 |
| `[15]` | PEND15 |
| `[14]` | PEND14 |
| `[13]` | PEND13 |
| `[12]` | PEND12 |
| `[11]` | PEND11 |
| `[10]` | PEND10 |
| `[9]` | PEND9 |
| `[8]` | PEND8 |
| `[7]` | PEND7 |
| `[6]` | PEND6 |
| `[5]` | PEND5 |
| `[4]` | PEND4 |
| `[3]` | PEND3 |
| `[2]` | PEND2 |
| `[1]` | PEND1 |
| `[0]` | PEND0 |

#### PEND<x>, bit [x], for x = 63 to 0

Virtual PPI <(n * 64) + x> Pending state.

| PEND\<x\> | Meaning |
| --- | --- |
| 0b0 | Not pending |
| 0b1 | Pending |

Accessing this field has the following behavior:

- When !IsPPIImplemented((n * 64) + x), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICH_PPI_PENDR<n>_EL2 ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1010, op2 = 0b10:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = ICH_PPI_PENDR_EL2(n);
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICH_PPI_PENDR_EL2(n);
end;
```

```asm
MSR ICH_PPI_PENDR<n>_EL2, <Xt> ; Where n = 0-1
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b1010, op2 = 0b10:n[0])`

```asl
let n:integer = UInt(op2[0]);

if !(IsFeatureImplemented(FEAT_GCIE) && (HaveEL(EL2) || HaveEL(EL3)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} && (!IsFeatureImplemented(FEAT_GCIE_LEGACY) || (IsFeatureImplemented(FEAT_GCIE_LEGACY) && ICH_VCTLR_EL2().V3 == '0')) then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    ICH_PPI_PENDR_EL2(n) = X{64}(t);
elsif PSTATE.EL == EL3 then
    ICH_PPI_PENDR_EL2(n) = X{64}(t);
end;
```
