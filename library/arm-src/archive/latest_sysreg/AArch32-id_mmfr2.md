# ID_MMFR2 — Memory Model Feature Register 2

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-id_mmfr2.html)

Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch32 System register ID_MMFR2 bits [31:0] are architecturally mapped to AArch64 System register [ID_MMFR2_EL1[31:0]](AArch64-id_mmfr2_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to ID_MMFR2 are **UNDEFINED**.

### Attributes

ID_MMFR2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | HWAccFlg |
| `[27:24]` | WFIStall |
| `[23:20]` | MemBarr |
| `[19:16]` | UniTLB |
| `[15:12]` | HvdTLB |
| `[11:8]` | L1HvdRng |
| `[7:4]` | L1HvdBG |
| `[3:0]` | L1HvdFG |

#### HWAccFlg, bits [31:28]

Hardware Access Flag. In earlier versions of the Arm Architecture, this field indicates support for a Hardware Access flag, as part of the VMSAv7 implementation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HWAccFlg | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0001 | Support for VMSAv7 Access flag, updated in hardware. |

All other values are reserved.

In Armv8, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### WFIStall, bits [27:24]

Wait For Interrupt Stall. Indicates the support for Wait For Interrupt (WFI) stalling.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| WFIStall | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0001 | Support for WFI stalling. |

All other values are reserved.

In Armv8, the permitted values are `0b0000` and `0b0001`.

Access to this field is **RO**.

#### MemBarr, bits [23:20]

Memory Barrier. Indicates the supported memory barrier System instructions in the (coproc == 1111) encoding space.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MemBarr | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Supported memory barrier System instructions are:<br>• Data Synchronization Barrier (DSB). |
| 0b0010 | As for `0b0001`, and adds:<br>• Instruction Synchronization Barrier (ISB).<br>• Data Memory Barrier (DMB). |

All other values are reserved.

In Armv8, the only permitted value is `0b0010`.

Arm deprecates the use of these operations. [ID_ISAR4](AArch32-id_isar4.md).Barrier_instrs indicates the level of support for the preferred barrier instructions.

Access to this field is **RO**.

#### UniTLB, bits [19:16]

Unified TLB. Indicates the supported TLB maintenance operations, for a unified TLB implementation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UniTLB | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0001 | Supported unified TLB maintenance operations are:<br>• Invalidate all entries in the TLB.<br>• Invalidate TLB entry by VA. |
| 0b0010 | As for `0b0001`, and adds:<br>• Invalidate TLB entries by ASID match. |
| 0b0011 | As for `0b0010`, and adds:<br>• Invalidate instruction TLB and data TLB entries by VA All ASID. This is a shared unified TLB operation |
| 0b0100 | As for `0b0011`, and adds:<br>• Invalidate Hyp mode unified TLB entry by VA.<br>• Invalidate entire Non-secure PL1&0 unified TLB.<br>• Invalidate entire Hyp mode unified TLB. |
| 0b0101 | As for `0b0100`, and adds the following operations: [TLBIMVALIS](AArch32-tlbimvalis.md), [TLBIMVAALIS](AArch32-tlbimvaalis.md), [TLBIMVALHIS](AArch32-tlbimvalhis.md), [TLBIMVAL](AArch32-tlbimval.md), [TLBIMVAAL](AArch32-tlbimvaal.md), [TLBIMVALH](AArch32-tlbimvalh.md). |
| 0b0110 | As for `0b0101`, and adds the following operations: [TLBIIPAS2IS](AArch32-tlbiipas2is.md), [TLBIIPAS2LIS](AArch32-tlbiipas2lis.md), [TLBIIPAS2](AArch32-tlbiipas2.md), [TLBIIPAS2L](AArch32-tlbiipas2l.md). |

All other values are reserved.

In Armv8, the only permitted value is `0b0110`.

Access to this field is **RO**.

#### HvdTLB, bits [15:12]

If the value of ID_MMFR2.UniTLB is not `0b0000`, then the meaning of this field is **IMPLEMENTATION DEFINED**. Arm deprecates the use of this field by software.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### L1HvdRng, bits [11:8]

Level 1 Harvard cache Range. Indicates the supported Level 1 cache maintenance range operations, for a Harvard cache implementation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| L1HvdRng | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0001 | Supported Level 1 Harvard cache maintenance range operations are:<br>• Invalidate data cache range by VA.<br>• Invalidate instruction cache range by VA.<br>• Clean data cache range by VA.<br>• Clean and invalidate data cache range by VA. |

All other values are reserved.

In Armv8, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### L1HvdBG, bits [7:4]

Level 1 Harvard cache Background fetch. Indicates the supported Level 1 cache background fetch operations, for a Harvard cache implementation. When supported, background fetch operations are non-blocking operations.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| L1HvdBG | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0001 | Supported Level 1 Harvard cache background fetch operations are:<br>• Fetch instruction cache range by VA.<br>• Fetch data cache range by VA. |

All other values are reserved.

In Armv8, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### L1HvdFG, bits [3:0]

Level 1 Harvard cache Foreground fetch. Indicates the supported Level 1 cache foreground fetch operations, for a Harvard cache implementation. When supported, foreground fetch operations are blocking operations.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| L1HvdFG | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0001 | Supported Level 1 Harvard cache foreground fetch operations are:<br>• Fetch instruction cache range by VA.<br>• Fetch data cache range by VA. |

All other values are reserved.

In Armv8, the only permitted value is `0b0000`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0001, opc2 = 0b110)`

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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID3 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID3 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = ID_MMFR2();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = ID_MMFR2();
elsif PSTATE.EL == EL3 then
    R(t) = ID_MMFR2();
end;
```
