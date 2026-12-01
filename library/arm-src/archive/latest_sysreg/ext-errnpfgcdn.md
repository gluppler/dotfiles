# ERR<n>PFGCDN, n = 0 - 65534 — Error Record <n> Pseudo-fault Generation Countdown Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errnpfgcdn.html)

Generates one of the errors enabled in the corresponding [ERR\<n\>PFGCTL](ext-errnpfgctl.md) register.

### Configuration

This register is present only when error record n is implemented, the node that owns error record n implements the Common Fault Injection Model Extension, and error record n is the first error record in the node. Otherwise, direct accesses to ERR\<n\>PFGCDN are **RES0**.

[ERR\<n\>FR](ext-errnfr.md) describes the features implemented by the node.

### Attributes

ERR\<n\>PFGCDN is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | CDN |

#### Bits [63:32]

Reserved, **RES0**.

#### CDN, bits [31:0]

Countdown value.

This field is copied to Error Generation Counter when either:

- Software writes 1 to [ERR\<n\>PFGCTL](ext-errnpfgctl.md).CDNEN.
- The Error Generation Counter decrements to zero and [ERR\<n\>PFGCTL](ext-errnpfgctl.md).R is 1.

While [ERR\<n\>PFGCTL](ext-errnpfgctl.md).CDNEN is 1 and the Error Generation Counter is nonzero, the counter decrements by 1 for each cycle at an **IMPLEMENTATION DEFINED** clock rate. When the counter reaches zero, one of the errors enabled in the [ERR\<n\>PFGCTL](ext-errnpfgctl.md) register is generated.

> The current Error Generation Counter value is not visible to software.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing ERR<n>PFGCDN

This section shows the offset of ERR\<n\>PFGCDN in an error record group when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, or ERR\<n\>PFGCDN is accessed in a fault injection group, see RAS memory-mapped error record groups for the offset of ERR\<n\>PFGCDN.

#### ERR<n>PFGCDN can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0x810` + (64 * n) | ERR\<n\>PFGCDN |

Accesses to this register are **RW**.
