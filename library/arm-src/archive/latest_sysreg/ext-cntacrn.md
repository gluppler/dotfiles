# CNTACR<n>, n = 0 - 7 — Counter-timer Access Control Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cntacrn.html)

Provides top-level access controls for the elements of a timer frame. CNTACR\<n\> provides the controls for frame CNTBaseN.

In addition to the CNTACR\<n\> control:

- [CNTNSAR](ext-cntnsar.md) controls whether CNTACR\<n\> is accessible by Non-secure accesses.
- If frame CNTEL0BaseN is implemented, the [CNTEL0ACR](ext-cntel0acr.md) in frame CNTBaseN provides additional control of accesses to frame CNTEL0BaseN.

### Configuration

It is **IMPLEMENTATION DEFINED** whether CNTACR\<n\> is implemented in the Core power domain or in the Debug power domain.

For more information, see 'Power and reset domains for the system level implementation of the Generic Timer'.

Implemented only if the value of [CNTTIDR](ext-cnttidr.md).Frame\<n\> is 1.

An implementation of the counters might not provide configurable access to some or all of the features. In this case, the associated field in the CNTACR\<n\> register is:

- RAZ/WI if access is always denied.
- RAO/WI if access is always permitted.

### Attributes

CNTACR\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:6]` | RES0 |
| `[5]` | RWPT |
| `[4]` | RWVT |
| `[3]` | RVOFF |
| `[2]` | RFRQ |
| `[1]` | RVCT |
| `[0]` | RPCT |

#### Bits [31:6]

Reserved, **RES0**.

#### RWPT, bit [5]

Read/write access to the EL1 Physical Timer registers [CNTP_CVAL](ext-cntp_cval.md), [CNTP_TVAL](ext-cntp_tval.md), and [CNTP_CTL](ext-cntp_ctl.md), in frame \<n\>.

| RWPT | Meaning |
| --- | --- |
| 0b0 | No access to the EL1 Physical Timer registers in frame \<n\>. The registers are **RES0**. |
| 0b1 | Read/write access to the EL1 Physical Timer registers in frame \<n\>. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

#### RWVT, bit [4]

Read/write access to the Virtual Timer register [CNTV_CVAL](ext-cntv_cval.md), [CNTV_TVAL](ext-cntv_tval.md), and [CNTV_CTL](ext-cntv_ctl.md), in frame \<n\>.

| RWVT | Meaning |
| --- | --- |
| 0b0 | No access to the Virtual Timer registers in frame \<n\>. The registers are **RES0**. |
| 0b1 | Read/write access to the Virtual Timer registers in frame \<n\>. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

#### RVOFF, bit [3]

Read-only access to [CNTVOFF](ext-cntvoff.md), in frame \<n\>.

| RVOFF | Meaning |
| --- | --- |
| 0b0 | No access to [CNTVOFF](ext-cntvoff.md) in frame \<n\>. The register is **RES0**. |
| 0b1 | Read-only access to [CNTVOFF](ext-cntvoff.md) in frame \<n\>. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

#### RFRQ, bit [2]

Read-only access to [CNTFRQ](ext-cntfrq.md), in frame \<n\>.

| RFRQ | Meaning |
| --- | --- |
| 0b0 | No access to [CNTFRQ](ext-cntfrq.md) in frame \<n\>. The register is **RES0**. |
| 0b1 | Read-only access to [CNTFRQ](ext-cntfrq.md) in frame \<n\>. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

#### RVCT, bit [1]

Read-only access to [CNTVCT](ext-cntvct.md), in frame \<n\>.

| RVCT | Meaning |
| --- | --- |
| 0b0 | No access to [CNTVCT](ext-cntvct.md) in frame \<n\>. The register is **RES0**. |
| 0b1 | Read-only access to [CNTVCT](ext-cntvct.md) in frame \<n\>. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

#### RPCT, bit [0]

Read-only access to [CNTPCT](ext-cntpct.md), in frame \<n\>.

| RPCT | Meaning |
| --- | --- |
| 0b0 | No access to [CNTPCT](ext-cntpct.md) in frame \<n\>. The register is **RES0**. |
| 0b1 | Read-only access to [CNTPCT](ext-cntpct.md) in frame \<n\>. |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing CNTACR<n>

In a system that supports the Realm Management Extension, [CNTNSAR](ext-cntnsar.md).NS\<n\> describes how these registers can be accessed by Root or Realm accesses.

In a system that recognizes two Security states:

- CNTACR\<n\> is always accessible by Secure accesses.
- [CNTNSAR](ext-cntnsar.md).NS\<n\> determines whether CNTACR\<n\> is accessible by Non-secure accesses.

#### CNTACR<n> can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| Timer | CNTCTLBase | `0x040` + (4 * n) | CNTACR\<n\> |

Accesses to this register are **RW**.
