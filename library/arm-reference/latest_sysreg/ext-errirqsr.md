# ERRIRQSR — Error Interrupt Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errirqsr.html)

Interrupt status register.

### Configuration

This register is present only when FEAT_RASSA_IRQCR is implemented. Otherwise, direct accesses to ERRIRQSR are **RES0**.

ERRIRQSR is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRIRQSR is a 64-bit register.

## Field descriptions

### When FEAT_RASSA_IRQCR_SIMPLE is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | RES0 |

#### Bits [63:0]

Reserved, **RES0**.

To determine whether an interrupt is active, software must examine the individual [ERR\<n\>STATUS](ext-errnstatus.md) registers.

### When FEAT_RASSA_IRQCR_MSI is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:6]` | RES0 |
| `[5]` | CRIERR |
| `[4]` | CRI |
| `[3]` | ERIERR |
| `[2]` | ERI |
| `[1]` | FHIERR |
| `[0]` | FHI |

#### Bits [63:6]

Reserved, **RES0**.

#### CRIERR, bit [5] when FEAT_RASSA_CRI is implemented

Critical Error Interrupt Error.

| CRIERR | Meaning |
| --- | --- |
| 0b0 | Critical Error Interrupt write has not returned an error since this field was last cleared to zero. |
| 0b1 | Critical Error Interrupt write has returned an error since this field was last cleared to zero. |

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an architecturally **UNKNOWN** value.

Access to this field is **W1C**.

#### Otherwise

Reserved, **RES0**.

#### CRI, bit [4] when FEAT_RASSA_CRI is implemented

Critical Error Interrupt write in progress.

| CRI | Meaning |
| --- | --- |
| 0b0 | Critical Error Interrupt write not in progress. |
| 0b1 | Critical Error Interrupt write in progress. |

Software must not disable an interrupt whilst the write is in progress.

> This field does not indicate whether an interrupt is active, but rather whether a write triggered by the interrupt is in progress.
>
> To determine whether an interrupt is active, software must examine the individual [ERR\<n\>STATUS](ext-errnstatus.md) registers.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### ERIERR, bit [3] when FEAT_RASSA_ERI is implemented

Error Recovery Interrupt Error.

| ERIERR | Meaning |
| --- | --- |
| 0b0 | Error Recovery Interrupt write has not returned an error since this field was last cleared to zero. |
| 0b1 | Error Recovery Interrupt write has returned an error since this field was last cleared to zero. |

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an architecturally **UNKNOWN** value.

Access to this field is **W1C**.

#### Otherwise

Reserved, **RES0**.

#### ERI, bit [2] when FEAT_RASSA_ERI is implemented

Error Recovery Interrupt write in progress.

| ERI | Meaning |
| --- | --- |
| 0b0 | Error Recovery Interrupt write not in progress. |
| 0b1 | Error Recovery Interrupt write in progress. |

Software must not disable an interrupt whilst the write is in progress.

> This field does not indicate whether an interrupt is active, but rather whether a write triggered by the interrupt is in progress.
>
> To determine whether an interrupt is active, software must examine the individual [ERR\<n\>STATUS](ext-errnstatus.md) registers.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### FHIERR, bit [1] when FEAT_RASSA_FHI is implemented

Fault Handling Interrupt Error.

| FHIERR | Meaning |
| --- | --- |
| 0b0 | Fault Handling Interrupt write has not returned an error since this field was last cleared to zero. |
| 0b1 | Fault Handling Interrupt write has returned an error since this field was last cleared to zero. |

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an architecturally **UNKNOWN** value.

Access to this field is **W1C**.

#### Otherwise

Reserved, **RES0**.

#### FHI, bit [0] when FEAT_RASSA_FHI is implemented

Fault Handling Interrupt write in progress.

| FHI | Meaning |
| --- | --- |
| 0b0 | Fault Handling Interrupt write not in progress. |
| 0b1 | Fault Handling Interrupt write in progress. |

Software must not disable an interrupt whilst the write is in progress.

> This field does not indicate whether an interrupt is active, but rather whether a write triggered by the interrupt is in progress.
>
> To determine whether an interrupt is active, software must examine the individual [ERR\<n\>STATUS](ext-errnstatus.md) registers.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

## Accessing ERRIRQSR

If the implementation does not use the recommended layout for the ERRIRQCR registers then accesses to ERRIRQSR are **IMPLEMENTATION DEFINED**.

This section shows the offset of ERRIRQSR when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRIRQSR.

#### ERRIRQSR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xEF8` | ERRIRQSR |

Accessible as follows:

- When FEAT_RASSA_IRQCR_MSI is implemented, (an access is Non-secure or an access is Realm), and ERRFHICR2.NSMSI configures the physical address space for message-signaled interrupts as Secure, accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
