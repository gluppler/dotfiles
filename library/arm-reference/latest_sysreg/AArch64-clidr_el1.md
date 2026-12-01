# CLIDR_EL1 — Cache Level ID Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-clidr_el1.html)

Identifies the type of cache, or caches, that are implemented at each level and can be managed using the architected cache maintenance instructions that operate by set/way or operate on the entire cache at each cache level, up to a maximum of seven levels. Also identifies the Level of Coherence (LoC) and Level of Unification (LoU) for the cache hierarchy.

### Configuration

AArch64 System register CLIDR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [CLIDR[31:0]](AArch32-clidr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CLIDR_EL1 are **UNDEFINED**.

### Attributes

CLIDR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:47]` | RES0 |
| `[46:45]` | Ttype7 |
| `[44:43]` | Ttype6 |
| `[42:41]` | Ttype5 |
| `[40:39]` | Ttype4 |
| `[38:37]` | Ttype3 |
| `[36:35]` | Ttype2 |
| `[34:33]` | Ttype1 |
| `[32:30]` | ICB |
| `[29:27]` | LoUU |
| `[26:24]` | LoC |
| `[23:21]` | LoUIS |
| `[20:18]` | Ctype7 |
| `[17:15]` | Ctype6 |
| `[14:12]` | Ctype5 |
| `[11:9]` | Ctype4 |
| `[8:6]` | Ctype3 |
| `[5:3]` | Ctype2 |
| `[2:0]` | Ctype1 |

#### Bits [63:47]

Reserved, **RES0**.

#### Ttype<n>, bits [2(n-1)+34:2(n-1)+33], for n = 7 to 1 when FEAT_MTE2 is implemented

Tag cache type. Indicate the type of cache that is implemented and can be managed using the architected cache maintenance instructions that operate by set/way at each level, from Level 1 up to a maximum of seven levels of cache hierarchy.

| Ttype\<n\> | Meaning |
| --- | --- |
| 0b00 | No Tag Cache. |
| 0b01 | Separate Allocation Tag Cache. |
| 0b10 | Unified Allocation Tag and Data cache, Allocation Tags and Data in unified lines. |
| 0b11 | Unified Allocation Tag and Data cache, Allocation Tags and Data in separate lines. |

#### Otherwise

Reserved, **RES0**.

#### ICB, bits [32:30]

Inner cache boundary. This field indicates the boundary for caching Inner Cacheable memory regions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ICB | Meaning |
| --- | --- |
| 0b000 | Not disclosed by this mechanism. |
| 0b001 | L1 cache is the highest Inner Cacheable level. |
| 0b010 | L2 cache is the highest Inner Cacheable level. |
| 0b011 | L3 cache is the highest Inner Cacheable level. |
| 0b100 | L4 cache is the highest Inner Cacheable level. |
| 0b101 | L5 cache is the highest Inner Cacheable level. |
| 0b110 | L6 cache is the highest Inner Cacheable level. |
| 0b111 | L7 cache is the highest Inner Cacheable level. |

Access to this field is **RO**.

#### LoUU, bits [29:27]

Level of Unification Uniprocessor for the cache hierarchy.

For a description of the values of this field, see Terminology for Clean, Invalidate, and Clean and Invalidate instructions.

> This field does not describe the requirements for instruction cache invalidation. See [CTR_EL0](AArch64-ctr_el0.md).DIC.

> When FEAT_S2FWB is implemented, the architecture requires that this field is zero so that no levels of data cache need to be cleaned in order to manage coherency with instruction fetches.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### LoC, bits [26:24]

Level of Coherence for the cache hierarchy.

For a description of the values of this field, see Terminology for Clean, Invalidate, and Clean and Invalidate instructions.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### LoUIS, bits [23:21]

Level of Unification Inner Shareable for the cache hierarchy.

For a description of the values of this field, see Terminology for Clean, Invalidate, and Clean and Invalidate instructions.

> This field does not describe the requirements for instruction cache invalidation. See [CTR_EL0](AArch64-ctr_el0.md).DIC.

> When FEAT_S2FWB is implemented, the architecture requires that this field is zero so that no levels of data cache need to be cleaned in order to manage coherency with instruction fetches.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Ctype<n>, bits [3(n-1)+2:3(n-1)], for n = 7 to 1

Cache Type fields. Indicate the type of cache that is implemented and can be managed using the architected cache maintenance instructions that operate by set/way at each level, from Level 1 up to a maximum of seven levels of cache hierarchy. Possible values of each field are:

| Ctype\<n\> | Meaning |
| --- | --- |
| 0b000 | No cache. |
| 0b001 | Instruction cache only. |
| 0b010 | Data cache only. |
| 0b011 | Separate instruction and data caches. |
| 0b100 | Unified cache. |

All other values are reserved.

If software reads the Cache Type fields from Ctype1 upwards, once it has seen a value of `0b000`, no caches that can be managed using the architected cache maintenance instructions that operate by set/way exist at further-out levels of the hierarchy. So, for example, if Ctype3 is the first Cache Type field with a value of `0b000`, the values of Ctype4 to Ctype7 must be ignored.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CLIDR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b001, CRn = 0b0000, CRm = 0b0000, op2 = 0b001)`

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
    if EL2Enabled() && HCR_EL2().TID2 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().CLIDR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = CLIDR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = CLIDR_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = CLIDR_EL1();
end;
```
