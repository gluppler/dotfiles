# IWB_CONFIG_FRAME — IWB configuration registers frame

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/iwb_config_frame.html)

Contains control registers for an IWB.

The base address is aligned to 64KB.

Access to this register frame in a PAS associated with an unimplemented Interrupt Domain is **CONSTRAINED UNPREDICTABLE** with a choice of:

- The access is RAZ/WI
- The access is made to an implemented Interrupt Domain as follows:
  - An access in the Realm PAS is translated to an access in the Non-secure Interrupt Domain
  - An access in the Secure PAS is translated to an access in the Non-secure Interrupt Domain
  - An access in the Root PAS is translated to an access in the MPPAS of the IWB

### Configuration

This block is present only when FEAT_GICv5_EXT is implemented.

### Attributes

IWB_CONFIG_FRAME is a block of size: 64KB

## Contents

| Offset | Name | Accessor condition | Register condition | Most permissive access |
| --- | --- | --- | --- | --- |
| `0x0000` | [IWB_IDR0](iwb_config_frame.iwb_idr0.md) | - | - | RO |
| `0x0040` | [IWB_IIDR](iwb_config_frame.iwb_iidr.md) | - | - | RO |
| `0x0044` | [IWB_AIDR](iwb_config_frame.iwb_aidr.md) | - | - | RO |
| `0x0080` | [IWB_CR0](iwb_config_frame.iwb_cr0.md) | - | - | RW |
| `0x00C0` | [IWB_WENABLE_STATUSR](iwb_config_frame.iwb_wenable_statusr.md) | - | - | RO |
| `0x00C4` | [IWB_WDOMAIN_STATUSR](iwb_config_frame.iwb_wdomain_statusr.md) | - | - | RO |
| `0x00C8` | [IWB_WRESAMPLER](iwb_config_frame.iwb_wresampler.md) | - | - | WO |
| `0x0E00 + (4 * n) for n in 63:0` | - | - | - | ImplementationDefined |
| `0x2000 + (4 * n) for n in 2047:0` | [IWB_WENABLER\<n\>](iwb_config_frame.iwb_wenablern.md) | - | - | RW |
| `0x4000 + (4 * n) for n in 2047:0` | [IWB_WTMR\<n\>](iwb_config_frame.iwb_wtmrn.md) | - | - | RW |
| `0x8000 + (4 * n) for n in 4095:0` | [IWB_WDOMAINR\<n\>](iwb_config_frame.iwb_wdomainrn.md) | - | - | RW |

Direct accesses to other offsets in this block are **RES0**.
