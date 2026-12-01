# EDECCR — External Debug Exception Catch Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edeccr.html)

Controls Exception Catch debug events. For more information, see 'Exception Catch debug event'.

### Configuration

External register EDECCR bits [31:0] are architecturally mapped to AArch64 System register [OSECCR_EL1[31:0]](AArch64-oseccr_el1.md).

External register EDECCR bits [31:0] are architecturally mapped to AArch32 System register [DBGOSECCR[31:0]](AArch32-dbgoseccr.md).

EDECCR is in the Core power domain.

### Attributes

EDECCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:23]` | RES0 |
| `[22]` | RLR2 |
| `[21]` | RLR1 |
| `[20]` | RLR0 |
| `[19]` | RES0 |
| `[18]` | RLE2 |
| `[17]` | RLE1 |
| `[16]` | RLE0 |
| `[15]` | NSR3 |
| `[14]` | NSR2 |
| `[13]` | NSR1 |
| `[12]` | NSR0 |
| `[11]` | SR3 |
| `[10]` | SR2 |
| `[9]` | SR1 |
| `[8]` | SR0 |
| `[7]` | NSE3 |
| `[6]` | NSE2 |
| `[5]` | NSE1 |
| `[4]` | NSE0 |
| `[3]` | SE3 |
| `[2]` | SE2 |
| `[1]` | SE1 |
| `[0]` | SE0 |

#### Bits [31:23]

Reserved, **RES0**.

#### RLR2, bit [22] when FEAT_RME is implemented

Controls exception catch on exception return to Realm EL2 in conjunction with EDECCR.RLE2.

| RLR2 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.RLE2 is 0, then Exception Catch debug events are disabled for Realm EL2.<br>If EDECCR.RLE2 is 1, then Exception Catch debug events are enabled for exception entry and exception return to Realm EL2. |
| 0b1 | If EDECCR.RLE2 is 0, then Exception Catch debug events are enabled for exception returns to Realm EL2.<br>If EDECCR.RLE2 is 1, then Exception Catch debug events are enabled for exception entry to Realm EL2. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### RLR1, bit [21] when FEAT_RME is implemented

Controls exception catch on exception return to Realm EL1 in conjunction with EDECCR.RLE1.

| RLR1 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.RLE1 is 0, then Exception Catch debug events are disabled for Realm EL1.<br>If EDECCR.RLE1 is 1, then Exception Catch debug events are enabled for exception entry and exception return to Realm EL1. |
| 0b1 | If EDECCR.RLE1 is 0, then Exception Catch debug events are enabled for exception returns to Realm EL1.<br>If EDECCR.RLE1 is 1, then Exception Catch debug events are enabled for exception entry to Realm EL1. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### RLR0, bit [20] when FEAT_RME is implemented

Controls exception catch on exception return to Realm EL0.

| RLR0 | Meaning |
| --- | --- |
| 0b0 | Exception Catch debug events are disabled for Realm EL0. |
| 0b1 | Exception Catch debug events are enabled for exception returns to Realm EL0. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bit [19]

Reserved, **RES0**.

#### RLE2, bit [18] when FEAT_RME is implemented

Controls exception catch on exception entry to Realm EL2. Also controls exception catch on exception return to Realm EL2 in conjunction with EDECCR.RLR2.

| RLE2 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.RLR2 is 0, then Exception Catch debug events are disabled for Realm EL2.<br>If EDECCR.RLR2 is 1, then Exception Catch debug events are enabled for exception returns to Realm EL2. |
| 0b1 | If EDECCR.RLR2 is 0, then Exception Catch debug events are enabled for exception entry and exception return to Realm EL2.<br>If EDECCR.RLR2 is 1, then Exception Catch debug events are enabled for exception entry to Realm EL2. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### RLE1, bit [17] when FEAT_RME is implemented

Controls exception catch on exception entry to Realm EL1. Also controls exception catch on exception return to Realm EL1 in conjunction with EDECCR.RLR1.

| RLE1 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.RLR1 is 0, then Exception Catch debug events are disabled for Realm EL1.<br>If EDECCR.RLR1 is 1, then Exception Catch debug events are enabled for exception returns to Realm EL1. |
| 0b1 | If EDECCR.RLR1 is 0, then Exception Catch debug events are enabled for exception entry and exception return to Realm EL1.<br>If EDECCR.RLR1 is 1, then Exception Catch debug events are enabled for exception entry to Realm EL1. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### RLE0, bit [16]

Access to this field is ****RES0****.

#### NSR3, bit [15]

Access to this field is ****RES0****.

#### NSR2, bit [14] when FEAT_Debugv8p2 is implemented and Non-secure EL2 is implemented

Controls exception catch on exception return to Non-secure EL2 in conjunction with EDECCR.NSE2.

| NSR2 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.NSE2 is 0, then Exception Catch debug events are disabled for Non-secure EL2.<br>If EDECCR.NSE2 is 1, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Non-secure EL2. |
| 0b1 | If EDECCR.NSE2 is 0, then Exception Catch debug events are enabled for exception returns to Non-secure EL2.<br>If EDECCR.NSE2 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Non-secure EL2. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### NSR1, bit [13] when FEAT_Debugv8p2 is implemented and Non-secure EL1 is implemented

Controls exception catch on exception return to Non-secure EL1 in conjunction with EDECCR.NSE1.

| NSR1 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.NSE1 is 0, then Exception Catch debug events are disabled for Non-secure EL1.<br>If EDECCR.NSE1 is 1, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Non-secure EL1. |
| 0b1 | If EDECCR.NSE1 is 0, then Exception Catch debug events are enabled for exception returns to Non-secure EL1.<br>If EDECCR.NSE1 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Non-secure EL1. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### NSR0, bit [12] when FEAT_Debugv8p2 is implemented and Non-secure EL0 is implemented

Controls exception catch on exception return to Non-secure EL0.

| NSR0 | Meaning |
| --- | --- |
| 0b0 | Exception Catch debug events are disabled for Non-secure EL0. |
| 0b1 | Exception Catch debug events are enabled for exception returns to Non-secure EL0. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### SR3, bit [11] when FEAT_Debugv8p2 is implemented and EL3 is implemented

Controls exception catch on exception return to EL3 in conjunction with EDECCR.SE3.

| SR3 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.SE3 is 0, then Exception Catch debug events are disabled for EL3.<br>If EDECCR.SE3 is 1, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to EL3. |
| 0b1 | If EDECCR.SE3 is 0, then Exception Catch debug events are enabled for exception returns to EL3.<br>If EDECCR.SE3 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to EL3. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### SR2, bit [10] when FEAT_Debugv8p2 is implemented and FEAT_SEL2 is implemented

Controls exception catch on exception return to Secure EL2 in conjunction with EDECCR.SE2.

| SR2 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.SE2 is 0, then Exception Catch debug events are disabled for Secure EL2.<br>If EDECCR.SE2 is 1, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Secure EL2. |
| 0b1 | If EDECCR.SE2 is 0, then Exception Catch debug events are enabled for exception returns to Secure EL2.<br>If EDECCR.SE2 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Secure EL2. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### SR1, bit [9] when FEAT_Debugv8p2 is implemented and Secure EL1 is implemented

Controls exception catch on exception return to Secure EL1 in conjunction with EDECCR.SE1.

| SR1 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.SE1 is 0, then Exception Catch debug events are disabled for Secure EL1.<br>If EDECCR.SE1 is 1, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Secure EL1. |
| 0b1 | If EDECCR.SE1 is 0, then Exception Catch debug events are enabled for exception returns to Secure EL1.<br>If EDECCR.SE1 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Secure EL1. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### SR0, bit [8] when FEAT_Debugv8p2 is implemented and Secure EL0 is implemented

Controls exception catch on exception return to Secure EL0.

| SR0 | Meaning |
| --- | --- |
| 0b0 | Exception Catch debug events are disabled for Secure EL0. |
| 0b1 | Exception Catch debug events are enabled for exception returns to Secure EL0. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### NSE3, bit [7]

Access to this field is ****RES0****.

#### NSE2, bit [6] when FEAT_Debugv8p2 is implemented and Non-secure EL2 is implemented

Controls exception catch on exception entry to Non-secure EL2. Also controls exception catch on exception return to Non-secure EL2 in conjunction with EDECCR.NSR2.

| NSE2 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.NSR2 is 0, then Exception Catch debug events are disabled for Non-secure EL2.<br>If EDECCR.NSR2 is 1, then Exception Catch debug events are enabled for exception returns to Non-secure EL2. |
| 0b1 | If EDECCR.NSR2 is 0, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Non-secure EL2.<br>If EDECCR.NSR2 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Non-secure EL2. |

> It is **IMPLEMENTATION DEFINED** whether a reset entry to an Exception level will generate an Exception Catch debug event.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### when Non-secure EL2 is implemented

Coarse-grained exception catch for Non-secure EL2. Controls Exception Catch debug events for Non-secure EL2.

| NSE2 | Meaning |
| --- | --- |
| 0b0 | Exception Catch debug events are disabled for Non-secure EL2. |
| 0b1 | Exception Catch debug events are enabled for Non-secure EL2. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### NSE1, bit [5] when FEAT_Debugv8p2 is implemented and Non-secure EL1 is implemented

Controls exception catch on exception entry to Non-secure EL1. Also controls exception catch on exception return to Non-secure EL1 in conjunction with EDECCR.NSR1.

| NSE1 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.NSR1 is 0, then Exception Catch debug events are disabled for Non-secure EL1.<br>If EDECCR.NSR1 is 1, then Exception Catch debug events are enabled for exception returns to Non-secure EL1. |
| 0b1 | If EDECCR.NSR1 is 0, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Non-secure EL1.<br>If EDECCR.NSR1 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Non-secure EL1. |

> It is **IMPLEMENTATION DEFINED** whether a reset entry to an Exception level will generate an Exception Catch debug event.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### when Non-secure EL1 is implemented

Coarse-grained exception catch for Non-secure EL1. Controls Exception Catch debug events for Non-secure EL1.

| NSE1 | Meaning |
| --- | --- |
| 0b0 | Exception Catch debug events are disabled for Non-secure EL1. |
| 0b1 | Exception Catch debug events are enabled for Non-secure EL1. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### NSE0, bit [4]

Access to this field is ****RES0****.

#### SE3, bit [3] when FEAT_Debugv8p2 is implemented and EL3 is implemented

Controls exception catch on exception entry to EL3. Also controls exception catch on exception return to EL3 in conjunction with EDECCR.SR3.

| SE3 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.SR3 is 0, then Exception Catch debug events are disabled for EL3.<br>If EDECCR.SR3 is 1, then Exception Catch debug events are enabled for exception returns to EL3. |
| 0b1 | If EDECCR.SR3 is 0, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to EL3.<br>If EDECCR.SR3 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to EL3. |

> It is **IMPLEMENTATION DEFINED** whether a reset entry to an Exception level will generate an Exception Catch debug event.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### when FEAT_Debugv8p2 is not implemented and EL3 is implemented

Coarse-grained exception catch for EL3. Controls Exception Catch debug events for EL3.

| SE3 | Meaning |
| --- | --- |
| 0b0 | Exception Catch debug events are disabled for EL3. |
| 0b1 | Exception Catch debug events are enabled for EL3. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### SE2, bit [2] when FEAT_Debugv8p2 is implemented and FEAT_SEL2 is implemented

Controls exception catch on exception entry to Secure EL2. Also controls exception catch on exception return to Secure EL2 in conjunction with EDECCR.SR2.

| SE2 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.SR2 is 0, then Exception Catch debug events are disabled for Secure EL2.<br>If EDECCR.SR2 is 1, then Exception Catch debug events are enabled for exception returns to Secure EL2. |
| 0b1 | If EDECCR.SR2 is 0, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Secure EL2.<br>If EDECCR.SR2 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Secure EL2. |

> It is **IMPLEMENTATION DEFINED** whether a reset entry to an Exception level will generate an Exception Catch debug event.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### SE1, bit [1] when FEAT_Debugv8p2 is implemented and Secure EL1 is implemented

Controls exception catch on exception entry to Secure EL1. Also controls exception catch on exception return to Secure EL1 in conjunction with EDECCR.SR1.

| SE1 | Meaning |
| --- | --- |
| 0b0 | If EDECCR.SR1 is 0, then Exception Catch debug events are disabled for Secure EL1.<br>If EDECCR.SR1 is 1, then Exception Catch debug events are enabled for exception returns to Secure EL1. |
| 0b1 | If EDECCR.SR1 is 0, then Exception Catch debug events are enabled for exception entry, reset entry, and exception return to Secure EL1.<br>If EDECCR.SR1 is 1, then Exception Catch debug events are enabled for exception entry and reset entry to Secure EL1. |

> It is **IMPLEMENTATION DEFINED** whether a reset entry to an Exception level will generate an Exception Catch debug event.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### when Secure EL1 is implemented

Coarse-grained exception catch for Secure EL1. Controls Exception Catch debug events for Secure EL1.

| SE1 | Meaning |
| --- | --- |
| 0b0 | Exception Catch debug events are disabled for Secure EL1. |
| 0b1 | Exception Catch debug events are enabled for Secure EL1. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### SE0, bit [0]

Access to this field is ****RES0****.

## Accessing EDECCR

#### EDECCR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0x098` | EDECCR |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
