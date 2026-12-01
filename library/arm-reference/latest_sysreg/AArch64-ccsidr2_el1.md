# CCSIDR2_EL1 — Current Cache Size ID Register 2

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ccsidr2_el1.html)

Provides the information about the architecture of the currently selected cache from bits[63:32] of [CCSIDR_EL1](AArch64-ccsidr_el1.md).

### Configuration

AArch64 System register CCSIDR2_EL1 bits [31:0] are architecturally mapped to AArch32 System register [CCSIDR2[31:0]](AArch32-ccsidr2.md).

AArch64 System register CCSIDR2_EL1 bits [31:0] are architecturally mapped to AArch64 System register [CCSIDR_EL1[63:32]](AArch64-ccsidr_el1.md) when FEAT_CCIDX is implemented.

This register is present only when FEAT_CCIDX is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to CCSIDR2_EL1 are **UNDEFINED**.

In an implementation which does not support AArch32 at EL1, it is **IMPLEMENTATION DEFINED** whether reading this register gives an **UNKNOWN** value or is **UNDEFINED**.

The implementation includes one CCSIDR2_EL1 for each cache that it can access. [CSSELR_EL1](AArch64-csselr_el1.md) selects which Cache Size ID Register is accessible.

### Attributes

CCSIDR2_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:24]` | RES0 |
| `[23:0]` | NumSets |

#### Bits [63:24]

Reserved, **RES0**.

#### NumSets, bits [23:0]

(Number of sets in cache) - 1, therefore a value of 0 indicates 1 set in the cache. The number of sets does not have to be a power of 2.

## Access Instructions

If [CSSELR_EL1](AArch64-csselr_el1.md).{TnD, Level, InD} is programmed to a cache level that is not implemented, then on a read of the CCSIDR2_EL1 the behavior is **CONSTRAINED UNPREDICTABLE**, and can be one of the following:

- The CCSIDR2_EL1 read is treated as NOP.
- The CCSIDR2_EL1 read is **UNDEFINED**. If FEAT_IDST is implemented, this is permitted to be reported with EC syndrome value `0x18`.
- The CCSIDR2_EL1 read returns an **UNKNOWN** value.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, CCSIDR2_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b001, CRn = 0b0000, CRm = 0b0000, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_CCIDX) && IsFeatureImplemented(FEAT_AA64)) then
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
    else
        X{64}(t) = CCSIDR2_EL1();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = CCSIDR2_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = CCSIDR2_EL1();
end;
```
