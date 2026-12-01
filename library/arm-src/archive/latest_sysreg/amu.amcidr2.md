# AMCIDR2 — Activity Monitors Component Identification Register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amcidr2.html)

Provides information to identify an activity monitors component.

For more information, see 'About the Component identification scheme'.

### Configuration

It is **IMPLEMENTATION DEFINED** whether AMCIDR2 is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMCIDR2 are **RES0**.

### Attributes

AMCIDR2 is a 32-bit register.

This register is part of the [AMU](amu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | PRMBL_2 |

#### Bits [31:8]

Reserved, **RES0**.

#### PRMBL_2, bits [7:0] when FEAT_AMU_PIDR is implemented

Preamble.

Reads as `0x05`.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xFF8` from AMU

- When ImpDefBool("AMU CoreSight management registers ignore access controls"), accesses to this register are **RO**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
