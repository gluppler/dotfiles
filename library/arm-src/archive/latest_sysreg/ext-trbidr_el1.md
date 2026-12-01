# TRBIDR_EL1 — Trace Buffer ID Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbidr_el1.html)

Describes constraints on using the Trace Buffer Unit to an external debugger.

### Configuration

External register TRBIDR_EL1 bits [63:0] are architecturally mapped to AArch64 System register [TRBIDR_EL1[63:0]](AArch64-trbidr_el1.md) when FEAT_TRBE_EXT is implemented.

TRBIDR_EL1 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBIDR_EL1 are **RES0**.

### Attributes

TRBIDR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:32]` | MaxBuffSize |
| `[31:20]` | RES0 |
| `[19:16]` | MPAM2 |
| `[15:12]` | MPAM |
| `[11:8]` | EA |
| `[7:6]` | AddrMode |
| `[5]` | F |
| `[4]` | P |
| `[3:0]` | Align |

#### Bits [63:48]

Reserved, **RES0**.

#### MaxBuffSize, bits [47:32]

Maximum supported trace buffer size. Reserved for software use.

The only permitted value is `0x0000`, indicating there is no limit to the maximum buffer size.

Reads as `0x0000`.

Access to this field is **RO**.

#### Bits [31:20]

Reserved, **RES0**.

#### MPAM2, bits [19:16] when FEAT_TRBE_EXT is implemented

FEAT_MPAMv2 extensions. Indicates Memory Partitioning and Monitoring (MPAM) support using FEAT_MPAMv2 in the Trace Buffer Unit when using External mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MPAM2 | Meaning |
| --- | --- |
| 0b0000 | FEAT_MPAMv2 is not implemented by the PE. |
| 0b0001 | FEAT_MPAMv2 is implemented by the Trace Buffer Unit, using Default physical PARTID and PMG values in External mode. |
| 0b0010 | Trace Buffer MPAM extensions implemented, using FEAT_MPAMv2. |

When FEAT_MPAMv2 is not implemented by the PE, the only permitted value is `0b0000`.

When FEAT_MPAMv2 is implemented by the PE, the value `0b0000` is not permitted.

FEAT_TRBE_MPAM implements the functionality identified by the value `0b0010`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### MPAM, bits [15:12] when FEAT_TRBE_EXT is implemented

FEAT_MPAMv0p1 or FEAT_MPAMv1p0 extensions. Indicates Memory Partitioning and Monitoring (MPAM) support using FEAT_MPAMv0p1 or FEAT_MPAMv1p0 in the Trace Buffer Unit when using External mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MPAM | Meaning |
| --- | --- |
| 0b0000 | FEAT_MPAMv0p1 and FEAT_MPAMv1p0 are not implemented by the PE. |
| 0b0001 | FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented by the Trace Buffer Unit, using Default physical PARTID and PMG values in External mode. |
| 0b0010 | Trace Buffer MPAM extensions implemented, using FEAT_MPAMv0p1 or FEAT_MPAMv1p0. |

When FEAT_MPAMv0p1 and FEAT_MPAMv1p0 are not implemented by the PE, the only permitted value is `0b0000`.

When either FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented by the PE, the value `0b0000` is not permitted.

FEAT_TRBE_MPAM implements the functionality identified by the value `0b0010`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### EA, bits [11:8]

External Abort handling. Describes how the PE manages External aborts on writes made by the Trace Buffer Unit to the trace buffer.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EA | Meaning |
| --- | --- |
| 0b0000 | Not described. |
| 0b0001 | The PE ignores External aborts on writes made by the Trace Buffer Unit. |
| 0b0010 | An External abort on a write made by the Trace Buffer Unit generates an asynchronous SError exception at the PE. |

All other values are reserved.

From Armv9.3, the value `0b0000` is not permitted.

The behavior described by this field does not apply for External aborts on a translation table walk, translation table update, or GPT walk made by the Trace Buffer Unit that are reported as MMU faults using TRBSR_ELx. For more information, see 'External aborts'.

Access to this field is **RO**.

#### AddrMode, bits [7:6]

This field reads as an **UNKNOWN** value.

#### F, bit [5]

Flag updates. Describes how address translations performed by the Trace Buffer Unit manage the Access flag and dirty state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| F | Meaning |
| --- | --- |
| 0b0 | Hardware management of the Access flag and dirty state for accesses made by the Trace Buffer Unit is always disabled for all translation stages. |
| 0b1 | Hardware management of the Access flag and dirty state for accesses made by the Trace Buffer Unit is controlled in the same way as explicit memory accesses in the trace buffer owning translation regime. |

> If hardware management of the Access flag is disabled for a stage of translation, an access to a Page or Block with the Access flag bit not set in the descriptor will generate an Access Flag fault.
>
> If hardware management of the dirty state is disabled for a stage of translation, an access to a Page or Block will ignore the Dirty Bit Modifier in the descriptor and might generate a Permission fault, depending on the values of the access permission bits in the descriptor.

From Armv9.3, the value 0 is not permitted.

Access to this field is **RO**.

#### P, bit [4]

This field reads as an **UNKNOWN** value.

#### Align, bits [3:0]

Defines the minimum alignment constraint for writes to [TRBPTR_EL1](ext-trbptr_el1.md) and [TRBTRG_EL1](ext-trbtrg_el1.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Align | Meaning |
| --- | --- |
| 0b0000 | Byte. |
| 0b0001 | Halfword. |
| 0b0010 | Word. |
| 0b0011 | Doubleword. |
| 0b0100 | 16 bytes. |
| 0b0101 | 32 bytes. |
| 0b0110 | 64 bytes. |
| 0b0111 | 128 bytes. |
| 0b1000 | 256 bytes. |
| 0b1001 | 512 bytes. |
| 0b1010 | 1KB. |
| 0b1011 | 2KB. |

All other values are reserved.

Access to this field is **RO**.

## Accessing TRBIDR_EL1

#### TRBIDR_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0x030` | TRBIDR_EL1 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalTraceBufferAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
