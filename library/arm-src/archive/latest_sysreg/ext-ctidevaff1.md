# CTIDEVAFF1 — CTI Device Affinity register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctidevaff1.html)

Copy of the high half of the PE [MPIDR_EL1](AArch64-mpidr_el1.md) register that allows a debugger to determine which PE in a multiprocessor system the CTI component relates to.

### Configuration

CTIDEVAFF1 is in the Debug power domain.

If the CTI is CTIv1, this register is **OPTIONAL**. If the CTI is CTIv2, this register is mandatory.

Arm recommends that the CTI is CTIv2.

In an Armv8.5 compliant implementation, the CTI must be CTIv2.

If this register is implemented, then [CTIDEVAFF0](ext-ctidevaff0.md) must also be implemented. If the CTI of a PE does not implement the CTI Device Affinity registers, the CTI block of the external debug memory map must be located 64KB above the debug registers in the external debug interface.

### Attributes

CTIDEVAFF1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | Aff3 |

#### Bits [31:8]

Reserved, **RES0**.

#### Aff3, bits [7:0]

Affinity level 3. See the description of [CTIDEVAFF0](ext-ctidevaff0.md).Aff0 for more information.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing CTIDEVAFF1

#### CTIDEVAFF1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFAC` | CTIDEVAFF1 |

Accesses to this register are **RO**.
