# PMLSR — Performance Monitors Lock Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmlsr.html)

Indicates the current status of the software lock for Performance Monitors registers.

The optional Software Lock provides a lock to prevent memory-mapped writes to the Performance Monitors registers. Use of this lock mechanism reduces the risk of accidental damage to the contents of the Performance Monitors registers. It does not, and cannot, prevent all accidental or malicious damage.

### Configuration

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMLSR are **RES0**.

If FEAT_DoPD is implemented, Software Lock is not implemented by the architecturally-defined debug components of the PE in the Core power domain.

If FEAT_DoPD is not implemented, this register is in the Debug power domain.

Software uses [PMLAR](pmu.pmlar.md) to set or clear the lock, and PMLSR to check the current status of the lock.

### Attributes

PMLSR is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:3]` | RES0 |
| `[2]` | nTT |
| `[1]` | SLK |
| `[0]` | SLI |

#### Bits [31:3]

Reserved, **RES0**.

#### nTT, bit [2]

Not thirty-two bit access required.

Reads as `0b0`.

Access to this field is **RO**.

#### SLK, bit [1] when PMU Software Lock is implemented and FEAT_DoPD is not implemented

Software Lock status for this component. For an access to LSR that is not a memory-mapped access, or when Software Lock is not implemented, this field is **RES0**.

For memory-mapped accesses when Software Lock is implemented, possible values of this field are:

| SLK | Meaning |
| --- | --- |
| 0b0 | Lock clear. Writes are permitted to this component's registers. |
| 0b1 | Lock set. Writes to this component's registers are ignored, and reads have no side effects. |

The reset behavior of this field is:

- On an External debug reset, this field resets to `'1'`.

#### Otherwise

Reserved, RAZ.

#### SLI, bit [0]

Software Lock implemented. For an access to LSR that is not a memory-mapped access, this field is RAZ.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SLI | Meaning |
| --- | --- |
| 0b0 | Software Lock not implemented or not memory-mapped access. |
| 0b1 | Software Lock implemented and memory-mapped access. |

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xFB4` from PMU

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
