# HDBSSBR_EL2 — Hardware Dirty State Tracking Structure Base Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hdbssbr_el2.html)

Control register for HDBSS base address.

### Configuration

This register is present only when FEAT_HDBSS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HDBSSBR_EL2 are **UNDEFINED**.

### Attributes

HDBSSBR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:56]` | RES0 |
| `[55:12]` | BADDR |
| `[11:4]` | RES0 |
| `[3:0]` | SZ |

#### Bits [63:56]

Reserved, **RES0**.

#### BADDR, bits [55:12]

HDBSS base address, bits [55:12].

- Bits [55:12] of the base address are the value of this field.
- Bits [11:0] of the base address are 0.

Bits of this field above the implemented physical address size, indicated in [ID_AA64MMFR0_EL1](AArch64-id_aa64mmfr0_el1.md).PARange, are **RES0**.

Based on the value of the SZ field of this register, for encodings of the SZ field greater than 4KB, bits [(SZ+12-1):12] of this field are **RES0** such that the base address of the HDBSS is aligned to its size.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [11:4]

Reserved, **RES0**.

#### SZ, bits [3:0]

Size of the HDBSS.

| SZ | Meaning |
| --- | --- |
| 0b0000 | 4KB |
| 0b0001 | 8KB |
| 0b0010 | 16KB |
| 0b0011 | 32KB |
| 0b0100 | 64KB |
| 0b0101 | 128KB |
| 0b0110 | 256KB |
| 0b0111 | 512KB |
| 0b1000 | 1MB |
| 0b1001 | 2MB |

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HDBSSBR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0011, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_HDBSS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HDBSSEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x2E0);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().HDBSSEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = HDBSSBR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HDBSSBR_EL2();
end;
```

```asm
MSR HDBSSBR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0011, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_HDBSS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HDBSSEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x2E0) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().HDBSSEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        HDBSSBR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HDBSSBR_EL2() = X{64}(t);
end;
```
