# CSSELR_EL1 — Cache Size Selection Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-csselr_el1.html)

Selects the current Cache Size ID Register, [CCSIDR_EL1](AArch64-ccsidr_el1.md), by specifying the required cache level and the cache type (either instruction or data cache).

### Configuration

AArch64 System register CSSELR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [CSSELR[31:0]](AArch32-csselr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CSSELR_EL1 are **UNDEFINED**.

### Attributes

CSSELR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:5]` | RES0 |
| `[4]` | TnD |
| `[3:1]` | Level |
| `[0]` | InD |

#### Bits [63:5]

Reserved, **RES0**.

#### TnD, bit [4] when FEAT_MTE2 is implemented

Allocation Tag not Data bit.

| TnD | Meaning |
| --- | --- |
| 0b0 | Data, Instruction or Unified cache. |
| 0b1 | Separate Allocation Tag cache. |

When CSSELR_EL1.InD == 1, this bit is **RES0**.

If CSSELR_EL1.{TnD, Level, InD} is programmed to a cache level that is not implemented, then the value for this field on a read of CSSELR_EL1 is **UNKNOWN**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Level, bits [3:1]

Cache level of required cache.

| Level | Meaning |
| --- | --- |
| 0b000 | Level 1 cache. |
| 0b001 | Level 2 cache. |
| 0b010 | Level 3 cache. |
| 0b011 | Level 4 cache. |
| 0b100 | Level 5 cache. |
| 0b101 | Level 6 cache. |
| 0b110 | Level 7 cache. |

All other values are reserved.

If CSSELR_EL1.{TnD, Level, InD} is programmed to a cache level that is not implemented, then the value for this field on a read of CSSELR_EL1 is **UNKNOWN**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### InD, bit [0]

Instruction not Data bit.

| InD | Meaning |
| --- | --- |
| 0b0 | Data or unified cache. |
| 0b1 | Instruction cache. |

If CSSELR_EL1.{TnD, Level, InD} is programmed to a cache level that is not implemented, then a read of CSSELR_EL1 is **CONSTRAINED UNPREDICTABLE**, and returns **UNKNOWN** values for CSSELR_EL1.{Level, InD}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CSSELR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b010, CRn = 0b0000, CRm = 0b0000, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TID2 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().CSSELR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = CSSELR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = CSSELR_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = CSSELR_EL1();
end;
```

```asm
MSR CSSELR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b010, CRn = 0b0000, CRm = 0b0000, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TID2 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().CSSELR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        CSSELR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    CSSELR_EL1() = X{64}(t);
elsif PSTATE.EL == EL3 then
    CSSELR_EL1() = X{64}(t);
end;
```
