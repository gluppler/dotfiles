# EDDEVAFF1 — External Debug Device Affinity register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-eddevaff1.html)

Copy of the high half of the PE [MPIDR_EL1](AArch64-mpidr_el1.md) register that allows a debugger to determine which PE in a multiprocessor system the external debug component relates to.

### Configuration

When FEAT_DoPD is implemented, EDDEVAFF1 is in the Core power domain. Otherwise, EDDEVAFF1 is in the Debug power domain.

### Attributes

EDDEVAFF1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | Aff3 |

#### Bits [31:8]

Reserved, **RES0**.

#### Aff3, bits [7:0]

Affinity level 3. See the description of [EDDEVAFF0](ext-eddevaff0.md).Aff0 for more information.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing EDDEVAFF1

#### EDDEVAFF1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFAC` | EDDEVAFF1 |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
