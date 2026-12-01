# ERRIMPDEF<m>, n = 0 - 191 — IMPLEMENTATION DEFINED Register <m>

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errimpdefm.html)

**IMPLEMENTATION DEFINED** RAS extensions.

### Configuration

This register is present only when FEAT_RASSA_PFG is not implemented by any error record in the group, FEAT_RASSA_PFG_GRP is not implemented, ((FEAT_RASSA_4KB_GRP is implemented and UInt(ERRDEVID.NUM) <= 32), or (FEAT_RASSA_16KB_GRP is implemented and UInt(ERRDEVID.NUM) <= 128), or (FEAT_RASSA_64KB_GRP is implemented and UInt(ERRDEVID.NUM) <= 512)), and an implementation implements ERRIMPDEF\<m\>. Otherwise, direct accesses to ERRIMPDEF\<m\> are **RES0**.

### Attributes

ERRIMPDEF\<m\> is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED**.

## Accessing ERRIMPDEF<m>

This section shows the offset of ERRIMPDEF\<m\> when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRIMPDEF\<m\>.

#### ERRIMPDEF<m> can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0x800` + (8 * m) | ERRIMPDEF\<m\> |

Accesses to this register are **RW**.
