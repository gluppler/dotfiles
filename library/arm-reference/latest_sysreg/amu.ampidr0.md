# AMPIDR0 — Activity Monitors Peripheral Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.ampidr0.html)

Provides information to identify an activity monitors component.

For more information, see 'About the Peripheral identification scheme'.

### Configuration

It is **IMPLEMENTATION DEFINED** whether AMPIDR0 is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented, FEAT_AMU_EXT is implemented, and FEAT_AMU_PIDR is implemented. Otherwise, direct accesses to AMPIDR0 are **RES0**.

### Attributes

AMPIDR0 is a 32-bit register.

This register is part of the [AMU](amu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | PART_0 |

#### Bits [31:8]

Reserved, **RES0**.

#### PART_0, bits [7:0]

Part number, which is selected by the designer of the component and stored as follows:

- For a component with a 12-bit part number:
  - [AMPIDR1](amu.ampidr1.md).PART_1 contains part number bits [11:8].
  - [AMPIDR0](amu.ampidr0.md).PART_0 contains part number bits [7:0].
- For a component with a 16-bit part number:
  - [AMPIDR1](amu.ampidr1.md).PART_1 contains part number bits [15:12].
  - [AMPIDR0](amu.ampidr0.md).PART_0 contains part number bits [11:4].
  - [AMPIDR2](amu.ampidr2.md).REVISION contains part number bits [3:0].

When a 12-bit part number is used, [AMPIDR2](amu.ampidr2.md).REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xFE0` from AMU

- When ImpDefBool("AMU CoreSight management registers ignore access controls"), accesses to this register are **RO**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
