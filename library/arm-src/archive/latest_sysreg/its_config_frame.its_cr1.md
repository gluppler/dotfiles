# ITS_CR1 — ITS Configuration Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_cr1.html)

ITS Configuration Register 1

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_CR1 are **RES0**.

### Attributes

ITS_CR1 is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7]` | ITT_RA |
| `[6]` | DT_RA |
| `[5:4]` | IC |
| `[3:2]` | OC |
| `[1:0]` | SH |

#### Bits [31:8]

Reserved, **RES0**.

#### ITT_RA, bit [7]

Read-Allocate hint for the interrupt translation tables.

| ITT_RA | Meaning |
| --- | --- |
| 0b0 | No Read-Allocate. |
| 0b1 | Read-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### DT_RA, bit [6]

Read-Allocate hint for the device table.

| DT_RA | Meaning |
| --- | --- |
| 0b0 | No Read-Allocate. |
| 0b1 | Read-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### IC, bits [5:4]

Controls the Inner Cacheability attribute used when the ITS accesses tables as a requester.

| IC | Meaning |
| --- | --- |
| 0b00 | Non-cacheable. |
| 0b01 | Write-Back Cacheable. |
| 0b10 | Write-Through Cacheable. |
| 0b11 | Reserved, treated as `0b00`. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### OC, bits [3:2]

Controls the Outer Cacheability attribute used when the ITS accesses tables as a requester.

| OC | Meaning |
| --- | --- |
| 0b00 | Non-cacheable |
| 0b01 | Write-Back Cacheable. |
| 0b10 | Write-Through Cacheable. |
| 0b11 | Reserved, treated as `0b00`. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### SH, bits [1:0]

Controls the Shareability attribute used when the ITS accesses tables as a requester.

| SH | Meaning |
| --- | --- |
| 0b00 | Non-shareable. |
| 0b01 | Reserved, treated as `0b00`. |
| 0b10 | Outer Shareable. |
| 0b11 | Inner Shareable. |

When ITS_CR1.OC is `0b00` and ITS_CR1.IC is `0b00`, this field is IGNORED and behaves as Outer Shareable.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0084` from ITS_CONFIG_FRAME

- When ITS_CR0.ITSEN == '1' or ITS_CR0.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
