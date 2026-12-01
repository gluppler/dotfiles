# CTR — Cache Type Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-ctr.html)

Provides information about the architecture of the caches.

### Configuration

AArch32 System register CTR bits [31:0] are architecturally mapped to AArch64 System register [CTR_EL0[31:0]](AArch64-ctr_el0.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to CTR are **UNDEFINED**.

### Attributes

CTR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | RES1 |
| `[30]` | RES0 |
| `[29]` | DIC |
| `[28]` | IDC |
| `[27:24]` | CWG |
| `[23:20]` | ERG |
| `[19:16]` | DminLine |
| `[15:14]` | L1Ip |
| `[13:4]` | RES0 |
| `[3:0]` | IminLine |

#### Bit [31]

Reserved, **RES1**.

#### Bit [30]

Reserved, **RES0**.

#### DIC, bit [29]

Instruction cache invalidation requirements for data to instruction coherence.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DIC | Meaning |
| --- | --- |
| 0b0 | Instruction cache invalidation to the Point of Unification is required for data to instruction coherence. |
| 0b1 | Instruction cache invalidation to the Point of Unification is not required for data to instruction coherence. |

All PEs in the same Inner Shareable shareability domain must have a common value of this field.

Access to this field is **RO**.

#### IDC, bit [28]

Data cache clean requirements for instruction to data coherence. The meaning of this bit is:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IDC | Meaning |
| --- | --- |
| 0b0 | Data cache clean to the Point of Unification is required for instruction to data coherence, unless [CLIDR](AArch32-clidr.md).LoC == `0b000` or ([CLIDR](AArch32-clidr.md).LoUIS == `0b000` and [CLIDR](AArch32-clidr.md).LoUU == `0b000`). |
| 0b1 | Data cache clean to the Point of Unification is not required for instruction to data coherence. |

If CTR.DIC is 1, then the value reported in this field must be 1.

The Effective value of IDC is 1 if any of the following are true:

- CTR.IDC == 1.
- CLIDR.LoC == `0b000`.
- CLIDR.LoUIS == `0b000` and CLIDR.LoUU == `0b000`.

All PEs in the same Inner Shareable shareability domain must have a common Effective value of IDC.

Access to this field is **RO**.

#### CWG, bits [27:24]

Cache writeback granule. Log<sub>2</sub> of the number of words of the maximum size of memory that can be overwritten as a result of the eviction of a cache entry that has had a memory location in it modified.

A value of `0b0000` indicates that this register does not provide Cache writeback granule information and either:

- The architectural maximum of 512 words (2KB) must be assumed.
- The Cache writeback granule can be determined from maximum cache line size encoded in the Cache Size ID Registers.

Values greater than `0b1001` are reserved.

Arm recommends that an implementation that does not support cache write-back implements this field as `0b0001`. This applies, for example, to an implementation that supports only write-through caches.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### ERG, bits [23:20]

Exclusives reservation granule. Log<sub>2</sub> of the number of words of the maximum size of the reservation granule that has been implemented for the Load-Exclusive and Store-Exclusive instructions.

The use of the value `0b0000` is deprecated.

The value `0b0001` and values greater than `0b1001` are reserved.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### DminLine, bits [19:16]

Log<sub>2</sub> of the number of words in the smallest cache line of all the data caches and unified caches between the PE and endpoint that are affected by data cache maintenance operations performed by the PE.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### L1Ip, bits [15:14]

Level 1 instruction cache policy. Indicates the indexing and tagging policy for the L1 instruction cache.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| L1Ip | Meaning |
| --- | --- |
| 0b00 | Reserved. |
| 0b01 | ASID-tagged Virtual Index, Virtual Tag (AIVIVT). |
| 0b10 | Virtual Index, Physical Tag (VIPT). |
| 0b11 | Physical Index, Physical Tag (PIPT). |

From Armv8.0, the value `0b01` is not permitted.

Access to this field is **RO**.

#### Bits [13:4]

Reserved, **RES0**.

#### IminLine, bits [3:0]

Log<sub>2</sub> of the number of words in the smallest cache line of all the instruction caches between the PE and endpoint that are affected by instruction cache maintenance operations performed by the PE.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b0000, CRm = 0b0000, opc2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TID2 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        R(t) = CTR();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = CTR();
elsif PSTATE.EL == EL3 then
    R(t) = CTR();
end;
```
