# PMCFGR — Performance Monitors Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmcfgr.html)

Contains PMU-specific configuration data.

### Configuration

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMCFGR are **RES0**.

PMCFGR is in the Core power domain.

### Attributes

PMCFGR is a:

- 64-bit register when FEAT_PMUv3_EXT64 is implemented
- 32-bit register otherwise

This register is part of the [PMU](pmu.md) block.

## Field descriptions

### When FEAT_PMUv3_EXT64 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | NCG |
| `[27:23]` | RES0 |
| `[22]` | SS |
| `[21]` | FZO |
| `[20]` | RES0 |
| `[19]` | UEN |
| `[18]` | WT |
| `[17]` | NA |
| `[16]` | EX |
| `[15]` | CCD |
| `[14]` | CC |
| `[13:8]` | SIZE |
| `[7:0]` | N |

#### Bits [63:32]

Reserved, **RES0**.

#### NCG, bits [31:28]

Defines the number of counter groups implemented, minus one.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NCG | Meaning |
| --- | --- |
| 0b0000 | One counter group implemented. |
| 0b0001 | Two counter groups implemented. |

All other values are reserved.

FEAT_PMUv3_ICNTR implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### Bits [27:23]

Reserved, **RES0**.

#### SS, bit [22]

Snapshot supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SS | Meaning |
| --- | --- |
| 0b0 | Snapshot mechanism not supported. The locations `0x600`-`0x7FC` and `0xE30`-`0xE3C` are **IMPLEMENTATION DEFINED**. |
| 0b1 | Snapshot mechanism supported.<br>If FEAT_PMUv3_SS is implemented, then the following registers are implemented:<br>• [PMEVCNTSVR\<n\>_EL1](pmu.pmevcntsvrn_el1.md).<br>• [PMCCNTSVR_EL1](pmu.pmccntsvr_el1.md).<br>• If FEAT_PMUv3_ICNTR is implemented, [PMICNTSVR_EL1](pmu.pmicntsvr_el1.md).<br>• [PMSSCR_EL1](pmu.pmsscr_el1.md).<br>Otherwise, locations `0x600`-`0x7FC` and `0xE30`-`0xE3C` contain **IMPLEMENTATION DEFINED** snapshot registers. |

FEAT_PMUv3_SS implements the functionality identified by the value 1.

If FEAT_PMUv3_SS is not implemented, a PMU might include an **IMPLEMENTATION DEFINED** snapshot mechanism, including one using the **IMPLEMENTATION DEFINED** registers `0x600`-`0x7FC` and `0xE30`-`0xE3C`.

Access to this field is **RO**.

#### FZO, bit [21]

Freeze-on-overflow supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FZO | Meaning |
| --- | --- |
| 0b0 | Freeze-on-overflow mechanism is not supported. [PMCR_EL0](pmu.pmcr_el0.md).FZO is **RES0**. |
| 0b1 | Freeze-on-overflow mechanism is supported. [PMCR_EL0](pmu.pmcr_el0.md).FZO is RW. |

FEAT_PMUv3p7 implements the functionality added by the value 1.

From Armv8.7, if FEAT_PMUv3 is implemented, the only permitted value is 1.

Access to this field is **RO**.

#### Bit [20]

Reserved, **RES0**.

#### UEN, bit [19]

User-mode Enable Register supported. [PMUSERENR_EL0](AArch64-pmuserenr_el0.md) is not visible in the external debug interface, so this bit is RAZ.

Reads as `0b0`.

Access to this field is **RO**.

#### WT, bit [18]

This feature is not supported, so this bit is RAZ.

Reads as `0b0`.

Access to this field is **RO**.

#### NA, bit [17]

This feature is not supported, so this bit is RAZ.

Reads as `0b0`.

Access to this field is **RO**.

#### EX, bit [16]

Export supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EX | Meaning |
| --- | --- |
| 0b0 | [PMCR_EL0](pmu.pmcr_el0.md).X is **RES0**. |
| 0b1 | [PMCR_EL0](pmu.pmcr_el0.md).X is read/write. |

Access to this field is **RO**.

#### CCD, bit [15]

Cycle counter has prescale.

This is **RES1** if AArch32 is supported, and RAZ otherwise.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CCD | Meaning |
| --- | --- |
| 0b0 | [PMCR_EL0](pmu.pmcr_el0.md).D is **RES0**. |
| 0b1 | [PMCR_EL0](pmu.pmcr_el0.md).D is read/write. |

Access to this field is **RO**.

#### CC, bit [14]

Dedicated cycle counter (counter 31) supported.

Reads as `0b1`.

Access to this field is **RO**.

#### SIZE, bits [13:8]

Size of counters, minus one. This field defines the size of the largest counter implemented by the Performance Monitors Unit.

From Armv8.0, the largest counter is 64-bits, so the value of this field is `0b111111`.

This field is used by software to determine the spacing of the counters in the memory-map. From Armv8.0, the counters are a doubleword-aligned addresses.

Reads as `0b111111`.

Access to this field is **RO**.

#### N, bits [7:0]

Number of counters accessible, minus one.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| N | Meaning |
| --- | --- |
| 0x00 | Only [PMCCNTR_EL0](pmu.pmccntr_el0.md) accessible. |
| 0x01..0x20 | Number of counters accessible, 2 to 33, minus one. |

All other values are reserved.

If FEAT_PMUv3_ICNTR is implemented, then the value `0x00` is not permitted.

The count includes:

- The cycle counter, [PMCCNTR_EL0](pmu.pmccntr_el0.md).
- If FEAT_PMUv3_ICNTR is implemented, the Instruction Counter, [PMICNTR_EL0](pmu.pmicntr_el0.md).

When FEAT_PMUv3_EXTPMN is implemented and the access to this register is not a Most secure access, the following apply:

- If FEAT_PMUv3_ICNTR is not implemented, this field reads as the Effective value of [PMCCR](pmu.pmccr.md).EPMN.
- If FEAT_PMUv3_ICNTR is implemented, this field reads as the Effective value of [PMCCR](pmu.pmccr.md).EPMN plus one.

Otherwise, the following apply:

- If FEAT_PMUv3_ICNTR is not implemented, this field reads as the number of event counters implemented.
- If FEAT_PMUv3_ICNTR is implemented, this field reads as the number of event counters implemented plus one.

For example, if PMCFGR.N == `0x07`, then:

- There are eight counters in total.
- If FEAT_PMUv3_ICNTR is not implemented, this comprises 7 event counters and the cycle counter.
- If FEAT_PMUv3_ICNTR is implemented, this comprises 6 event counters, the cycle counter, and the instruction counter.

The maximum number of event counters is 31.

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:28]` | NCG |
| `[27:23]` | RES0 |
| `[22]` | SS |
| `[21]` | FZO |
| `[20]` | RES0 |
| `[19]` | UEN |
| `[18]` | WT |
| `[17]` | NA |
| `[16]` | EX |
| `[15]` | CCD |
| `[14]` | CC |
| `[13:8]` | SIZE |
| `[7:0]` | N |

#### NCG, bits [31:28]

Defines the number of counter groups implemented, minus one.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NCG | Meaning |
| --- | --- |
| 0b0000 | One counter group implemented. |
| 0b0001 | Two counter groups implemented. |

All other values are reserved.

FEAT_PMUv3_ICNTR implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### Bits [27:23]

Reserved, **RES0**.

#### SS, bit [22]

Snapshot supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SS | Meaning |
| --- | --- |
| 0b0 | Snapshot mechanism not supported. The locations `0x600`-`0x7FC` and `0xE30`-`0xE3C` are **IMPLEMENTATION DEFINED**. |
| 0b1 | Snapshot mechanism supported.<br>If FEAT_PMUv3_SS is implemented, then the following registers are implemented:<br>• [PMEVCNTSVR\<n\>_EL1](pmu.pmevcntsvrn_el1.md).<br>• [PMCCNTSVR_EL1](pmu.pmccntsvr_el1.md).<br>• If FEAT_PMUv3_ICNTR is implemented, [PMICNTSVR_EL1](pmu.pmicntsvr_el1.md).<br>• [PMSSCR_EL1](pmu.pmsscr_el1.md).<br>Otherwise, locations `0x600`-`0x7FC` and `0xE30`-`0xE3C` contain **IMPLEMENTATION DEFINED** snapshot registers. |

FEAT_PMUv3_SS implements the functionality identified by the value 1.

If FEAT_PMUv3_SS is not implemented, a PMU might include an **IMPLEMENTATION DEFINED** snapshot mechanism, including one using the **IMPLEMENTATION DEFINED** registers `0x600`-`0x7FC` and `0xE30`-`0xE3C`.

Access to this field is **RO**.

#### FZO, bit [21]

Freeze-on-overflow supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FZO | Meaning |
| --- | --- |
| 0b0 | Freeze-on-overflow mechanism is not supported. [PMCR_EL0](pmu.pmcr_el0.md).FZO is **RES0**. |
| 0b1 | Freeze-on-overflow mechanism is supported. [PMCR_EL0](pmu.pmcr_el0.md).FZO is RW. |

FEAT_PMUv3p7 implements the functionality added by the value 1.

From Armv8.7, if FEAT_PMUv3 is implemented, the only permitted value is 1.

Access to this field is **RO**.

#### Bit [20]

Reserved, **RES0**.

#### UEN, bit [19]

User-mode Enable Register supported. [PMUSERENR_EL0](AArch64-pmuserenr_el0.md) is not visible in the external debug interface, so this bit is RAZ.

Reads as `0b0`.

Access to this field is **RO**.

#### WT, bit [18]

This feature is not supported, so this bit is RAZ.

Reads as `0b0`.

Access to this field is **RO**.

#### NA, bit [17]

This feature is not supported, so this bit is RAZ.

Reads as `0b0`.

Access to this field is **RO**.

#### EX, bit [16]

Export supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EX | Meaning |
| --- | --- |
| 0b0 | [PMCR_EL0](pmu.pmcr_el0.md).X is **RES0**. |
| 0b1 | [PMCR_EL0](pmu.pmcr_el0.md).X is read/write. |

Access to this field is **RO**.

#### CCD, bit [15]

Cycle counter has prescale.

This is **RES1** if AArch32 is supported, and RAZ otherwise.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CCD | Meaning |
| --- | --- |
| 0b0 | [PMCR_EL0](pmu.pmcr_el0.md).D is **RES0**. |
| 0b1 | [PMCR_EL0](pmu.pmcr_el0.md).D is read/write. |

Access to this field is **RO**.

#### CC, bit [14]

Dedicated cycle counter (counter 31) supported.

Reads as `0b1`.

Access to this field is **RO**.

#### SIZE, bits [13:8]

Size of counters, minus one. This field defines the size of the largest counter implemented by the Performance Monitors Unit.

From Armv8.0, the largest counter is 64-bits, so the value of this field is `0b111111`.

This field is used by software to determine the spacing of the counters in the memory-map. From Armv8.0, the counters are a doubleword-aligned addresses.

Reads as `0b111111`.

Access to this field is **RO**.

#### N, bits [7:0]

Number of counters accessible, minus one.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| N | Meaning |
| --- | --- |
| 0x00 | Only [PMCCNTR_EL0](pmu.pmccntr_el0.md) accessible. |
| 0x01..0x20 | Number of counters accessible, 2 to 33, minus one. |

All other values are reserved.

If FEAT_PMUv3_ICNTR is implemented, then the value `0x00` is not permitted.

The count includes:

- The cycle counter, [PMCCNTR_EL0](pmu.pmccntr_el0.md).
- If FEAT_PMUv3_ICNTR is implemented, the Instruction Counter, [PMICNTR_EL0](pmu.pmicntr_el0.md).

When FEAT_PMUv3_EXTPMN is implemented and the access to this register is not a Most secure access, the following apply:

- If FEAT_PMUv3_ICNTR is not implemented, this field reads as the Effective value of [PMCCR](pmu.pmccr.md).EPMN.
- If FEAT_PMUv3_ICNTR is implemented, this field reads as the Effective value of [PMCCR](pmu.pmccr.md).EPMN plus one.

Otherwise, the following apply:

- If FEAT_PMUv3_ICNTR is not implemented, this field reads as the number of event counters implemented.
- If FEAT_PMUv3_ICNTR is implemented, this field reads as the number of event counters implemented plus one.

For example, if PMCFGR.N == `0x07`, then:

- There are eight counters in total.
- If FEAT_PMUv3_ICNTR is not implemented, this comprises 7 event counters and the cycle counter.
- If FEAT_PMUv3_ICNTR is implemented, this comprises 6 event counters, the cycle counter, and the instruction counter.

The maximum number of event counters is 31.

Access to this field is **RO**.

## Access Instructions

> `AllowExternalPMUAccess()` has a new definition from Armv8.4. Refer to the Pseudocode definitions for more information.

Accesses to this register use the following encodings:

#### When FEAT_PMUv3_EXT64 is implemented

[63:0] Accessible at offset `0xE00` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.

#### When FEAT_PMUv3_EXT32 is implemented

[31:0] Accessible at offset `0xE00` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
