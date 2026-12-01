# PMDEVAFF1 — Performance Monitors Device Affinity register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmdevaff1.html)

Copy of the high half of the PE [MPIDR_EL1](AArch64-mpidr_el1.md) register that allows a debugger to determine which PE in a multiprocessor system the Performance Monitor component relates to.

### Configuration

This register is present only when FEAT_PMUv3_EXT32 is implemented.

If FEAT_DoPD is implemented, this register is in the Core power domain. If FEAT_DoPD is not implemented, this register is in the Debug power domain.

### Attributes

PMDEVAFF1 is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | Aff3 |

#### Bits [31:8]

Reserved, **RES0**.

#### Aff3, bits [7:0]

Affinity level 3. See the description of [PMDEVAFF0](pmu.pmdevaff0.md).Aff0 for more information.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

If FEAT_PMUv3_EXT64 is implemented, then the same content is present in the same location, and can be accessed using PMDEVAFF[63:32].

Accesses to this register use the following encodings:

Accessible at offset `0xFAC` from PMU

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
