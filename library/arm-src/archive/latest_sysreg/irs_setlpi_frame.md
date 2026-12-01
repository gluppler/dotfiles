# IRS_SETLPI_FRAME — IRS SETLPI register frame

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_setlpi_frame.html)

Contains the IRS_SETLPIR register used to generate a SET_EDGE message for an LPI without going through an ITS.

An IRS SETLPI register frame is present for each supported Interrupt Domain on each IRS where IRS_IDR0.SETLPI is 1.

Arm strongly recommends that this register frame is not accessible by PEs. This is because a write to this register can require the IRS access to memory, leading to in-out dependencies than can potentially lead to deadlocks in the system. If this register frame is not accessible by PEs, the behavior on an attempted access from a PE is **IMPLEMENTATION DEFINED** and is likely to result in an External abort.

This register frame is only accessible in the PAS associated with the Interrupt Domain.

The base address is distinct from addresses of registers accessible in any other PAS.

The base address is aligned to 64KB.

### Configuration

This block is present only when IRS_IDR0.SETLPI == '1' and FEAT_GICv5_EXT is implemented.

### Attributes

IRS_SETLPI_FRAME is a block of size: 64KB

## Contents

| Offset | Name | Accessor condition | Register condition | Most permissive access |
| --- | --- | --- | --- | --- |
| `0x0000` | [IRS_SETLPIR](irs_setlpi_frame.irs_setlpir.md) | - | - | WO |

Direct accesses to other offsets in this block are **RAZ/WI**.
