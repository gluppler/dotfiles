# PMSSCR_EL1 — Performance Monitors Snapshot Status and Capture Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmsscr_el1.html)

Holds status information about the captured counters and provides a mechanism for software to initiate a sample.

### Configuration

External register PMSSCR_EL1 bits [63:0] are architecturally mapped to AArch64 System register [PMSSCR_EL1[63:0]](AArch64-pmsscr_el1.md).

This register is present only when FEAT_PMUv3_SS is implemented and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMSSCR_EL1 are **RES0**.

### Attributes

PMSSCR_EL1 is a 64-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | NC |
| `[31:1]` | RES0 |
| `[0]` | SS |

#### Bits [63:33]

Reserved, **RES0**.

#### NC, bit [32]

No Capture. Indicates whether the PMU counters have been captured.

| NC | Meaning |
| --- | --- |
| 0b0 | PMU counters captured. |
| 0b1 | PMU counters not captured. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

#### Bits [31:1]

Reserved, **RES0**.

#### SS, bit [0]

Snapshot Capture and Status.

| SS | Meaning |
| --- | --- |
| 0b0 | On a read, the Capture event has completed. |
| 0b1 | On a read, the Capture event has not completed.<br>On a write, request a Capture event. |

A write of 0 to this field is ignored.

It is **CONSTRAINED UNPREDICTABLE** whether a Capture event has completed if this field is modified when the Capture event is ongoing.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- When PMU capture events are disabled, access to this field is **RO**.
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xE30` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMSSAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
