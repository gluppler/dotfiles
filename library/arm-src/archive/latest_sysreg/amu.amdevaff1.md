# AMDEVAFF1 — Activity Monitors Device Affinity Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amdevaff1.html)

Copy of the high half of the PE [MPIDR_EL1](AArch64-mpidr_el1.md) register that allows a debugger to determine which PE in a multiprocessor system the AMU component relates to.

### Configuration

It is **IMPLEMENTATION DEFINED** whether AMDEVAFF1 is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented, FEAT_AMU_EXT32 is implemented, and FEAT_AMU_PIDR is implemented. Otherwise, direct accesses to AMDEVAFF1 are **RES0**.

### Attributes

AMDEVAFF1 is a 32-bit register.

This register is part of the [AMU](amu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | Aff3 |

#### Bits [31:8]

Reserved, **RES0**.

#### Aff3, bits [7:0]

Affinity level 3. See the description of [AMDEVAFF0](amu.amdevaff0.md).Aff0 for more information.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xFAC` from AMU

- When ImpDefBool("AMU CoreSight management registers ignore access controls"), accesses to this register are **RO**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
