# IRS_CR1 — IRS Control Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_cr1.html)

IRS Configuration Register 1

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_CR1 are **RES0**.

### Attributes

IRS_CR1 is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15]` | VPED_WA |
| `[14]` | VPED_RA |
| `[13]` | VMD_WA |
| `[12]` | VMD_RA |
| `[11]` | VPET_WA |
| `[10]` | VPET_RA |
| `[9]` | VMT_WA |
| `[8]` | VMT_RA |
| `[7]` | IST_WA |
| `[6]` | IST_RA |
| `[5:4]` | IC |
| `[3:2]` | OC |
| `[1:0]` | SH |

#### Bits [31:16]

Reserved, **RES0**.

#### VPED_WA, bit [15] when IRS_IDR0.VIRT == '1'

Write-Allocate hint for the VPE descriptors.

| VPED_WA | Meaning |
| --- | --- |
| 0b0 | No Write-Allocate. |
| 0b1 | Write-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VPED_RA, bit [14] when IRS_IDR0.VIRT == '1'

Read-Allocate hint for the VPE descriptors.

| VPED_RA | Meaning |
| --- | --- |
| 0b0 | No Read-Allocate. |
| 0b1 | Read-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VMD_WA, bit [13] when IRS_IDR0.VIRT == '1'

Write-Allocate hint for the VM descriptors.

| VMD_WA | Meaning |
| --- | --- |
| 0b0 | No Write-Allocate. |
| 0b1 | Write-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VMD_RA, bit [12] when IRS_IDR0.VIRT == '1'

Read-Allocate hint for the VM descriptors.

| VMD_RA | Meaning |
| --- | --- |
| 0b0 | No Read-Allocate. |
| 0b1 | Read-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VPET_WA, bit [11] when IRS_IDR0.VIRT == '1'

Write-Allocate hint for the VPE table.

| VPET_WA | Meaning |
| --- | --- |
| 0b0 | No Write-Allocate. |
| 0b1 | Write-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VPET_RA, bit [10] when IRS_IDR0.VIRT == '1'

Read-Allocate hint for the VPE table.

| VPET_RA | Meaning |
| --- | --- |
| 0b0 | No Read-Allocate. |
| 0b1 | Read-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VMT_WA, bit [9] when IRS_IDR0.VIRT == '1'

Write-Allocate hint for the VM table.

| VMT_WA | Meaning |
| --- | --- |
| 0b0 | No Write-Allocate. |
| 0b1 | Write-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VMT_RA, bit [8] when IRS_IDR0.VIRT == '1'

Read-Allocate hint for the VM table.

| VMT_RA | Meaning |
| --- | --- |
| 0b0 | No Read-Allocate. |
| 0b1 | Read-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### IST_WA, bit [7]

Write-Allocate hint for ISTs.

When [IRS_IDR0](irs_config_frame.irs_idr0.md).VIRT is 1, this control applies to the virtual ISTs as well as the physical IST.

| IST_WA | Meaning |
| --- | --- |
| 0b0 | No Write-Allocate. |
| 0b1 | Write-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### IST_RA, bit [6]

Read-Allocate hint for ISTs.

When [IRS_IDR0](irs_config_frame.irs_idr0.md).VIRT is 1, this control applies to the virtual ISTs as well as the physical IST.

| IST_RA | Meaning |
| --- | --- |
| 0b0 | No Read-Allocate. |
| 0b1 | Read-Allocate. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### IC, bits [5:4]

Controls the Inner Cacheability attribute used when the IRS accesses tables as a requester.

| IC | Meaning |
| --- | --- |
| 0b00 | Non-cacheable. |
| 0b01 | Write-Back Cacheable. |
| 0b10 | Write-Through Cacheable. |
| 0b11 | Reserved, treated as `0b00`. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### OC, bits [3:2]

Controls the Outer Cacheability attribute used when the IRS accesses tables as a requester.

| OC | Meaning |
| --- | --- |
| 0b00 | Non-cacheable. |
| 0b01 | Write-Back Cacheable. |
| 0b10 | Write-Through Cacheable. |
| 0b11 | Reserved, treated as `0b00`. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### SH, bits [1:0]

Controls the Shareability attribute used when the IRS accesses tables as a requester.

| SH | Meaning |
| --- | --- |
| 0b00 | Non-shareable. |
| 0b01 | Reserved, treated as `0b00`. |
| 0b10 | Outer Shareable. |
| 0b11 | Inner Shareable. |

When IRS_CR1.OC is `0b00` and IRS_CR1.IC is `0b00`, this field is IGNORED and behaves as Outer Shareable.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0084` from IRS_CONFIG_FRAME

- When IRS_IST_BASER.VALID == '1' or IRS_IST_STATUSR.IDLE == '0', accesses to this register are **RO**.
- When IRS_VMT_BASER.VALID == '1' or IRS_VMT_STATUSR.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
