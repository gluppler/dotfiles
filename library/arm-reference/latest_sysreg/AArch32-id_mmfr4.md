# ID_MMFR4 — Memory Model Feature Register 4

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-id_mmfr4.html)

Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch32 System register ID_MMFR4 bits [31:0] are architecturally mapped to AArch64 System register [ID_MMFR4_EL1[31:0]](AArch64-id_mmfr4_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_MMFR4 are **UNDEFINED**.

### Attributes

ID_MMFR4 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | EVT |
| `[27:24]` | CCIDX |
| `[23:20]` | LSM |
| `[19:16]` | HPDS |
| `[15:12]` | CnP |
| `[11:8]` | XNX |
| `[7:4]` | AC2 |
| `[3:0]` | SpecSEI |

#### EVT, bits [31:28]

Enhanced Virtualization Traps. If EL2 is implemented, indicates support for the [HCR2](AArch32-hcr2.md).{TTLBIS, TOCU, TICAB, TID4} traps.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EVT | Meaning |
| --- | --- |
| 0b0000 | [HCR2](AArch32-hcr2.md).{TTLBIS, TOCU, TICAB, TID4} traps are not supported. |
| 0b0001 | [HCR2](AArch32-hcr2.md).{TOCU, TICAB, TID4} traps are supported. |
| 0b0010 | As `0b0001`, and [HCR2](AArch32-hcr2.md).TTLBIS trap is supported. |

All other values are reserved.

FEAT_EVT implements the functionality identified by the value `0b0001`.

FEAT_EVT2 implements the functionality identified by the value `0b0010`.

If EL2 is not implemented or does not support AArch32, the only permitted value is `0b0000`.

From Armv8.5, if EL2 is implemented and supports AArch32, the value `0b0001` is not permitted.

Access to this field is **RO**.

#### CCIDX, bits [27:24]

Support for use of the revised CCSIDR format and the presence of the CCSIDR2 is indicated.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CCIDX | Meaning |
| --- | --- |
| 0b0000 | 32-bit format implemented for all levels of the CCSIDR, and the CCSIDR2 register is not implemented. |
| 0b0001 | 64-bit format implemented for all levels of the CCSIDR, and the CCSIDR2 register is implemented. |

All other values are reserved.

FEAT_CCIDX implements the functionality identified by `0b0001`.

From Armv8.3, the permitted values are `0b0000` and `0b0001`.

Access to this field is **RO**.

#### LSM, bits [23:20]

Indicates support for LSMAOE and nTLSMD bits in [HSCTLR](AArch32-hsctlr.md) and [SCTLR](AArch32-sctlr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LSM | Meaning |
| --- | --- |
| 0b0000 | LSMAOE and nTLSMD bits not supported. |
| 0b0001 | LSMAOE and nTLSMD bits supported. |

All other values are reserved.

FEAT_LSMAOC implements the functionality identified by the value `0b0001`.

From Armv8.2, the permitted values are `0b0000` and `0b0001`.

Access to this field is **RO**.

#### HPDS, bits [19:16]

Hierarchical permission disables bits in translation tables.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HPDS | Meaning |
| --- | --- |
| 0b0000 | Disabling of hierarchical controls not supported. |
| 0b0001 | Supports disabling of hierarchical controls using the [TTBCR2](AArch32-ttbcr2.md).HPD0, [TTBCR2](AArch32-ttbcr2.md).HPD1, and [HTCR](AArch32-htcr.md).HPD bits. |
| 0b0010 | As for value `0b0001`, and adds possible hardware allocation of bits[62:59] of the Translation table descriptors from the final lookup level for **IMPLEMENTATION DEFINED** use. |

All other values are reserved.

FEAT_AA32HPD implements the functionality identified by the value `0b0001`.

FEAT_HPDS2 implements the functionality added by the value `0b0010`.

> The value `0b0000` implies that the encoding for [TTBCR2](AArch32-ttbcr2.md) is **UNDEFINED**.

Access to this field is **RO**.

#### CnP, bits [15:12]

Common not Private translations.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CnP | Meaning |
| --- | --- |
| 0b0000 | Common not Private translations not supported. |
| 0b0001 | Common not Private translations supported. |

All other values are reserved.

FEAT_TTCNP implements the functionality identified by the value `0b0001`.

From Armv8.2, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### XNX, bits [11:8]

Support for execute-never control distinction by Exception level at stage 2.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| XNX | Meaning |
| --- | --- |
| 0b0000 | Distinction between EL0 and EL1 execute-never control at stage 2 not supported. |
| 0b0001 | Distinction between EL0 and EL1 execute-never control at stage 2 supported. |

All other values are reserved.

FEAT_XNX implements the functionality identified by the value `0b0001`.

When FEAT_XNX is implemented:

- If all of the following conditions are true, it is **IMPLEMENTATION DEFINED** whether the value of ID_MMFR4.XNX is `0b0000` or `0b0001`:
  - [ID_AA64MMFR1_EL1](AArch64-id_aa64mmfr1_el1.md).XNX ==1.
  - EL2 cannot use AArch32.
  - EL1 can use AArch32.
- If EL2 can use AArch32 then the value `0b0000` is not permitted.

Access to this field is **RO**.

#### AC2, bits [7:4]

Indicates the extension of the [ACTLR](AArch32-actlr.md) and [HACTLR](AArch32-hactlr.md) registers using [ACTLR2](AArch32-actlr2.md) and [HACTLR2](AArch32-hactlr2.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| AC2 | Meaning |
| --- | --- |
| 0b0000 | [ACTLR2](AArch32-actlr2.md) and [HACTLR2](AArch32-hactlr2.md) are not implemented. |
| 0b0001 | [ACTLR2](AArch32-actlr2.md) and [HACTLR2](AArch32-hactlr2.md) are implemented. |

All other values are reserved.

In Armv8.0, the permitted values are `0b0000` and `0b0001`.

From Armv8.2, the only permitted value is `0b0001`.

Access to this field is **RO**.

#### SpecSEI, bits [3:0] when FEAT_RAS is implemented

Describes whether the PE can generate SError exceptions from speculative reads of memory, including speculative instruction fetches.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SpecSEI | Meaning |
| --- | --- |
| 0b0000 | The PE never generates an SError exception due to an External abort on a speculative read. |
| 0b0001 | The PE might generate an SError exception due to an External abort on a speculative read. |

All other values are reserved.

FEAT_SpecSEI implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0010, opc2 = 0b110)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_MMFR4()) || ImpDefBool("ID_MMFR4 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_MMFR4()) || ImpDefBool("ID_MMFR4 trapped by HCR.TID3")) && HCR().TID3 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = ID_MMFR4();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = ID_MMFR4();
elsif PSTATE.EL == EL3 then
    R(t) = ID_MMFR4();
end;
```
