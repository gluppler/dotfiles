# IRS_SPI_VMR — IRS SPI VM Assignment Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_spi_vmr.html)

IRS SPI VM Assignment Register.

Allows software to read and update the VM assignment of the SPI selected by [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md).

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_SPI_VMR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_SPI_STATUSR](irs_config_frame.irs_spi_statusr.md).IDLE is 1.

Following a write to this register, [IRS_SPI_STATUSR](irs_config_frame.irs_spi_statusr.md).V is updated.

### Attributes

IRS_SPI_VMR is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | VIRT |
| `[62:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | VM_ID |

This register is updated after a write to [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md) when [IRS_SPI_STATUSR](irs_config_frame.irs_spi_statusr.md).{V, IDLE} is {1, 1}.

#### VIRT, bit [63]

Whether the SPI selected by [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md) is assigned as a virtual SPI to the VM.

| VIRT | Meaning |
| --- | --- |
| 0b0 | The SPI is not assigned to a VM. |
| 0b1 | The SPI is assigned to the VM specified by VM_ID. |

#### Bits [62:16]

Reserved, **RES0**.

#### VM_ID, bits [15:0]

Identifies the VM that the SPI selected by [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md) is assigned to.

Following a write to [IRS_SPI_SELR](irs_config_frame.irs_spi_selr.md), when IRS_SPI_VMR.VIRT is 0, this field is set to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When IRS_SPI_VMR.VIRT == '1', access to this field is **RO**.
- Otherwise, access to this field is **RW**.

## Access Instructions

When the value of VIRT in the register is 1, meaning that the selected SPI is assigned to a VM, any write that does not set VIRT to 0 is ignored.

To assign an SPI to a different VM, the SPI must first be unassigned from the old VM, and then subsequently assigned to the new VM.

Accesses to this register use the following encodings:

Accessible at offset `0x0100` from IRS_CONFIG_FRAME

- When IRS_SPI_STATUSR.[V,IDLE] != '11', accesses to this register are **UNKNOWN/WI**.
- When !IsSPIDVISupported(IRS_SPI_SELR.ID), accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RW**.
