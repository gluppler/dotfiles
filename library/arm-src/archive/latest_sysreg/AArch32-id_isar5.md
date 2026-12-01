# ID_ISAR5 — Instruction Set Attribute Register 5

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-id_isar5.html)

Provides information about the instruction sets implemented by the PE in AArch32 state.

Must be interpreted with [ID_ISAR0](AArch32-id_isar0.md), [ID_ISAR1](AArch32-id_isar1.md), [ID_ISAR2](AArch32-id_isar2.md), [ID_ISAR3](AArch32-id_isar3.md), and [ID_ISAR4](AArch32-id_isar4.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch32 System register ID_ISAR5 bits [31:0] are architecturally mapped to AArch64 System register [ID_ISAR5_EL1[31:0]](AArch64-id_isar5_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_ISAR5 are **UNDEFINED**.

### Attributes

ID_ISAR5 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | VCMA |
| `[27:24]` | RDM |
| `[23:20]` | RES0 |
| `[19:16]` | CRC32 |
| `[15:12]` | SHA2 |
| `[11:8]` | SHA1 |
| `[7:4]` | AES |
| `[3:0]` | SEVL |

#### VCMA, bits [31:28]

Indicates AArch32 support for complex number addition and multiplication where numbers are stored in vectors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| VCMA | Meaning |
| --- | --- |
| 0b0000 | The `VCMLA` and `VCADD` instructions are not implemented in AArch32. |
| 0b0001 | The `VCMLA` and `VCADD` instructions are implemented in AArch32. |

All other values are reserved.

FEAT_FCMA implements the functionality identified by `0b0001`.

From Armv8.3, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### RDM, bits [27:24]

Indicates support for the `VQRDMLAH` and `VQRDMLSH` instructions in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RDM | Meaning |
| --- | --- |
| 0b0000 | No `VQRDMLAH` and `VQRDMLSH` instructions implemented. |
| 0b0001 | `VQRDMLAH` and `VQRDMLSH` instructions implemented. |

All other values are reserved.

FEAT_RDM implements the functionality identified by the value `0b0001`.

From Armv8.1, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### Bits [23:20]

Reserved, **RES0**.

#### CRC32, bits [19:16]

Indicates support for the CRC32 instructions `CRC32B`, `CRC32H`, `CRC32W`, `CRC32CB`, `CRC32CH`, and `CRC32CW` in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CRC32 | Meaning |
| --- | --- |
| 0b0000 | CRC32 instructions are not implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

FEAT_CRC32 implements the functionality identified by the value `0b0001`.

From Armv8.1, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### SHA2, bits [15:12]

Indicates support for the SHA2 instructions `SHA256H`, `SHA256H2`, `SHA256SU0`, and `SHA256SU1` in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SHA2 | Meaning |
| --- | --- |
| 0b0000 | No SHA2 instructions implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

In Armv8, the permitted values are `0b0000` and `0b0001`.

Access to this field is **RO**.

#### SHA1, bits [11:8]

Indicates support for the SHA1 instructions `SHA1C`, `SHA1P`, `SHA1M`, `SHA1H`, `SHA1SU0`, and `SHA1SU1` in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SHA1 | Meaning |
| --- | --- |
| 0b0000 | No SHA1 instructions implemented. |
| 0b0001 | The specified instructions are implemented. |

All other values are reserved.

In Armv8, the permitted values are `0b0000` and `0b0001`.

Access to this field is **RO**.

#### AES, bits [7:4]

Indicates support for the AES instructions in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| AES | Meaning |
| --- | --- |
| 0b0000 | No AES instructions implemented. |
| 0b0001 | `AESE`, `AESD`, `AESMC`, and `AESIMC` implemented. |
| 0b0010 | As for `0b0001`, plus `VMULL` (polynomial) instructions operating on 64-bit data quantities. |

All other values are reserved.

In Armv8, the permitted values are `0b0000` and `0b0010`.

Access to this field is **RO**.

#### SEVL, bits [3:0]

Indicates support for the `SEVL` instruction in AArch32 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SEVL | Meaning |
| --- | --- |
| 0b0000 | `SEVL` is implemented as a NOP. |
| 0b0001 | `SEVL` is implemented as Send Event Local. |

All other values are reserved.

In Armv8, the only permitted value is `0b0001`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0010, opc2 = 0b101)`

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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = ID_ISAR5();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = ID_ISAR5();
elsif PSTATE.EL == EL3 then
    R(t) = ID_ISAR5();
end;
```
