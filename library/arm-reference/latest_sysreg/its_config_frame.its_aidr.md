# ITS_AIDR — ITS Architecture Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_aidr.html)

ITS Architecture Identification Register. Identifies the GIC architecture version to which the implementation conforms.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_AIDR are **RES0**.

### Attributes

ITS_AIDR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:12]` | RES0 |
| `[11:8]` | Component |
| `[7:4]` | ArchMajorRev |
| `[3:0]` | ArchMinorRev |

#### Bits [31:12]

Reserved, **RES0**.

#### Component, bits [11:8]

GIC component

| Component | Meaning |
| --- | --- |
| 0b0000 | IRS |
| 0b0001 | ITS |
| 0b0010 | IWB |

#### ArchMajorRev, bits [7:4]

Major Architecture revision.

| ArchMajorRev | Meaning |
| --- | --- |
| 0b0000 | GICv5.x |

#### ArchMinorRev, bits [3:0]

Minor Architecture revision.

| ArchMinorRev | Meaning |
| --- | --- |
| 0b0000 | GICv5.0 |

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0044` from ITS_CONFIG_FRAME

Accesses to this register are **RO**.
