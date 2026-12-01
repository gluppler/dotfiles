# ITS_MEC_IDR — ITS MEC Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_mec_idr.html)

ITS MEC Identification Register. Contains read-only fields with information about the ITS support for MEC.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and (ITS_IDR0.INT_DOM == '11' and ITS_IDR0.MEC == '1'). Otherwise, direct accesses to ITS_MEC_IDR are **RES0**.

### Attributes

ITS_MEC_IDR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:4]` | RES0 |
| `[3:0]` | MECIDSIZE |

#### Bits [31:4]

Reserved, **RES0**.

#### MECIDSIZE, bits [3:0] when ITS_IDR0.MEC == '1'

The number of bits minus one of MECID supported by the ITS.

The maximum permitted value is `0xF` which indicates a MECID width of 16 bits.

The value `0x0` is a valid encoding and indicates that one bit of MECID is supported.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x01C0` from ITS_CONFIG_FRAME

Accesses to this register are **RO**.
