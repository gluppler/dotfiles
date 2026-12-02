# GITS_CBASER — ITS Command Queue Descriptor

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_cbaser.html)

Specifies the base address and size of the ITS command queue.

### Configuration

Bits [63:32] and bits [31:0] are accessible separately.

### Attributes

GITS_CBASER is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | Valid |
| `[62]` | RES0 |
| `[61:59]` | InnerCache |
| `[58:56]` | RES0 |
| `[55:53]` | OuterCache |
| `[52]` | RES0 |
| `[51:12]` | Physical_Address |
| `[11:10]` | Shareability |
| `[9:8]` | RES0 |
| `[7:0]` | Size |

#### Valid, bit [63]

Indicates whether software has allocated memory for the command queue:

| Valid | Meaning |
| --- | --- |
| 0b0 | No memory is allocated for the command queue. |
| 0b1 | Memory is allocated to the command queue. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0'`.

#### Bit [62]

Reserved, **RES0**.

#### InnerCache, bits [61:59]

Indicates the Inner Cacheability attributes of accesses to the command queue. The possible values of this field are:

| InnerCache | Meaning |
| --- | --- |
| 0b000 | Device-nGnRnE. |
| 0b001 | Normal Inner Non-cacheable. |
| 0b010 | Normal Inner Cacheable Read-allocate, Write-through. |
| 0b011 | Normal Inner Cacheable Read-allocate, Write-back. |
| 0b100 | Normal Inner Cacheable Write-allocate, Write-through. |
| 0b101 | Normal Inner Cacheable Write-allocate, Write-back. |
| 0b110 | Normal Inner Cacheable Read-allocate, Write-allocate, Write-through. |
| 0b111 | Normal Inner Cacheable Read-allocate, Write-allocate, Write-back. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [58:56]

Reserved, **RES0**.

#### OuterCache, bits [55:53]

Indicates the Outer Cacheability attributes of accesses to the command queue. The possible values of this field are:

| OuterCache | Meaning |
| --- | --- |
| 0b000 | Memory type defined in InnerCache field. For Normal memory, Outer Cacheability is the same as Inner Cacheability. |
| 0b001 | Normal Outer Non-cacheable. |
| 0b010 | Normal Outer Cacheable Read-allocate, Write-through. |
| 0b011 | Normal Outer Cacheable Read-allocate, Write-back. |
| 0b100 | Normal Outer Cacheable Write-allocate, Write-through. |
| 0b101 | Normal Outer Cacheable Write-allocate, Write-back. |
| 0b110 | Normal Outer Cacheable Read-allocate, Write-allocate, Write-through. |
| 0b111 | Normal Outer Cacheable Read-allocate, Write-allocate, Write-back. |

It is **IMPLEMENTATION DEFINED** whether this field has a fixed value or can be programmed by software. Implementing this field with a fixed value is deprecated.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [52]

Reserved, **RES0**.

#### Physical_Address, bits [51:12]

Bits [51:12] of the base physical address of the command queue. Bits [11:0] of the base address are 0.

In implementations supporting fewer than 52 bits of physical address, unimplemented upper bits are **RES0**.

If bits [15:12] are not all zeros, behavior is a **CONSTRAINED UNPREDICTABLE** choice:

- Bits [15:12] are treated as if all the bits are zero. The value read back from those bits is either the value written or zero.
- The result of the calculation of an address for a command queue read can be corrupted.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Shareability, bits [11:10]

Indicates the Shareability attributes of accesses to the command queue. The possible values of this field are:

| Shareability | Meaning |
| --- | --- |
| 0b00 | Non-shareable. |
| 0b01 | Inner Shareable. |
| 0b10 | Outer Shareable. |
| 0b11 | Reserved. Treated as `0b00`. |

It is **IMPLEMENTATION DEFINED** whether this field has a fixed value or can be programmed by software. Implementing this field with a fixed value is deprecated.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [9:8]

Reserved, **RES0**.

#### Size, bits [7:0]

The number of 4KB pages of physical memory allocated to the command queue, minus one.

The reset behavior of this field is:

- On a GIC reset, this field resets to an architecturally **UNKNOWN** value.

#### Additional information

The command queue is a circular buffer and wraps at Physical Address [47:0] + (4096 * (Size + 1)).

> When this register is successfully written, the value of [GITS_CREADR](ext-gits_creadr.md) is set to zero.

## Accessing GITS_CBASER

When [GITS_CTLR](ext-gits_ctlr.md).Enabled == 1 or [GITS_CTLR](ext-gits_ctlr.md).Quiescent == 0, writing this register is **UNPREDICTABLE**.

#### GITS_CBASER can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC ITS control | `0x0080` | GITS_CBASER |

Accesses to this register are **RW**.
