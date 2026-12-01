# ITS_TRANSLATE_FRAME — ITS translate register frame

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_translate_frame.html)

Contains translate registers used to generate translated interrupts for an ITS Domain.

One or more ITS translate register frames are present for each supported ITS Domain.

Arm strongly recommends that translate register frame is not accessible by PEs. This is because a write to an translate register may require the ITS access to memory, leading to in-out dependencies than can potentially lead to deadlocks in the system. The translate register frames may be mapped in stage 2 translation tables shared between an SMMU and a PE, and software in a VM may perform an access to any of the mapped translate register frames. If the translate register frames are not accessible by PEs, the behavior on an attempted access from a PE is **IMPLEMENTATION DEFINED** and is likely to result in an External abort. If the translate register frames are accessible by PEs, writes from each PE must use a unique DeviceID that cannot spoof a write originating from a different PE or requesting device.

Each translate register frame is only accessible in the PAS associated with the ITS Domain.

The base address of each translate register frame is distinct from addresses of registers accessible in any other PAS.

The base address of each translate register frame is aligned to 64KB.

### Configuration

This block is present only when FEAT_GICv5_EXT is implemented.

### Attributes

ITS_TRANSLATE_FRAME is a block of size: 64KB

## Contents

| Offset | Name | Accessor condition | Register condition | Most permissive access |
| --- | --- | --- | --- | --- |
| `0x0000` | [ITS_TRANSLATER](its_translate_frame.its_translater.md) | - | - | WO |
| `0x0008` | [ITS_RL_TRANSLATER](its_translate_frame.its_rl_translater.md) | - | - | WO |

Direct accesses to other offsets in this block are **RAZ/WI**.
