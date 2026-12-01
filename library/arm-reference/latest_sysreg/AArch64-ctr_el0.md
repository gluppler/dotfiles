# CTR_EL0 — Cache Type Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-ctr_el0.html)

Provides information about the architecture of the caches.

### Configuration

AArch64 System register CTR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [CTR[31:0]](AArch32-ctr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CTR_EL0 are **UNDEFINED**.

### Attributes

CTR_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:44]` | RES0 |
| `[43:40]` | LSE2Size |
| `[39:38]` | RES0 |
| `[37:32]` | TminLine |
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

#### Bits [63:44]

Reserved, **RES0**.

#### LSE2Size, bits [43:40] when FEAT_LSE2 is implemented

Single-copy atomic granule size. Indicates the aligned quantity used to determine single-copy atomicity for loads and stores that are affected by FEAT_LSE2.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LSE2Size | Meaning |
| --- | --- |
| 0b0000 | Single-copy atomicity granule size is 2<sup>4</sup> bytes. |
| 0b0001 | Single-copy atomicity granule size is 2<sup>5</sup> bytes. |
| 0b0010 | Single-copy atomicity granule size is 2<sup>6</sup> bytes. |
| 0b0011 | Single-copy atomicity granule size is 2<sup>7</sup> bytes. |
| 0b0100 | Single-copy atomicity granule size is 2<sup>8</sup> bytes. |
| 0b0101 | Single-copy atomicity granule size is 2<sup>9</sup> bytes. |
| 0b0110 | Single-copy atomicity granule size is 2<sup>10</sup> bytes. |
| 0b0111 | Single-copy atomicity granule size is 2<sup>11</sup> bytes. |
| 0b1000 | Single-copy atomicity granule size is 2<sup>12</sup> bytes. |
| 0b1010 | Single-copy atomicity granule size is 2<sup>14</sup> bytes. |
| 0b1100 | Single-copy atomicity granule size is 2<sup>16</sup> bytes. |
| 0b1111 | Single-copy atomicity granule size is unbounded. |

All other values are reserved.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [39:38]

Reserved, **RES0**.

#### TminLine, bits [37:32] when FEAT_MTE2 is implemented

Tag minimum Line. Log<sub>2</sub> of the number of words covered by Allocation Tags in the smallest cache line of all caches between the PE and endpoint which can contain Allocation Tags and that are affected by cache maintenance operations performed by the PE that operate on Allocation Tags.

> - For an implementation with at least one unified data and tag cache before the PoC, where cache lines contain 64 bytes of data and 4 Allocation Tags, this will be log<sub>2</sub>(64/4) = 4, and the same as DminLine.
> - For an implementation with Allocation Tags in separate tag cache lines in each tag cache before the PoC, and 128 Allocation Tags per line, this will be log<sub>2</sub>(128*16/4) = 9.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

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

> If CTR_EL0.DIC is 1, instruction cache maintenance is not required after overwriting instructions, including for different VA aliases of the affected Locations, regardless of the value of CTR_EL0.L1Ip.

Access to this field is **RO**.

#### IDC, bit [28]

Data cache clean requirements for instruction to data coherence. The meaning of this bit is:

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IDC | Meaning |
| --- | --- |
| 0b0 | Data cache clean to the Point of Unification is required for instruction to data coherence, unless [CLIDR_EL1](AArch64-clidr_el1.md).LoC == `0b000` or ([CLIDR_EL1](AArch64-clidr_el1.md).LoUIS == `0b000` and [CLIDR_EL1](AArch64-clidr_el1.md).LoUU == `0b000`). |
| 0b1 | Data cache clean to the Point of Unification is not required for instruction to data coherence. |

If CTR_EL0.DIC is 1 then the value reported in this field must also be 1.

The Effective value of IDC is 1 if any of the following are true:

- CTR_EL0.IDC == 1.
- CLIDR_EL1.LoC == `0b000`.
- CLIDR_EL1.LoUIS == `0b000` and CLIDR_EL1.LoUU == `0b000`.

All PEs in the same Inner Shareable shareability domain must have a common Effective value of IDC.

Access to this field is **RO**.

#### CWG, bits [27:24]

Cache writeback granule. Log<sub>2</sub> of the number of words of the maximum size of memory that can be:

- Overwritten as a result of the eviction of a cache entry that has had a memory location in it modified.
- Cleaned as the result of a DC clean instruction.
- Invalidated as the result of a DC invalidate instruction.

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

From Armv8.0, the value `0b01` is reserved.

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
MRS <Xt>, CTR_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0000, CRm = 0b0000, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    UnimplementedIDRegister();
elsif EffectivelyAtEL0NotInHost() then
    if SCTLR_EL1().UCT == '0' then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && HCR_EL2().TID2 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().CTR_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = CTR_EL0();
    end;
elsif EffectivelyAtEL0InHost() then
    if SCTLR_EL2().UCT == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = CTR_EL0();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TID2 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().CTR_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        X{64}(t) = CTR_EL0();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = CTR_EL0();
elsif PSTATE.EL == EL3 then
    X{64}(t) = CTR_EL0();
end;
```
