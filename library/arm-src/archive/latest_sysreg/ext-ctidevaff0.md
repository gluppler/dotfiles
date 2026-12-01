# CTIDEVAFF0 — CTI Device Affinity register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctidevaff0.html)

Copy of the low half of the PE [MPIDR_EL1](AArch64-mpidr_el1.md) register that allows a debugger to determine which PE in a multiprocessor system the CTI component relates to.

### Configuration

CTIDEVAFF0 is in the Debug power domain.

If the CTI is CTIv1, this register is **OPTIONAL**. If the CTI is CTIv2, this register is mandatory.

Arm recommends that the CTI is CTIv2.

In an Armv8.5 compliant implementation, the CTI must be CTIv2.

If this register is implemented, then [CTIDEVAFF1](ext-ctidevaff1.md) must also be implemented. If the CTI of a PE does not implement the CTI Device Affinity registers, the CTI block of the external debug memory map must be located 64KB above the debug registers in the external debug interface.

### Attributes

CTIDEVAFF0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | RAO/WI |
| `[30]` | U |
| `[29:25]` | RES0 |
| `[24]` | MT |
| `[23:16]` | Aff2 |
| `[15:8]` | Aff1 |
| `[7:0]` | Aff0 |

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

## Accessing CTIDEVAFF0

#### CTIDEVAFF0 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFA8` | CTIDEVAFF0 |

Accesses to this register are **RO**.
