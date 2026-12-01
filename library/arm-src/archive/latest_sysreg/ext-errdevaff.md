# ERRDEVAFF — Device Affinity Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errdevaff.html)

For a group of error records that has affinity with a single PE or a group of PEs, ERRDEVAFF is a copy of [MPIDR_EL1](AArch64-mpidr_el1.md) or part of [MPIDR_EL1](AArch64-mpidr_el1.md):

- If the group of error records has affinity with a single PE, the affinity level is 0, then ERRDEVAFF reads the same value as [MPIDR_EL1](AArch64-mpidr_el1.md), and ERRDEVAFF.F0V reads-as-one to indicate affinity level 0.
- If the group of error records has affinity with a group of PEs, the affinity level is 1, 2, or 3, then parts of ERRDEVAFF reads the same value as parts of [MPIDR_EL1](AArch64-mpidr_el1.md), and the rest of ERRDEVAFF indicates the level.

For example, if the group of PEs is a subset of the PEs at affinity level 1, then all of the following are true:

- All the PEs in the group have the same values in [MPIDR_EL1](AArch64-mpidr_el1.md).{Aff3,Aff2}, and these values are equal to ERRDEVAFF.{Aff3,Aff2}.
- ERRDEVAFF.Aff1 is nonzero and not `0x80`, and ERRDEVAFF.{Aff0,F0V} read-as-zero, to indicate at least affinity level 1. The subset of PEs at level 1 that the group of error records has affinity with is indicated by the least-significant set bit in ERRDEVAFF.Aff1. In this example, if ERRDEVAFF.Aff1[2:0] is `0b100`, then the group of error records has affinity with the up-to 8 PEs that have [MPIDR_EL1](AArch64-mpidr_el1.md).Aff1[7:3] == ERRDEVAFF.Aff1[7:3].

Depending on the **IMPLEMENTATION DEFINED** nature of the system, it might be possible that ERRDEVAFF is read before system firmware has configured the group of error records or the PE or group of PEs that the group of error records has affinity with. When this is the case, ERRDEVAFF reads as zero.

If RAS System Architecture v1.1 is not implemented, then ERRDEVAFF can only describe a group of error records that is affine with a single PE or all the PEs at an affinity level.

### Configuration

This register is present only when the group of error records has affinity with a PE or cluster of PEs and an implementation implements ERRDEVAFF. Otherwise, direct accesses to ERRDEVAFF are **RES0**.

ERRDEVAFF is implemented only as part of a memory-mapped group of error records.

Arm deprecates use of this register by software

### Attributes

ERRDEVAFF is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:40]` | RES0 |
| `[39:32]` | Aff3 |
| `[31]` | F0V |
| `[30]` | U |
| `[29:25]` | RES0 |
| `[24]` | MT |
| `[23:16]` | Aff2 |
| `[15:8]` | Aff1 |
| `[7:0]` | Aff0 |

#### Bits [63:40]

Reserved, **RES0**.

#### Aff3, bits [39:32]

PE affinity level 3. The [MPIDR_EL1](AArch64-mpidr_el1.md).Aff3 field, viewed from the highest Exception level of the associated PE or PEs.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### F0V, bit [31]

Indicates that the ERRDEVAFF.Aff0 field is valid.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F0V | Meaning |
| --- | --- |
| 0b0 | ERRDEVAFF.Aff0 is not valid, and the PE affinity is above level 0 or a subset of level 0. |
| 0b1 | ERRDEVAFF.Aff0 is valid, and the PE affinity is at level 0. |

Access to this field is **RO**.

#### U, bit [30] when ERRDEVAFF.F0V == '1'

Uniprocessor. The [MPIDR_EL1](AArch64-mpidr_el1.md).U field, viewed from the highest Exception level of the associated PE.

#### Otherwise

Reserved, **UNKNOWN**.

#### Bits [29:25]

Reserved, **RES0**.

#### MT, bit [24] when ERRDEVAFF.F0V == '1'

Multithreaded. The [MPIDR_EL1](AArch64-mpidr_el1.md).MT field, viewed from the highest Exception level of the associated PE.

#### Otherwise

Reserved, **UNKNOWN**.

#### Aff2, bits [23:16] when !IsZero(ERRDEVAFF.[Aff1,Aff0,F0V])

PE affinity level 2. The [MPIDR_EL1](AArch64-mpidr_el1.md).Aff2 field, viewed from the highest Exception level of the associated PE or PEs.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

PE affinity level 2. Defines part of the [MPIDR_EL1](AArch64-mpidr_el1.md).Aff2 field, viewed from the highest Exception level of the associated PEs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Aff2 | Meaning |
| --- | --- |
| 0bxxxxxxx1 | PE affinity is the subset of level 2 where ERRDEVAFF.Aff2[7:1] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff2[7:1], viewed from the highest Exception level of the associated PEs. |
| 0bxxxxxx10 | PE affinity is the subset of level 2 where ERRDEVAFF.Aff2[7:2] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff2[7:2], viewed from the highest Exception level of the associated PEs. |
| 0bxxxxx100 | PE affinity is the subset of level 2 where ERRDEVAFF.Aff2[7:3] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff2[7:3], viewed from the highest Exception level of the associated PEs. |
| 0bxxxx1000 | PE affinity is the subset of level 2 where ERRDEVAFF.Aff2[7:4] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff2[7:4], viewed from the highest Exception level of the associated PEs. |
| 0bxxx10000 | PE affinity is the subset of level 2 where ERRDEVAFF.Aff2[7:5] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff2[7:5], viewed from the highest Exception level of the associated PEs. |
| 0bxx100000 | PE affinity is the subset of level 2 where ERRDEVAFF.Aff2[7:6] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff2[7:6], viewed from the highest Exception level of the associated PEs. |
| 0bx1000000 | PE affinity is the subset of level 2 where ERRDEVAFF.Aff2[7] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff2[7], viewed from the highest Exception level of the associated PEs. |
| 0x80 | PE affinity is at level 3. |

Access to this field is **RO**.

#### Aff1, bits [15:8] when !IsZero(ERRDEVAFF.[Aff0,F0V])

PE affinity level 1. The [MPIDR_EL1](AArch64-mpidr_el1.md).Aff1 field, viewed from the highest Exception level of the associated PE or PEs.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

PE affinity level 1. Defines part of the [MPIDR_EL1](AArch64-mpidr_el1.md).Aff1 field, viewed from the highest Exception level of the associated PEs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Aff1 | Meaning |
| --- | --- |
| 0x00 | PE affinity is above level 2 or a subset of level 2. |
| 0bxxxxxxx1 | PE affinity is the subset of level 1 where ERRDEVAFF.Aff1[7:1] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff1[7:1], viewed from the highest Exception level of the associated PEs. |
| 0bxxxxxx10 | PE affinity is the subset of level 1 where ERRDEVAFF.Aff1[7:2] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff1[7:2], viewed from the highest Exception level of the associated PEs. |
| 0bxxxxx100 | PE affinity is the subset of level 1 where ERRDEVAFF.Aff1[7:3] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff1[7:3], viewed from the highest Exception level of the associated PEs. |
| 0bxxxx1000 | PE affinity is the subset of level 1 where ERRDEVAFF.Aff1[7:4] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff1[7:4], viewed from the highest Exception level of the associated PEs. |
| 0bxxx10000 | PE affinity is the subset of level 1 where ERRDEVAFF.Aff1[7:5] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff1[7:5], viewed from the highest Exception level of the associated PEs. |
| 0bxx100000 | PE affinity is the subset of level 1 where ERRDEVAFF.Aff1[7:6] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff1[7:6], viewed from the highest Exception level of the associated PEs. |
| 0bx1000000 | PE affinity is the subset of level 1 where ERRDEVAFF.Aff1[7] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff1[7], viewed from the highest Exception level of the associated PEs. |
| 0x80 | PE affinity is at level 2. |

Access to this field is **RO**.

#### Aff0, bits [7:0] when ERRDEVAFF.F0V == '1'

PE affinity level 0. The [MPIDR_EL1](AArch64-mpidr_el1.md).Aff0 field, viewed from the highest Exception level of the associated PE.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

PE affinity level 0. Defines part of the [MPIDR_EL1](AArch64-mpidr_el1.md).Aff0 field, viewed from the highest Exception level of the associated PEs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Aff0 | Meaning |
| --- | --- |
| 0x00 | PE affinity is above level 1 or a subset of level 1. |
| 0bxxxxxxx1 | PE affinity is the subset of level 0 where ERRDEVAFF.Aff0[7:1] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff0[7:1], viewed from the highest Exception level of the associated PEs. |
| 0bxxxxxx10 | PE affinity is the subset of level 0 where ERRDEVAFF.Aff0[7:2] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff0[7:2], viewed from the highest Exception level of the associated PEs. |
| 0bxxxxx100 | PE affinity is the subset of level 0 where ERRDEVAFF.Aff0[7:3] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff0[7:3], viewed from the highest Exception level of the associated PEs. |
| 0bxxxx1000 | PE affinity is the subset of level 0 where ERRDEVAFF.Aff0[7:4] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff0[7:4], viewed from the highest Exception level of the associated PEs. |
| 0bxxx10000 | PE affinity is the subset of level 0 where ERRDEVAFF.Aff0[7:5] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff0[7:5], viewed from the highest Exception level of the associated PEs. |
| 0bxx100000 | PE affinity is the subset of level 0 where ERRDEVAFF.Aff0[7:6] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff0[7:6], viewed from the highest Exception level of the associated PEs. |
| 0bx1000000 | PE affinity is the subset of level 0 where ERRDEVAFF.Aff0[7] is the value of [MPIDR_EL1](AArch64-mpidr_el1.md).Aff0[7], viewed from the highest Exception level of the associated PEs. |
| 0x80 | PE affinity is at level 1. |

Access to this field is **RO**.

## Accessing ERRDEVAFF

This section shows the offset of ERRDEVAFF when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRDEVAFF.

#### ERRDEVAFF can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xFA8` | ERRDEVAFF |

Accesses to this register are **RO**.
