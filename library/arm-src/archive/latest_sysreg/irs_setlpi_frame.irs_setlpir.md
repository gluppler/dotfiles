# IRS_SETLPIR — IRS SET LPI Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_setlpi_frame.irs_setlpir.html)

IRS SETLPI Register.

A write to this register generates a SET_EDGE message for the LPI ID specified as part of the write.

### Configuration

This register is present only when IRS_IDR0.SETLPI == '1' and FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_SETLPIR are **RAZ/WI**.

### Attributes

IRS_SETLPIR is a 32-bit register.

This register is part of the [IRS_SETLPI_FRAME](irs_setlpi_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:0]` | ID |

#### Bits [31:24]

Reserved, **RES0**.

#### ID, bits [23:0]

Bits[23:0] of the LPI INTID.ID to set generate a SET_EDGE message for.

If unimplemented upper bits of the INTID.ID are not zero, it is **IMPLEMENTATION DEFINED** whether the upper bits are treated as 0 or the interrupt message is ignored by the IRS.

## Access Instructions

Writes to this register are ignored if the IRS is not enabled for the Interrupt Domain.

Accesses to this register use the following encodings:

Accessible at offset `0x0000` from IRS_SETLPI_FRAME

Accesses to this register are **WO**.
