# VTTBR_EL2 — Virtualization Translation Table Base Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-vttbr_el2.html)

Holds the base address of the translation table for the initial lookup for stage 2 of an address translation in the EL1&0 translation regime, and other information for this translation regime.

### Configuration

AArch64 System register VTTBR_EL2 bits [63:0] are architecturally mapped to AArch32 System register [VTTBR[63:0]](AArch32-vttbr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to VTTBR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

VTTBR_EL2 is a 128-bit register that can also be accessed as a 64-bit value. If it is accessed as a 64-bit register, accesses read and write bits [63:0] and do not modify bits [127:64].

### Attributes

VTTBR_EL2 is a:

- 128-bit register when FEAT_D128 is implemented and VTCR_EL2.D128 == '1'
- 64-bit register when FEAT_D128 is not implemented or VTCR_EL2.D128 == '0'

## Field descriptions

### VMSAv9_128 variant when FEAT_D128 is implemented and VTCR_EL2.D128 == '1':

| Bits | Field |
| --- | --- |
| `[127:96]` | RES0 |
| `[95:88]` | RES0 |
| `[87:80]` | BADDR[50:43] |
| `[79:64]` | RES0 |
| `[63:48]` | VMID |
| `[47:5]` | BADDR[42:0] |
| `[4:3]` | RES0 |
| `[2:1]` | SKL |
| `[0]` | CnP |

#### Bits [127:88]

Reserved, **RES0**.

#### BADDR, bits [87:80, 47:5] (VMSAv9_128 variant)

Translation table base address:

- Bits A[55:x] of the stage 2 translation table base address bits are in register bits[87:80, 47:x].
- Bits A[(x-1):0] of the stage 2 translation table base address are zero.

Address bit x is the minimum address bit required to align the translation table to the size of the table. x is calculated based on LOG2(StartTableSize), as described in VMSAv9-128. The smallest permitted value of x is 5.

The BADDR field is split as follows:

- BADDR[50:43] is VTTBR_EL2[87:80].
- BADDR[42:0] is VTTBR_EL2[47:5].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [79:64]

Reserved, **RES0**.

#### VMID, bits [63:48] (VMSAv9_128 variant)

### VMID encoding when FEAT_VMID16 is implemented and VTCR_EL2.VS == '1'

| Bits | Field |
| --- | --- |
| `[15:0]` | VMID |

#### VMID, bits [15:0]

The VMID for the translation table.

If the implementation has an 8-bit VMID, bits [15:8] of this field are **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### VMID encoding when FEAT_VMID16 is not implemented or VTCR_EL2.VS == '0'

| Bits | Field |
| --- | --- |
| `[15:8]` | RES0 |
| `[7:0]` | VMID |

#### Bits [15:8]

Reserved, **RES0**.

#### VMID, bits [7:0]

The VMID for the translation table.

The VMID is 8 bits when any of the following are true:

- EL2 is using AArch32.
- [VTCR_EL2](AArch64-vtcr_el2.md).VS is 0.
- FEAT_VMID16 is not implemented.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [4:3]

Reserved, **RES0**.

#### SKL, bits [2:1]

Skip Level. Skip Level determines the number of levels to be skipped from the regular start level of the Non-Secure stage 2 translation table walk.

| SKL | Meaning |
| --- | --- |
| 0b00 | Skip 0 level from the regular start level. |
| 0b01 | Skip 1 level from the regular start level. |
| 0b10 | Skip 2 levels from the regular start level. |
| 0b11 | Skip 3 levels from the regular start level. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### CnP, bit [0] when FEAT_TTCNP is implemented

Common not Private. This bit indicates whether each entry that is pointed to by VTTBR_EL2 is a member of a common set that can be used by every PE in the Inner Shareable domain for which the value of VTTBR_EL2.CnP is 1.

| CnP | Meaning |
| --- | --- |
| 0b0 | The translation table entries pointed to by VTTBR_EL2 are permitted to differ from the entries for VTTBR_EL2 for other PEs in the Inner Shareable domain. This is not affected by the value of the current VMID. |
| 0b1 | The translation table entries pointed to by VTTBR_EL2 are the same as the translation table entries for every other PE in the Inner Shareable domain for which the value of VTTBR_EL2.CnP is 1 and the VMID is the same as the current VMID. |

This bit is permitted to be cached in a TLB.

> If the value of VTTBR_EL2.CnP bit is 1 on multiple PEs in the same Inner Shareable domain and those VTTBR_EL2s do not point to the same translation table entries when using the current VMID, then the results of translations using VTTBR_EL2 are **CONSTRAINED UNPREDICTABLE**, see 'CONSTRAINED UNPREDICTABLE behaviors due to caching of control or data values'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

### VMSAv8_64 variant when FEAT_D128 is not implemented or VTCR_EL2.D128 == '0':

| Bits | Field |
| --- | --- |
| `[63:48]` | VMID |
| `[47:1]` | BADDR |
| `[0]` | CnP |

#### VMID, bits [63:48] (VMSAv8_64 variant)

### VMID encoding when FEAT_VMID16 is implemented and VTCR_EL2.VS == '1'

| Bits | Field |
| --- | --- |
| `[15:0]` | VMID |

#### VMID, bits [15:0]

The VMID for the translation table.

If the implementation has an 8-bit VMID, bits [15:8] of this field are **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### VMID encoding when FEAT_VMID16 is not implemented or VTCR_EL2.VS == '0'

| Bits | Field |
| --- | --- |
| `[15:8]` | RES0 |
| `[7:0]` | VMID |

#### Bits [15:8]

Reserved, **RES0**.

#### VMID, bits [7:0]

The VMID for the translation table.

The VMID is 8 bits when any of the following are true:

- EL2 is using AArch32.
- [VTCR_EL2](AArch64-vtcr_el2.md).VS is 0.
- FEAT_VMID16 is not implemented.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### BADDR, bits [47:1] (VMSAv8_64 variant)

Translation table base address, A[47:x] or A[51:x], bits[47:1].

The BADDR field represents a 52-bit address if any of the following apply:

- The value of [VTCR_EL2](AArch64-vtcr_el2.md).PS represents an OA size of 52 bits.
- The Effective value of [VTCR_EL2](AArch64-vtcr_el2.md).DS is 1.

When VTTBR_EL2.BADDR represents a 52-bit addresses, all of the following apply:

- Register bits[47:x] hold bits[47:x] of the stage 2 translation table base address, where x is determined by the size of the translation table at the start level.
- The smallest permitted value of x is 6.
- Register bits[5:2] hold bits[51:48] of the stage 2 translation table base address.
- Bits[x:0] of the translation table base address are zero.
- When x>6 register bits[(x-1):6] are **RES0**.
- Register bit[1] is **RES0**.

Otherwise, all of the following apply:

- Register bits[47:x] hold bits[47:x] of the stage 2 translation table base address.
- Register bits[(x-1):1] are **RES0**.
- If 52-bit PA is supported, then bits[51:48] of the stage 2 translation table base address are treated as `0b0000`.

> If BADDR represents a 52-bit address, and the translation table has fewer than eight entries, the table must be aligned to 64 bytes. Otherwise the translation table must be aligned to the size of the table.
>
> For the 64KB granule, if 52-bit PA is not supported, and the value of [VTCR_EL2](AArch64-vtcr_el2.md).PS is `0b110` or `0b111`, one of the following **IMPLEMENTATION DEFINED** behaviors occur:
>
> - BADDR uses the extended format to represent a 52-bit base address.
> - BADDR does not use the extended format.
>
> When the value of [ID_AA64MMFR0_EL1](AArch64-id_aa64mmfr0_el1.md).PARange indicates that the implementation supports a 56 bit PA size, bits [55:52] of the stage 2 translation table base address are zero.

If any VTTBR_EL2[47:0] bit that is defined as **RES0** has the value 1 when a translation table walk is performed using VTTBR_EL2, then the translation table base address might be misaligned, with effects that are **CONSTRAINED UNPREDICTABLE**, and must be one of the following:

- Bits[x-1:0] of the translation table base address are treated as if all the bits are zero. The value read back from the corresponding register bits is either the value written to the register or zero.
- The result of the calculation of an address for a translation table walk using this register can be corrupted in those bits that are nonzero.

The AArch64 Virtual Memory System Architecture chapter describes how x is calculated based on the value of [VTCR_EL2](AArch64-vtcr_el2.md).T0SZ, the stage of translation, and the translation granule size.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### CnP, bit [0] when FEAT_TTCNP is implemented

Common not Private. This bit indicates whether each entry that is pointed to by VTTBR_EL2 is a member of a common set that can be used by every PE in the Inner Shareable domain for which the value of VTTBR_EL2.CnP is 1.

| CnP | Meaning |
| --- | --- |
| 0b0 | The translation table entries pointed to by VTTBR_EL2 are permitted to differ from the entries for VTTBR_EL2 for other PEs in the Inner Shareable domain. This is not affected by the value of the current VMID. |
| 0b1 | The translation table entries pointed to by VTTBR_EL2 are the same as the translation table entries for every other PE in the Inner Shareable domain for which the value of VTTBR_EL2.CnP is 1 and the VMID is the same as the current VMID. |

This bit is permitted to be cached in a TLB.

> If the value of VTTBR_EL2.CnP bit is 1 on multiple PEs in the same Inner Shareable domain and those VTTBR_EL2s do not point to the same translation table entries when using the current VMID, then the results of translations using VTTBR_EL2 are **CONSTRAINED UNPREDICTABLE**, see 'CONSTRAINED UNPREDICTABLE behaviors due to caching of control or data values'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, VTTBR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x020);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = VTTBR_EL2()[63:0];
elsif PSTATE.EL == EL3 then
    X{64}(t) = VTTBR_EL2()[63:0];
end;
```

```asm
MSR VTTBR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x020) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    VTTBR_EL2()[63:0] = X{64}(t);
elsif PSTATE.EL == EL3 then
    VTTBR_EL2()[63:0] = X{64}(t);
end;
```

#### When FEAT_D128 is implemented

```asm
MRRS <Xt>, <Xt+1>, VTTBR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().D128En == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{128}(t, t2) = NVMem128(0x020);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x14);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().D128En == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x14);
        end;
    else
        X{128}(t, t2) = VTTBR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{128}(t, t2) = VTTBR_EL2();
end;
```

#### When FEAT_D128 is implemented

```asm
MSRR VTTBR_EL2, <Xt>, <Xt+1>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0001, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().D128En == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem128(0x020) = X{128}(t, t2);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x14);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().D128En == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x14);
        end;
    else
        VTTBR_EL2()[127:0] = X{128}(t, t2);
    end;
elsif PSTATE.EL == EL3 then
    VTTBR_EL2()[127:0] = X{128}(t, t2);
end;
```
