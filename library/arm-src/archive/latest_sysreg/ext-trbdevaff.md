# TRBDEVAFF — Device Affinity Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbdevaff.html)

For additional information, see the CoreSight Architecture Specification.

Reads the same value as the [MPIDR_EL1](AArch64-mpidr_el1.md) register for the PE that this trace buffer has affinity with.

Depending on the **IMPLEMENTATION DEFINED** nature of the system, it might be possible that TRBDEVAFF is read before system firmware has configured the trace buffer and/or the PE or group of PEs that the trace buffer has affinity with. When this is the case, TRBDEVAFF reads as zero.

### Configuration

TRBDEVAFF is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBDEVAFF are **RES0**.

### Attributes

TRBDEVAFF is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:40]` | RES0 |
| `[39:32]` | Aff3 |
| `[31]` | RAO/WI |
| `[30]` | U |
| `[29:25]` | RES0 |
| `[24]` | MT |
| `[23:16]` | Aff2 |
| `[15:8]` | Aff1 |
| `[7:0]` | Aff0 |

#### Bits [63:40]

Reserved, **RES0**.

#### Aff3, bits [39:32]

Affinity level 3. See the description of Aff0 for more information.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bit [31]

Reserved, RAO/WI.

#### U, bit [30]

Indicates a Uniprocessor system, as distinct from PE 0 in a multiprocessor system.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| U | Meaning |
| --- | --- |
| 0b0 | Processor is part of a multiprocessor system. |
| 0b1 | Processor is part of a uniprocessor system. |

Access to this field is **RO**.

#### Bits [29:25]

Reserved, **RES0**.

#### MT, bit [24]

Indicates whether the lowest level of affinity consists of logical PEs that are implemented using an interdependent approach, such as multithreading. See the description of Aff0 for more information about affinity levels.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MT | Meaning |
| --- | --- |
| 0b0 | Performance of PEs with different affinity level 0 values, and the same values for affinity level 1 and higher, is largely independent. |
| 0b1 | Performance of PEs with different affinity level 0 values, and the same values for affinity level 1 and higher, is very interdependent. |

> This field does not indicate that multithreading is implemented and does not indicate that PEs with different affinity level 0 values, and the same values for affinity level 1 and higher are implemented.

Access to this field is **RO**.

#### Aff2, bits [23:16]

Affinity level 2. See the description of Aff0 for more information.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Aff1, bits [15:8]

Affinity level 1. See the description of Aff0 for more information.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Aff0, bits [7:0]

Affinity level 0. The value of the [MPIDR](AArch32-mpidr.md).{Aff2, Aff1, Aff0} or [MPIDR_EL1](AArch64-mpidr_el1.md).{Aff3, Aff2, Aff1, Aff0} set of fields of each PE must be unique within the system as a whole.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing TRBDEVAFF

#### TRBDEVAFF can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0xFA8` | TRBDEVAFF |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
