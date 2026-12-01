# ID_MMFR1_EL1 — AArch32 Memory Model Feature Register 1

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_mmfr1_el1.html)

Provides information about the implemented memory model and memory management support in AArch32 state.

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register ID_MMFR1_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ID_MMFR1[31:0]](AArch32-id_mmfr1.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_MMFR1_EL1 are **UNDEFINED**.

### Attributes

ID_MMFR1_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | BPred |
| `[27:24]` | L1TstCln |
| `[23:20]` | L1Uni |
| `[19:16]` | L1Hvd |
| `[15:12]` | L1UniSW |
| `[11:8]` | L1HvdSW |
| `[7:4]` | L1UniVA |
| `[3:0]` | L1HvdVA |

#### Bits [63:32]

Reserved, **RES0**.

#### BPred, bits [31:28]

Branch Predictor. Indicates branch predictor management requirements.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BPred | Meaning |
| --- | --- |
| 0b0000 | No branch predictor, or no MMU present. Implies a fixed MPU configuration. |
| 0b0001 | Branch predictor requires flushing on:<br>• Enabling or disabling a stage of address translation.<br>• Writing new data to instruction locations.<br>• Writing new mappings to the translation tables.<br>• Changes to the [TTBR0](AArch32-ttbr0.md), [TTBR1](AArch32-ttbr1.md), or [TTBCR](AArch32-ttbcr.md) registers.<br>• Changes to the ContextID or ASID, or to the FCSE ProcessID if this is supported. |
| 0b0010 | Branch predictor requires flushing on:<br>• Enabling or disabling a stage of address translation.<br>• Writing new data to instruction locations.<br>• Writing new mappings to the translation tables.<br>• Any change to the [TTBR0](AArch32-ttbr0.md), [TTBR1](AArch32-ttbr1.md), or [TTBCR](AArch32-ttbcr.md) registers without a change to the corresponding ContextID or ASID, or FCSE ProcessID if this is supported. |
| 0b0011 | Branch predictor requires flushing only on writing new data to instruction locations. |
| 0b0100 | For execution correctness, branch predictor requires no flushing at any time. |

All other values are reserved.

In Armv8-A, the permitted values are `0b0010`, `0b0011`, and `0b0100`. For values other than `0b0000` and `0b0100` the Arm Architecture Reference Manual, or the product documentation, might give more information about the required maintenance.

Access to this field is **RO**.

#### L1TstCln, bits [27:24]

Level 1 cache Test and Clean. Indicates the supported Level 1 data cache test and clean operations, for Harvard or unified cache implementations.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| L1TstCln | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Supported Level 1 data cache test and clean operations are:<br>• Test and clean data cache. |
| 0b0010 | As for `0b0001`, and adds:<br>• Test, clean, and invalidate data cache. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### L1Uni, bits [23:20]

Level 1 Unified cache. Indicates the supported entire Level 1 cache maintenance operations for a unified cache implementation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| L1Uni | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Supported entire Level 1 cache operations are:<br>• Invalidate cache, including branch predictor if appropriate.<br>• Invalidate branch predictor, if appropriate. |
| 0b0010 | As for `0b0001`, and adds:<br>• Clean cache, using a recursive model that uses the cache dirty status bit.<br>• Clean and invalidate cache, using a recursive model that uses the cache dirty status bit. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### L1Hvd, bits [19:16]

Level 1 Harvard cache. Indicates the supported entire Level 1 cache maintenance operations for a Harvard cache implementation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| L1Hvd | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Supported entire Level 1 cache operations are:<br>• Invalidate instruction cache, including branch predictor if appropriate.<br>• Invalidate branch predictor, if appropriate. |
| 0b0010 | As for `0b0001`, and adds:<br>• Invalidate data cache.<br>• Invalidate data cache and instruction cache, including branch predictor if appropriate. |
| 0b0011 | As for `0b0010`, and adds:<br>• Clean data cache, using a recursive model that uses the cache dirty status bit.<br>• Clean and invalidate data cache, using a recursive model that uses the cache dirty status bit. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### L1UniSW, bits [15:12]

Level 1 Unified cache by Set/Way. Indicates the supported Level 1 cache line maintenance operations by set/way, for a unified cache implementation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| L1UniSW | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Supported Level 1 unified cache line maintenance operations by set/way are:<br>• Clean cache line by set/way. |
| 0b0010 | As for `0b0001`, and adds:<br>• Clean and invalidate cache line by set/way. |
| 0b0011 | As for `0b0010`, and adds:<br>• Invalidate cache line by set/way. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### L1HvdSW, bits [11:8]

Level 1 Harvard cache by Set/Way. Indicates the supported Level 1 cache line maintenance operations by set/way, for a Harvard cache implementation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| L1HvdSW | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Supported Level 1 Harvard cache line maintenance operations by set/way are:<br>• Clean data cache line by set/way.<br>• Clean and invalidate data cache line by set/way. |
| 0b0010 | As for `0b0001`, and adds:<br>• Invalidate data cache line by set/way. |
| 0b0011 | As for `0b0010`, and adds:<br>• Invalidate instruction cache line by set/way. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### L1UniVA, bits [7:4]

Level 1 Unified cache by Virtual Address. Indicates the supported Level 1 cache line maintenance operations by VA, for a unified cache implementation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| L1UniVA | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Supported Level 1 unified cache line maintenance operations by VA are:<br>• Clean cache line by VA.<br>• Invalidate cache line by VA.<br>• Clean and invalidate cache line by VA. |
| 0b0010 | As for `0b0001`, and adds:<br>• Invalidate branch predictor by VA, if branch predictor is implemented. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### L1HvdVA, bits [3:0]

Level 1 Harvard cache by Virtual Address. Indicates the supported Level 1 cache line maintenance operations by VA, for a Harvard cache implementation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| L1HvdVA | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Supported Level 1 Harvard cache line maintenance operations by VA are:<br>• Clean data cache line by VA.<br>• Invalidate data cache line by VA.<br>• Clean and invalidate data cache line by VA.<br>• Clean instruction cache line by VA. |
| 0b0010 | As for `0b0001`, and adds:<br>• Invalidate branch predictor by VA, if branch predictor is implemented. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63:0]` | UNKNOWN |

#### Bits [63:0]

Reserved, **UNKNOWN**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_MMFR1_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0001, op2 = 0b101)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    UnimplementedIDRegister();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_IDST) then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_MMFR1_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_MMFR1_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_MMFR1_EL1();
end;
```
