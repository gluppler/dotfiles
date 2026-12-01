# VPIDR_EL2 — Virtualization Processor ID Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-vpidr_el2.html)

Holds the value of the Virtualization Processor ID. This is the value returned by EL1 reads of [MIDR_EL1](AArch64-midr_el1.md).

### Configuration

AArch64 System register VPIDR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [VPIDR[31:0]](AArch32-vpidr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to VPIDR_EL2 are **UNDEFINED**.

If EL2 is not implemented, reads of this register return the value of the [MIDR_EL1](AArch64-midr_el1.md) and writes to the register are ignored.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

VPIDR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:24]` | Implementer |
| `[23:20]` | Variant |
| `[19:16]` | Architecture |
| `[15:4]` | PartNum |
| `[3:0]` | Revision |

#### Bits [63:32]

Reserved, **RES0**.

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

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Variant, bits [23:20]

An **IMPLEMENTATION DEFINED** variant number. Typically, this field is used to distinguish between different product variants, or major revisions of a product.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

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

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### PartNum, bits [15:4]

An **IMPLEMENTATION DEFINED** primary part number for the device.

On processors implemented by Arm, if the top four bits of the primary part number are `0x0` or `0x7`, the variant and architecture are encoded differently.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Revision, bits [3:0]

An **IMPLEMENTATION DEFINED** revision number for the device.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, VPIDR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0000, CRm = 0b0000, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x088);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = VPIDR_EL2();
elsif PSTATE.EL == EL3 then
    if !HaveEL(EL2) then
        X{64}(t) = MIDR_EL1();
    else
        X{64}(t) = VPIDR_EL2();
    end;
end;
```

```asm
MSR VPIDR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0000, CRm = 0b0000, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x088) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    VPIDR_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    if !HaveEL(EL2) then
        return;
    else
        VPIDR_EL2() = X{64}(t);
    end;
end;
```

```asm
MRS <Xt>, MIDR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0000, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    UnimplementedIDRegister();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_IDST) then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().MIDR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() then
        X{64}(t) = VPIDR_EL2();
    else
        X{64}(t) = MIDR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = MIDR_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = MIDR_EL1();
end;
```
