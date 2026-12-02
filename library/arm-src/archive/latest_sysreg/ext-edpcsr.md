# EDPCSR — External Debug Program Counter Sample Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edpcsr.html)

Holds a sampled instruction address value.

### Configuration

EDPCSR is in the Core power domain.

This register is present only when FEAT_PCSRv8 is implemented and FEAT_PCSRv8p2 is not implemented. Otherwise, direct accesses to EDPCSR are **RES0**.

If FEAT_Debugv8p1 is implemented, the format of this register differs depending on the value of [EDSCR](ext-edscr.md).SC2.

> FEAT_PCSRv8p2 implements the PC Sample-based Profiling Extension in the Performance Monitors registers space.

### Attributes

EDPCSR is a 64-bit register.

## Field descriptions

### SC2_0 variant when FEAT_Debugv8p1 is not implemented or EDSCR.SC2 == '0':

| Bits | Field |
| --- | --- |
| `[63:32]` | EDPCSRhi |
| `[31:0]` | EDPCSRlo |

#### EDPCSRhi, bits [63:32] (SC2_0 variant)

PC Sample high word, EDPCSRhi. If [EDVIDSR](ext-edvidsr.md).HV == 0, then this field is RAZ, otherwise bits [63:32] of the sampled instruction address value. The translation regime that EDPCSR samples can be determined from [EDVIDSR](ext-edvidsr.md).{NS,E2,E3}.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### EDPCSRlo, bits [31:0]

PC Sample low word. EDPCSRlo, bits[31:0] of the sampled instruction address value.

EDPCSRlo reads as `0xFFFFFFFF` when any of the following are true:

- The PE is in Debug state.
- PC Sample-based profiling is prohibited.

If a branch instruction has retired since the PE left reset state, then the first read of EDPCSR[31:0] is permitted but not required to return `0xFFFFFFFF`.

EDPCSRlo reads as an **UNKNOWN** value when any of the following are true:

- The PE is in reset state.
- No branch instruction has retired since the PE left reset state, Debug state, or a state where PC Sample-based Profiling is prohibited.
- No branch instruction has retired since the last read of EDPCSR[31:0].

For the cases where a read of EDPCSR[31:0] returns `0xFFFFFFFF` or an **UNKNOWN** value, the read has the side-effect of setting EDPCSRhi, [EDCIDSR](ext-edcidsr.md), and [EDVIDSR](ext-edvidsr.md) to **UNKNOWN** values.

Otherwise, a read of EDPCSR[31:0] returns bits [31:0] of the sampled instruction address value and has the side-effect of indirectly writing to EDPCSRhi, [EDCIDSR](ext-edcidsr.md), and [EDVIDSR](ext-edvidsr.md). The translation regime that EDPCSR samples can be determined from [EDVIDSR](ext-edvidsr.md).{NS,E2,E3}.

For a read of EDPCSR[31:0] from the memory-mapped interface, if [EDLSR](ext-edlsr.md).SLK == 1, meaning the **OPTIONAL** Software Lock is locked, then the side-effect of the access does not occur and EDPCSRhi, [EDCIDSR](ext-edcidsr.md), and [EDVIDSR](ext-edvidsr.md) are unchanged.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

### SC2_1 variant when FEAT_Debugv8p1 is implemented and EDSCR.SC2 == '1':

| Bits | Field |
| --- | --- |
| `[63]` | NS |
| `[62:61]` | EL |
| `[60:56]` | RES0 |
| `[55:32]` | EDPCSRhi |
| `[31:0]` | EDPCSRlo |

#### NS, bit [63]

Non-secure state sample. Indicates the Security state that is associated with the most recent EDPCSR sample or, when it is read as a single atomic 64-bit read, the current EDPCSR sample. The translation regime that EDPCSR samples can be determined from EDPCSR.{NS,EL}.

If EL3 is not implemented, this bit indicates the Effective value of SCR.NS.

| NS | Meaning |
| --- | --- |
| 0b0 | Sample is from Secure state. |
| 0b1 | Sample is from Non-secure state. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### EL, bits [62:61]

Exception level status sample. Indicates the Exception level that is associated with the most recent EDPCSR sample or, when it is read as a single atomic 64-bit read, the current EDPCSR sample. The translation regime that EDPCSR samples can be determined from EDPCSR.{NS,EL}.

| EL | Meaning |
| --- | --- |
| 0b00 | Sample is from EL0. |
| 0b01 | Sample is from EL1. |
| 0b10 | Sample is from EL2. |
| 0b11 | Sample is from EL3. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [60:56]

Reserved, **RES0**.

#### EDPCSRhi, bits [55:32] (SC2_1 variant)

PC Sample high word, EDPCSRhi. Bits [55:32] of the sampled instruction address value. The translation regime that EDPCSR samples can be determined from EDPCSR.{NS,EL}.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### EDPCSRlo, bits [31:0]

PC Sample low word. EDPCSRlo, bits[31:0] of the sampled instruction address value.

EDPCSRlo reads as `0xFFFFFFFF` when any of the following are true:

- The PE is in Debug state.
- PC Sample-based profiling is prohibited.

If a branch instruction has retired since the PE left reset state, then the first read of EDPCSR[31:0] is permitted but not required to return `0xFFFFFFFF`.

EDPCSRlo reads as an **UNKNOWN** value when any of the following are true:

- The PE is in reset state.
- No branch instruction has retired since the PE left reset state, Debug state, or a state where PC Sample-based Profiling is prohibited.
- No branch instruction has retired since the last read of EDPCSR[31:0].

For the cases where a read of EDPCSR[31:0] returns `0xFFFFFFFF` or an **UNKNOWN** value, the read has the side-effect of setting EDPCSRhi, [EDCIDSR](ext-edcidsr.md), and [EDVIDSR](ext-edvidsr.md) to **UNKNOWN** values.

Otherwise, a read of EDPCSR[31:0] returns bits [31:0] of the sampled instruction address value and has the side-effect of indirectly writing to EDPCSRhi, [EDCIDSR](ext-edcidsr.md), and [EDVIDSR](ext-edvidsr.md). The translation regime that EDPCSR samples can be determined from EDPCSR.{NS,EL}.

For a read of EDPCSR[31:0] from the memory-mapped interface, if [EDLSR](ext-edlsr.md).SLK == 1, meaning the **OPTIONAL** Software Lock is locked, then the side-effect of the access does not occur and EDPCSRhi, [EDCIDSR](ext-edcidsr.md), and [EDVIDSR](ext-edvidsr.md) are unchanged.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing EDPCSR

**IMPLEMENTATION DEFINED** extensions to external debug might make the value of this register **UNKNOWN**, see 'Permitted behavior that might make the PC Sample-based profiling registers UNKNOWN'

EDPCSR[63:32] and EDPCSR[31:0] are accessed at 32-bit memory mapped addresses that are not contiguous.

#### EDPCSR can be accessed through the external debug interface

| Component | Offset | Instance | Range |
| --- | --- | --- | --- |
| Debug | `0x0A0` | EDPCSR | 31:0 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.

| Component | Offset | Instance | Range |
| --- | --- | --- | --- |
| Debug | `0x0AC` | EDPCSR | 63:32 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
