# IRS_INT_CFGR — IRS Interrupt Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_int_cfgr.html)

Returns the configuration of the interrupt selected in [IRS_INT_SELR](irs_config_frame.irs_int_selr.md).

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.INTCFG == '1'. Otherwise, direct accesses to IRS_INT_CFGR are **RES0**.

This register reports the configuration and state for the interrupt selected by [IRS_INT_SELR](irs_config_frame.irs_int_selr.md).

This register is updated after a write that sets [IRS_INT_SELR](irs_config_frame.irs_int_selr.md).S to 1 when [IRS_INT_STATUSR](irs_config_frame.irs_int_statusr.md).{V, IDLE} is {1, 1}.

If there is an update to the interrupt configuration and state following the write that sets [IRS_INT_SELR](irs_config_frame.irs_int_selr.md).S to 1, it is **IMPLEMENTATION DEFINED** whether the old or the new configuration and state is reported in this register.

### Attributes

IRS_INT_CFGR is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:32]` | IAFFID |
| `[31:16]` | RES0 |
| `[15:11]` | Priority |
| `[10:6]` | RES0 |
| `[5]` | HM |
| `[4]` | Active |
| `[3]` | IRM |
| `[2]` | Pending |
| `[1]` | Enabled |
| `[0]` | RES0 |

#### Bits [63:48]

Reserved, **RES0**.

#### IAFFID, bits [47:32]

The interrupt Affinity value.

The number of IAFFID bits supported by the IRS is reported in [IRS_IDR1](irs_config_frame.irs_idr1.md).IAFFID_BITS.

When IRM is 1, this field is **IMPLEMENTATION DEFINED**.

#### Bits [31:16]

Reserved, **RES0**.

#### Priority, bits [15:11]

The priority of the interrupt.

#### Bits [10:6]

Reserved, **RES0**.

#### HM, bit [5]

The Handling mode of the interrupt.

| HM | Meaning |
| --- | --- |
| 0b0 | Edge |
| 0b1 | Level |

#### Active, bit [4]

The interrupt Active state.

| Active | Meaning |
| --- | --- |
| 0b0 | Inactive |
| 0b1 | Active |

Access to this field is **RO**.

#### IRM, bit [3]

Interrupt Routing mode.

| IRM | Meaning |
| --- | --- |
| 0b0 | Targeted. |
| 0b1 | 1ofN. |

#### Pending, bit [2]

The interrupt Pending state.

| Pending | Meaning |
| --- | --- |
| 0b0 | Not pending |
| 0b1 | Pending |

Access to this field is **RO**.

#### Enabled, bit [1]

The interrupt individual enable.

| Enabled | Meaning |
| --- | --- |
| 0b0 | Disabled |
| 0b1 | Enabled |

#### Bit [0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x03E8` from IRS_CONFIG_FRAME

- When IRS_INT_STATUSR.[V,IDLE] != '11', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **RO**.
