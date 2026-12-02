# LORSA_EL1 — LORegion Start Address (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-lorsa_el1.html)

Indicates whether the current LORegion descriptor selected by [LORC_EL1](AArch64-lorc_el1.md).DS is enabled, and holds the physical address of the start of the LORegion.

### Configuration

This register is present only when FEAT_LOR is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to LORSA_EL1 are **UNDEFINED**.

This register is **RES0** if any of the following apply:

- No LORegion descriptors are supported by the PE.
- [LORC_EL1](AArch64-lorc_el1.md).DS points to a LORegion that is not supported by the PE.

### Attributes

LORSA_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:56]` | RES0 |
| `[55:16]` | SA |
| `[15:2]` | RES0 |
| `[1]` | RL |
| `[0]` | Valid |

Any of the fields in this register are permitted to be cached in a TLB.

#### Bits [63:56]

Reserved, **RES0**.

#### SA, bits [55:16]

### SA encoding when FEAT_D128 is implemented

| Bits | Field |
| --- | --- |
| `[39:0]` | SA |

#### SA, bits [39:0]

Bits [55:16] of the start physical address of the LORegion described in the current LORegion descriptor selected by [LORC_EL1](AArch64-lorc_el1.md).DS.

Bits[15:0] of this address are `0x0000`.

For implementations with fewer than 56 physical address bits, the corresponding upper bits of this field are **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### SA encoding when FEAT_LPA is implemented and FEAT_D128 is not implemented

| Bits | Field |
| --- | --- |
| `[39:36]` | RES0 |
| `[35:0]` | SA |

#### Bits [39:36]

Reserved, **RES0**.

#### SA, bits [35:0]

Bits [51:16] of the start physical address of the LORegion described in the current LORegion descriptor selected by [LORC_EL1](AArch64-lorc_el1.md).DS.

Bits[15:0] of this address are `0x0000`.

For implementations with fewer than 52 physical address bits, the corresponding upper bits of this field are **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### SA encoding when FEAT_LPA is not implemented

| Bits | Field |
| --- | --- |
| `[39:32]` | RES0 |
| `[31:0]` | SA |

#### Bits [39:32]

Reserved, **RES0**.

#### SA, bits [31:0]

Bits [47:16] of the start physical address of the LORegion described in the current LORegion descriptor selected by [LORC_EL1](AArch64-lorc_el1.md).DS.

Bits[15:0] of this address are `0x0000`.

For implementations with fewer than 48 physical address bits, the corresponding upper bits of this field are **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [15:2]

Reserved, **RES0**.

#### RL, bit [1] when FEAT_LORRL is implemented

Configures the PA space that can match the LORegion.

| RL | Meaning |
| --- | --- |
| 0b0 | Only Non-secure PA space addresses can match this region. |
| 0b1 | Non-secure and Realm PA space addresses can match this region. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Valid, bit [0]

Indicates whether the current LORegion descriptor is enabled.

| Valid | Meaning |
| --- | --- |
| 0b0 | LORegion descriptor is disabled. |
| 0b1 | LORegion descriptor is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, LORSA_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1010, CRm = 0b0100, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_LOR) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TLOR == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if HaveEL(EL3) && SCR_EL3().NS == '0' then
        Undefined();
    elsif EL2Enabled() && HCR_EL2().TLOR == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().LORSA_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = LORSA_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().NS == '0' then
        Undefined();
    elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = LORSA_EL1();
    end;
elsif PSTATE.EL == EL3 then
    if SCR_EL3().NS == '0' then
        Undefined();
    else
        X{64}(t) = LORSA_EL1();
    end;
end;
```

```asm
MSR LORSA_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1010, CRm = 0b0100, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_LOR) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().TLOR == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if HaveEL(EL3) && SCR_EL3().NS == '0' then
        Undefined();
    elsif EL2Enabled() && HCR_EL2().TLOR == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().LORSA_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        LORSA_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().NS == '0' then
        Undefined();
    elsif HaveEL(EL3) && SCR_EL3().TLOR == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        LORSA_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    if SCR_EL3().NS == '0' then
        Undefined();
    else
        LORSA_EL1() = X{64}(t);
    end;
end;
```
