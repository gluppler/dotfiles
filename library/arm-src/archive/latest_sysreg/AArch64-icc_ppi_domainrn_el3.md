# ICC_PPI_DOMAINR<n>_EL3, n = 0 - 3 — Interrupt Controller PPI Domain Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-icc_ppi_domainrn_el3.html)

Controls which Interrupt Domain PPI sources are assigned to.

### Configuration

This register is present only when FEAT_GCIE is implemented, EL3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to ICC_PPI_DOMAINR\<n\>_EL3 are **UNDEFINED**.

### Attributes

ICC_PPI_DOMAINR\<n\>_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:62]` | DOM31 |
| `[61:60]` | DOM30 |
| `[59:58]` | DOM29 |
| `[57:56]` | DOM28 |
| `[55:54]` | DOM27 |
| `[53:52]` | DOM26 |
| `[51:50]` | DOM25 |
| `[49:48]` | DOM24 |
| `[47:46]` | DOM23 |
| `[45:44]` | DOM22 |
| `[43:42]` | DOM21 |
| `[41:40]` | DOM20 |
| `[39:38]` | DOM19 |
| `[37:36]` | DOM18 |
| `[35:34]` | DOM17 |
| `[33:32]` | DOM16 |
| `[31:30]` | DOM15 |
| `[29:28]` | DOM14 |
| `[27:26]` | DOM13 |
| `[25:24]` | DOM12 |
| `[23:22]` | DOM11 |
| `[21:20]` | DOM10 |
| `[19:18]` | DOM9 |
| `[17:16]` | DOM8 |
| `[15:14]` | DOM7 |
| `[13:12]` | DOM6 |
| `[11:10]` | DOM5 |
| `[9:8]` | DOM4 |
| `[7:6]` | DOM3 |
| `[5:4]` | DOM2 |
| `[3:2]` | DOM1 |
| `[1:0]` | DOM0 |

#### DOM<x>, bits [2x+1:2x], for x = 31 to 0

Controls the Physical Interrupt Domain that PPI <(n * 32) + x> is assigned to.

If the physical PPI is assigned to an unimplemented Interrupt Domain, all of the following are true:

- The physical PPI is not selected as the candidate HPPI in any Interrupt Domain.
- Access to the state and configuration of the PPI using an ICC_PPI_ System register is only permitted at EL3.
- Attempts to deactivate the PPI by executing a GIC xDDI System instruction are treated as NOPs.

| DOM\<x\> | Meaning |
| --- | --- |
| 0b00 | Secure |
| 0b01 | Non-secure |
| 0b10 | EL3 |
| 0b11 | Realm |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When !IsPPIImplemented((n * 32) + x), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ICC_PPI_DOMAINR<n>_EL3 ; Where n = 0-3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1000, op2 = 0b1:n[1:0])`

```asl
let n:integer = UInt(op2[1:0]);

if !(IsFeatureImplemented(FEAT_GCIE) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = ICC_PPI_DOMAINR_EL3(n);
end;
```

```asm
MSR ICC_PPI_DOMAINR<n>_EL3, <Xt> ; Where n = 0-3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b1000, op2 = 0b1:n[1:0])`

```asl
let n:integer = UInt(op2[1:0]);

if !(IsFeatureImplemented(FEAT_GCIE) && HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    ICC_PPI_DOMAINR_EL3(n) = X{64}(t);
end;
```
