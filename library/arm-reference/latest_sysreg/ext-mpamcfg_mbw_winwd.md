# MPAMCFG_MBW_WINWD — MPAM Memory Bandwidth Partitioning Window Width Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamcfg_mbw_winwd.html)

MPAMCFG_MBW_WINWD is a 32-bit register that shows and sets the value of the window width for the PARTID in [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).

### Configuration

The power domain of MPAMCFG_MBW_WINWD is **IMPLEMENTATION DEFINED**.

This register is present only when (FEAT_MPAMv0p1 is implemented, or FEAT_MPAMv1p0 is implemented, or FEAT_MPAMv2_MSC is implemented) and MPAMF_IDR.HAS_MBW_PART == '1'. Otherwise, direct accesses to MPAMCFG_MBW_WINWD are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, the control settings accessed are those of the resource instance currently selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS and the PARTID selected by MPAMCFG_PART_SEL.PARTID_SEL.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented, then the following sentences apply:

- MPAMCFG_MBW_WINWD_s reads and controls the bandwidth control window width for the Secure PARTID selected by the Secure instance of [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).
- MPAMCFG_MBW_WINWD_ns reads and controls the bandwidth control window width for the Non-secure PARTID selected by the Non-secure instance of [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).
- If FEAT_RME is implemented, then the following statements also apply:
  - MPAMCFG_MBW_WINWD_rt reads and controls the bandwidth control window width for the Root PARTID selected by the Root instance of [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).
  - MPAMCFG_MBW_WINWD_rl reads and controls the bandwidth control window width for the Real PARTID selected by the Realm instance of [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).

MPAMCFG_MBW_WINWD is read-only if [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md).WINDWR == 0, and the window width is set by the hardware, even if variable.

MPAMCFG_MBW_WINWD is read/write if [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md).WINDWR == 1, permitting configuration of the window width for each PARTID independently on hardware that supports this functionality.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMCFG_MBW_WINWD is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:8]` | US_INT |
| `[7:0]` | US_FRAC |

#### Bits [31:24]

Reserved, **RES0**.

#### US_INT, bits [23:8]

Window width, integer microseconds.

This field reads (and sets) the integer part of the window width in microseconds for the PARTID selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).

#### US_FRAC, bits [7:0]

Window width, fractional microseconds.

This field reads (and sets) the fractional part of the window width in microseconds for the PARTID selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).

## Accessing MPAMCFG_MBW_WINWD

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MPAMCFG_MBW_WINWD_s must only be accessible from the Secure MPAM feature page.
- MPAMCFG_MBW_WINWD_ns must only be accessible from the Non-secure MPAM feature page.
- MPAMCFG_MBW_WINWD_rt must only be accessible from the Root MPAM feature page.
- MPAMCFG_MBW_WINWD_rl must only be accessible from the Realm MPAM feature page.
- MPAMCFG_MBW_WINWD_s, MPAMCFG_MBW_WINWD_ns, MPAMCFG_MBW_WINWD_rt, and MPAMCFG_MBW_WINWD_rl must be separate registers:
- The Secure instance (MPAMCFG_MBW_WINWD_s) accesses the window width used for Secure PARTIDs.
- The Non-secure instance (MPAMCFG_MBW_WINWD_ns) accesses the window width used for Non-secure PARTIDs.
- The Root instance (MPAMCFG_MBW_WINWD_rt) accesses the window width used for Root PARTIDs.
- The Realm instance (MPAMCFG_MBW_WINWD_rl) accesses the window width used for Realm PARTIDs.

When RIS is implemented, loads and stores to MPAMCFG_MBW_WINWD access the window width configuration settings for the bandwidth resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS and the PARTID selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).PARTID_SEL.

When RIS is not implemented, loads and stores to MPAMCFG_MBW_WINWD access the window width configuration settings for the PARTID selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).PARTID_SEL.

When PARTID narrowing is implemented, loads and stores to MPAMCFG_MBW_WINWD access the window width configuration settings for the internal PARTID selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).PARTID_SEL, and [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).INTERNAL must be 1.

When PARTID narrowing is not implemented, loads and stores to MPAMCFG_MBW_WINWD access the window width configuration settings for the request PARTID selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).PARTID_SEL, and [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).INTERNAL must be 0.

#### MPAMCFG_MBW_WINWD can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0220` | MPAMCFG_MBW_WINWD_s |

Accessible as follows:

- When (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented) and MPAMF_MBW_IDR.WINDWR == '0', accesses to this register are **RO**.
- When (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented) and MPAMF_MBW_IDR.WINDWR == '1', accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0220` | MPAMCFG_MBW_WINWD_ns |

Accessible as follows:

- When (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented) and MPAMF_MBW_IDR.WINDWR == '0', accesses to this register are **RO**.
- When (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented) and MPAMF_MBW_IDR.WINDWR == '1', accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0220` | MPAMCFG_MBW_WINWD_rt |

Accessible as follows:

- When FEAT_RME is implemented and MPAMF_MBW_IDR.WINDWR == '0', accesses to this register are **RO**.
- When FEAT_RME is implemented and MPAMF_MBW_IDR.WINDWR == '1', accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0220` | MPAMCFG_MBW_WINWD_rl |

Accessible as follows:

- When FEAT_RME is implemented and MPAMF_MBW_IDR.WINDWR == '0', accesses to this register are **RO**.
- When FEAT_RME is implemented and MPAMF_MBW_IDR.WINDWR == '1', accesses to this register are **RW**.
