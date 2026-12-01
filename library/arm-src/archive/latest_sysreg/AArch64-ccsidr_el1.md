# CCSIDR_EL1 — Current Cache Size ID Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ccsidr_el1.html)

Provides information about the architecture of the currently selected cache.

### Configuration

AArch64 System register CCSIDR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [CCSIDR[31:0]](AArch32-ccsidr.md).

AArch64 System register CCSIDR_EL1 bits [63:32] are architecturally mapped to AArch32 System register [CCSIDR2[31:0]](AArch32-ccsidr2.md).

AArch64 System register CCSIDR_EL1 bits [63:32] are architecturally mapped to AArch64 System register [CCSIDR2_EL1[31:0]](AArch64-ccsidr2_el1.md) when FEAT_CCIDX is implemented.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CCSIDR_EL1 are **UNDEFINED**.

The implementation includes one CCSIDR_EL1 for each cache that it can access. [CSSELR_EL1](AArch64-csselr_el1.md) selects which Cache Size ID Register is accessible.

### Attributes

CCSIDR_EL1 is a 64-bit register.

## Field descriptions

### CCIDX variant when FEAT_CCIDX is implemented:

| Bits | Field |
| --- | --- |
| `[63:56]` | RES0 |
| `[55:32]` | NumSets |
| `[31:24]` | RES0 |
| `[23:3]` | Associativity |
| `[2:0]` | LineSize |

> The parameters NumSets, Associativity, and LineSize in these registers define the architecturally visible parameters that are required for the cache maintenance by Set/Way instructions. They are not guaranteed to represent the actual microarchitectural features of a design. You cannot make any inference about the actual sizes of caches based on these parameters.

#### Bits [63:56]

Reserved, **RES0**.

#### NumSets, bits [55:32] (CCIDX variant)

(Number of sets in cache) - 1, therefore a value of 0 indicates 1 set in the cache. The number of sets does not have to be a power of 2.

#### Bits [31:24]

Reserved, **RES0**.

#### Associativity, bits [23:3] (CCIDX variant)

(Associativity of cache) - 1, therefore a value of 0 indicates an associativity of 1. The associativity does not have to be a power of 2.

#### LineSize, bits [2:0]

(Log<sub>2</sub>(Number of bytes in cache line)) - 4. For example:

- For a line length of 16 bytes: Log<sub>2</sub>(16) = 4, LineSize entry = 0. This is the minimum line length.
- For a line length of 32 bytes: Log<sub>2</sub>(32) = 5, LineSize entry = 1.

> The C++ 17 specification has two defined parameters relating to the granularity of memory that does not interfere. For generic software and tools, Arm will set the hardware_destructive_interference_size parameter to 256 bytes and the hardware_constructive_interference_size parameter to 64 bytes.

When FEAT_MTE2 is implemented, where a cache only holds Allocation tags, this field is **RES0**.

### NOCCIDX variant otherwise:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | UNKNOWN |
| `[27:13]` | NumSets |
| `[12:3]` | Associativity |
| `[2:0]` | LineSize |

> The parameters NumSets, Associativity, and LineSize in these registers define the architecturally visible parameters that are required for the cache maintenance by Set/Way instructions. They are not guaranteed to represent the actual microarchitectural features of a design. You cannot make any inference about the actual sizes of caches based on these parameters.

#### Bits [63:32]

Reserved, **RES0**.

#### Bits [31:28]

Reserved, **UNKNOWN**.

#### NumSets, bits [27:13] (NOCCIDX variant)

(Number of sets in cache) - 1, therefore a value of 0 indicates 1 set in the cache. The number of sets does not have to be a power of 2.

#### Associativity, bits [12:3] (NOCCIDX variant)

(Associativity of cache) - 1, therefore a value of 0 indicates an associativity of 1. The associativity does not have to be a power of 2.

#### LineSize, bits [2:0]

(Log<sub>2</sub>(Number of bytes in cache line)) - 4. For example:

- For a line length of 16 bytes: Log<sub>2</sub>(16) = 4, LineSize entry = 0. This is the minimum line length.
- For a line length of 32 bytes: Log<sub>2</sub>(32) = 5, LineSize entry = 1.

When FEAT_MTE2 is implemented, where a cache only holds Allocation tags, this field is **RES0**.

> The C++ 17 specification has two defined parameters relating to the granularity of memory that does not interfere. For generic software and tools, Arm will set the hardware_destructive_interference_size parameter to 256 bytes and the hardware_constructive_interference_size parameter to 64 bytes.

## Access Instructions

If [CSSELR_EL1](AArch64-csselr_el1.md).{TnD, Level, InD} is programmed to a cache level that is not implemented, then on a read of the CCSIDR_EL1 the behavior is **CONSTRAINED UNPREDICTABLE**, and can be one of the following:

- The CCSIDR_EL1 read is treated as NOP.
- The CCSIDR_EL1 read is **UNDEFINED**. If FEAT_IDST is implemented, this is permitted to be reported with EC syndrome value `0x18`.
- The CCSIDR_EL1 read returns an **UNKNOWN** value.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CCSIDR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b001, CRn = 0b0000, CRm = 0b0000, op2 = 0b000)`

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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().CCSIDR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = CCSIDR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = CCSIDR_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = CCSIDR_EL1();
end;
```
