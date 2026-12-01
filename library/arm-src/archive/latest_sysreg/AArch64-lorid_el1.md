# LORID_EL1 — LORegionID (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-lorid_el1.html)

Indicates the number of LORegions and LORegion descriptors supported by the PE.

### Configuration

This register is present only when FEAT_LOR is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to LORID_EL1 are **UNDEFINED**.

If no LORegion descriptors are implemented, then the registers [LORC_EL1](AArch64-lorc_el1.md), [LORN_EL1](AArch64-lorn_el1.md), [LOREA_EL1](AArch64-lorea_el1.md), and [LORSA_EL1](AArch64-lorsa_el1.md) are **RES0**.

### Attributes

LORID_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | RL |
| `[62:32]` | RES0 |
| `[31:24]` | RES0 |
| `[23:16]` | LD |
| `[15:8]` | RES0 |
| `[7:0]` | LR |

#### RL, bit [63]

Indicates support for matching Realm PA space addresses to LORegions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RL | Meaning |
| --- | --- |
| 0b0 | LORegions do not match Realm PA space addresses. |
| 0b1 | LORegions can be configured to match Realm and Non-secure PA space addresses. |

All other values are reserved.

FEAT_LORRL implements the functionality identified by the value 1.

Access to this field is **RO**.

#### Bits [62:24]

Reserved, **RES0**.

#### LD, bits [23:16]

Number of LORegion descriptors supported by the PE. This is an 8-bit binary number.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LD | Meaning |
| --- | --- |
| 0x00..0xFF | The number of LORegions descriptors supported. |

Access to this field is **RO**.

#### Bits [15:8]

Reserved, **RES0**.

#### LR, bits [7:0]

Number of LORegions supported by the PE. This is an 8-bit binary number.

> If LORID_EL1 indicates that no LORegions are implemented, then LoadLOAcquire and StoreLORelease will behave as LoadAcquire and StoreRelease.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LR | Meaning |
| --- | --- |
| 0x00..0xFF | The number of LORegions supported. |

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, LORID_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1010, CRm = 0b0100, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_LOR) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TLOR == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TLOR == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().LORID_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = LORID_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().TLOR == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = LORID_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = LORID_EL1();
end;
```
