# CCSIDR2 — Current Cache Size ID Register 2

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ccsidr2.html)

Provides information about the architecture of the currently selected cache.

### Configuration

AArch32 System register CCSIDR2 bits [31:0] are architecturally mapped to AArch64 System register [CCSIDR2_EL1[31:0]](AArch64-ccsidr2_el1.md).

AArch32 System register CCSIDR2 bits [31:0] are architecturally mapped to AArch64 System register [CCSIDR_EL1[63:32]](AArch64-ccsidr_el1.md).

This register is present only when FEAT_AA32EL1 is implemented and FEAT_CCIDX is implemented. Otherwise, direct accesses to CCSIDR2 are **UNDEFINED**.

The implementation includes one CCSIDR2 for each cache that it can access. [CSSELR](AArch32-csselr.md) and the Security state select which Cache Size ID Register is accessible.

### Attributes

CCSIDR2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:0]` | NumSets |

#### Bits [31:24]

Reserved, **RES0**.

#### NumSets, bits [23:0]

(Number of sets in cache) - 1, therefore a value of 0 indicates 1 set in the cache. The number of sets does not have to be a power of 2.

## Access Instructions

If [CSSELR](AArch32-csselr.md).{Level, InD} is programmed to a cache level that is not implemented, then on a read of the CCSIDR2 the behavior is **CONSTRAINED UNPREDICTABLE**, and can be one of the following:

- The CCSIDR2 read is treated as NOP.
- The CCSIDR2 read is **UNDEFINED**.
- The CCSIDR2 read returns an **UNKNOWN** value.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b001, CRn = 0b0000, CRm = 0b0000, opc2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_CCIDX)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T0 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T0 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TID2 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_EVT) && HCR_EL2().TID4 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID2 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && IsFeatureImplemented(FEAT_EVT) && HCR2().TID4 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = CCSIDR2();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = CCSIDR2();
elsif PSTATE.EL == EL3 then
    R(t) = CCSIDR2();
end;
```
