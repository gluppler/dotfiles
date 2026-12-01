# VPIDR — Virtualization Processor ID Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-vpidr.html)

Holds the value of the Virtualization Processor ID. This is the value returned by Non-secure EL1 reads of [MIDR](AArch32-midr.md).

### Configuration

AArch32 System register VPIDR bits [31:0] are architecturally mapped to AArch64 System register [VPIDR_EL2[31:0]](AArch64-vpidr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to VPIDR are **UNDEFINED**.

If EL2 is not implemented but EL3 is implemented, this register takes the value of the [MIDR](AArch32-midr.md).

### Attributes

VPIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | Implementer |
| `[23:20]` | Variant |
| `[19:16]` | Architecture |
| `[15:4]` | PartNum |
| `[3:0]` | Revision |

#### Implementer, bits [31:24]

The Implementer code. This field must hold an implementer code that has been assigned by Arm.

| Implementer | Meaning |
| --- | --- |
| 0x00 | Reserved for software use. |
| 0x41 | Arm Limited. |
| 0x42 | Broadcom Corporation. |
| 0x43 | Cavium Inc. |
| 0x44 | Digital Equipment Corporation. |
| 0x46 | Fujitsu Ltd. |
| 0x49 | Infineon Technologies AG. |
| 0x4D | Motorola or Freescale Semiconductor Inc. |
| 0x4E | NVIDIA Corporation. |
| 0x50 | Applied Micro Circuits Corporation. |
| 0x51 | Qualcomm Inc. |
| 0x56 | Marvell International Ltd. |
| 0x69 | Intel Corporation. |
| 0xC0 | Ampere Computing. |

Arm can assign codes that are not published in this manual. All values not assigned by Arm are reserved and must not be used.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to the value in [MIDR](AArch32-midr.md).Implementer.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Variant, bits [23:20]

An **IMPLEMENTATION DEFINED** variant number. Typically, this field is used to distinguish between different product variants, or major revisions of a product.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to the value in [MIDR](AArch32-midr.md).Variant.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Architecture, bits [19:16]

Architecture version.

| Architecture | Meaning |
| --- | --- |
| 0b0001 | Armv4. |
| 0b0010 | Armv4T. |
| 0b0011 | Armv5 (obsolete). |
| 0b0100 | Armv5T. |
| 0b0101 | Armv5TE. |
| 0b0110 | Armv5TEJ. |
| 0b0111 | Armv6. |
| 0b1111 | Architectural features are individually identified in the ID_* registers. |

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to the value in [MIDR](AArch32-midr.md).Architecture.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### PartNum, bits [15:4]

An **IMPLEMENTATION DEFINED** primary part number for the device.

On processors implemented by Arm, if the top four bits of the primary part number are `0x0` or `0x7`, the variant and architecture are encoded differently.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to the value in [MIDR](AArch32-midr.md).PartNum.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Revision, bits [3:0]

An **IMPLEMENTATION DEFINED** revision number for the device.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL3 or the highest implemented Exception level is EL2, this field resets to the value in [MIDR](AArch32-midr.md).Revision.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0000, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = VPIDR();
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif !HaveEL(EL2) then
        R(t) = MIDR();
    else
        R(t) = VPIDR();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0000, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    VPIDR() = R(t);
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    elsif !HaveEL(EL2) then
        return;
    else
        VPIDR() = R(t);
    end;
end;
```

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) then
        R(t) = VPIDR_EL2()[31:0];
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) then
        R(t) = VPIDR();
    else
        R(t) = MIDR();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = MIDR();
elsif PSTATE.EL == EL3 then
    R(t) = MIDR();
end;
```
