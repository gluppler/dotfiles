# TRBMAR_EL1 — Trace Buffer Memory Attribute Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbmar_el1.html)

Controls Trace Buffer Unit accesses to memory.

### Configuration

External register TRBMAR_EL1 bits [63:0] are architecturally mapped to AArch64 System register [TRBMAR_EL1[63:0]](AArch64-trbmar_el1.md) when FEAT_TRBE_EXT is implemented.

TRBMAR_EL1 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBMAR_EL1 are **RES0**.

### Attributes

TRBMAR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:12]` | RES0 |
| `[11:10]` | PAS |
| `[9:8]` | SH |
| `[7:0]` | Attr |

#### Bits [63:12]

Reserved, **RES0**.

#### PAS, bits [11:10]

Physical address specifier. Defines the PAS attribute for memory addressed by the buffer in External mode.

| PAS | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | Secure. | When FEAT_Secure is implemented |
| 0b01 | Non-secure. |  |
| 0b10 | Root. | When FEAT_RME is implemented |
| 0b11 | Realm. | When FEAT_RME is implemented |

All other values are reserved.

If the Trace Buffer Unit is using external mode and either TRBMAR_EL1.PAS is set to a reserved value, or the **IMPLEMENTATION DEFINED** authentication interface prohibits invasive debug of the Security state corresponding to the physical address space selected by TRBMAR_EL1.PAS, then when the Trace Buffer Unit receives trace data from the trace unit, it does not write the trace data to memory and generates a trace buffer management event. That is, if any of the following apply:

- `ExternalInvasiveDebugEnabled()` == FALSE.
- TRBMAR_EL1.PAS is `0b00`, and either `ExternalSecureInvasiveDebugEnabled()` == FALSE or Secure state is not implemented.
- TRBMAR_EL1.PAS is `0b10`, and either `ExternalRootInvasiveDebugEnabled()` == FALSE or FEAT_RME is not implemented.
- TRBMAR_EL1.PAS is `0b11`, and either `ExternalRealmInvasiveDebugEnabled()` == FALSE or FEAT_RME is not implemented.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### SH, bits [9:8]

Trace buffer stage 1 shareability domain. Defines the shareability domain for Normal memory used by the trace buffer.

| SH | Meaning |
| --- | --- |
| 0b00 | Non-shareable. |
| 0b10 | Outer Shareable. |
| 0b11 | Inner Shareable. |

All other values are reserved.

If the trace buffer pointers specify virtual addresses, the memory attributes are defined by the translation tables and this field is ignored.

This field is ignored when TRBMAR_EL1.Attr specifies any of the following memory types:

- Any Device memory type.
- Normal memory, Inner Non-cacheable, Outer Non-cacheable.

All Device and Normal Inner Non-cacheable Outer Non-cacheable memory regions are always treated as Outer Shareable.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Attr, bits [7:0]

Trace buffer stage 1 memory type and attributes. Defines the memory type and, for Normal memory, the cacheability attributes, for memory addressed by the trace buffer.

The encoding of this field is the same as that of a MAIR_ELx.Attr\<n\> field, as follows:

| Attr |  | Meaning |
| --- | --- | --- |
| '0000dd00' |  | Device memory. See encoding of 'dd' for the type of Device memory. |
| '0000dd01' |  | If FEAT_XS is implemented: Device memory with the XS attribute set to 0. See encoding of 'dd' for the type of Device memory. Otherwise,**UNPREDICTABLE**. |
| '0000dd1x' |  | **UNPREDICTABLE**. |
| 'ooooiiii' | where oooo != 0000 and iiii != 0000 | Normal memory. See encoding of 'oooo' and 'iiii' for the type of Normal memory. |
| '01000000' |  | If FEAT_XS is implemented: Normal Inner Non-cacheable, Outer Non-cacheable memory with the XS attribute set to 0. Otherwise,**UNPREDICTABLE**. |
| '10100000' |  | If FEAT_XS is implemented: Normal Inner Write-through Cacheable, Outer Write-through Cacheable, Read-Allocate, No-Write Allocate, Non-transient memory with the XS attribute set to 0. Otherwise,**UNPREDICTABLE**. |
| '11110000' |  | If FEAT_MTE2 is implemented: Tagged Normal Inner Write-Back, Outer Write-Back, Read-Allocate, Write-Allocate Non-transient memory. Otherwise,**UNPREDICTABLE**. |
| 'xxxx0000' | where xxxx != 0000 and xxxx != 0100 and xxxx != 1010 and xxxx != 1111 | **UNPREDICTABLE**. |

dd is encoded as follows:

| 'dd' | Meaning |
| --- | --- |
| '00' | Device-nGnRnE memory. |
| '01' | Device-nGnRE memory. |
| '10' | Device-nGRE memory. |
| '11' | Device-GRE memory. |

oooo is encoded as follows:

| 'oooo' |  | Meaning |
| --- | --- | --- |
| '0000' |  | See encoding of Attr. |
| '00RW' | where RW != 00 | Normal memory, Outer Write-Through Transient. |
| '0100' |  | Normal memory, Outer Non-cacheable. |
| '01RW' | where RW != 00 | Normal memory, Outer Write-Back Transient. |
| '10RW' |  | Normal memory, Outer Write-Through Non-transient. |
| '11RW' |  | Normal memory, Outer Write-Back Non-transient. |

R encodes the Outer Read-Allocate policy and W encodes the Outer Write-Allocate policy.

iiii is encoded as follows:

| 'iiii' |  | Meaning |
| --- | --- | --- |
| '0000' |  | See encoding of Attr. |
| '00RW' | where RW != 00 | Normal memory, Inner Write-Through Transient. |
| '0100' |  | Normal memory, Inner Non-cacheable. |
| '01RW' | where RW != 00 | Normal memory, Inner Write-Back Transient. |
| '10RW' |  | Normal memory, Inner Write-Through Non-transient. |
| '11RW' |  | Normal memory, Inner Write-Back Non-transient. |

R encodes the Inner Read-Allocate policy and W encodes the Inner Write-Allocate policy.

In oooo and iiii, R and W are encoded as follows:

| 'R' or 'W' | Meaning |
| --- | --- |
| '0' | No Allocate. |
| '1' | Allocate. |

When FEAT_XS is implemented, stage 1 Inner Write-Back Cacheable, Outer Write-Back Cacheable memory types have the XS attribute set to 0.

If the trace buffer pointers specify virtual addresses, the memory attributes are defined by the translation tables and this field is ignored.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRBMAR_EL1

The PE might ignore a write to TRBMAR_EL1 if any of the following apply:

- [TRBLIMITR_EL1](ext-trblimitr_el1.md).E is 1 and the Trace Buffer Unit is using Self-hosted mode.
- [TRBLIMITR_EL1](ext-trblimitr_el1.md).XE is 1 and the Trace Buffer Unit is using External mode.

#### TRBMAR_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0x028` | TRBMAR_EL1 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalTraceBufferAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
