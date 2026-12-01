# MPAMBW3_EL3 — MPAM PE-side Maximum Bandwidth Control Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mpambw3_el3.html)

Enables software to configure a maximum fraction of memory bandwidth that the PE is permitted to use when executing at EL3 with its current PARTID.

### Configuration

This register is present only when FEAT_MPAM_PE_BW_CTRL is implemented. Otherwise, direct accesses to MPAMBW3_EL3 are **UNDEFINED**.

### Attributes

MPAMBW3_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | HW_SCALE_ENABLE |
| `[62]` | ENABLED |
| `[61]` | HARDLIM |
| `[60:50]` | RES0 |
| `[49]` | nTRAPLOWER |
| `[48:32]` | RES0 |
| `[31:0]` | MAX |

#### HW_SCALE_ENABLE, bit [63] when MPAMBWIDR_EL1.HAS_HW_SCALE == '1'

Enables hardware bandwidth scaling of the [MPAMBW3_EL3](AArch64-mpambw3_el3.md).MAX value.

| HW_SCALE_ENABLE | Meaning |
| --- | --- |
| 0b0 | PE-side memory bandwidth control hardware scaling at EL3 is disabled. |
| 0b1 | PE-side memory bandwidth control hardware scaling at EL3 is enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ENABLED, bit [62]

Enables the PE-side memory bandwidth control when at EL3.

| ENABLED | Meaning |
| --- | --- |
| 0b0 | The PE-side memory bandwidth control at EL3 is disabled. |
| 0b1 | The PE-side memory bandwidth control at EL3 is enabled. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### HARDLIM, bit [61]

PE-side Maximum Bandwidth Limit Behavior Selection.

| HARDLIM | Meaning |
| --- | --- |
| 0b0 | Soft limit: when [MPAMBW3_EL3](AArch64-mpambw3_el3.md).MAX bandwidth is exceeded, the PE is unregulated unless the downstream memory path is saturated. It is **IMPLEMENTATION DEFINED** how hardware determines when the downstream memory path is saturated. |
| 0b1 | Hard limit: when [MPAMBW3_EL3](AArch64-mpambw3_el3.md).MAX bandwidth is exceeded, the PE does not use any more bandwidth until the memory bandwidth for the PE falls below [MPAMBW3_EL3](AArch64-mpambw3_el3.md).MAX. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When MPAMBWIDR_EL1.MAX_LIM == '00', access to this field is **RW**.
- When MPAMBWIDR_EL1.MAX_LIM == '01', access to this field is **RAZ/WI**.
- When MPAMBWIDR_EL1.MAX_LIM == '10', access to this field is **RAO/WI**.

#### Bits [60:50]

Reserved, **RES0**.

#### nTRAPLOWER, bit [49]

Traps accesses to [MPAMBW2_EL2](AArch64-mpambw2_el2.md), [MPAMBWCAP_EL2](AArch64-mpambwcap_el2.md), [MPAMBW1_EL1](AArch64-mpambw1_el1.md), [MPAMBW0_EL1](AArch64-mpambw0_el1.md), [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md), [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md) from any lower EL to EL3.

| nTRAPLOWER | Meaning |
| --- | --- |
| 0b0 | Accesses to [MPAMBW2_EL2](AArch64-mpambw2_el2.md), [MPAMBWCAP_EL2](AArch64-mpambwcap_el2.md), [MPAMBW1_EL1](AArch64-mpambw1_el1.md), [MPAMBW0_EL1](AArch64-mpambw0_el1.md), [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md), [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md) from EL1 are trapped to EL3 with EC syndrome value `0x18`. |
| 0b1 | Accesses to [MPAMBW2_EL2](AArch64-mpambw2_el2.md), [MPAMBWCAP_EL2](AArch64-mpambwcap_el2.md), [MPAMBW1_EL1](AArch64-mpambw1_el1.md), [MPAMBW0_EL1](AArch64-mpambw0_el1.md), [MPAMBWSM_EL1](AArch64-mpambwsm_el1.md), [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md) from EL1 are not trapped by this mechanism. |

> This trap is higher priority than any of the traps controlled by MPAM _EL2 registers.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Bits [48:32]

Reserved, **RES0**.

#### MAX, bits [31:0]

### MAX encoding when MPAMBWIDR_EL1.HAS_HW_SCALE == '1' and MPAMBW3_EL3.HW_SCALE_ENABLE == '1'

| Bits | Field |
| --- | --- |
| `[31:0]` | MAX |

#### MAX, bits [31:0]

Maximum memory bandwidth allocated to the PE when executing at EL3 with its current PARTID.

The value is represented as a multiplier of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits [31:16] represent the integer part of the value.

Bits [15:(16 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD)] represent the fractional part of the value. When [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD indicates a width less than 16 bits, bits [(15 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD):0] are **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### MAX encoding when MPAMBWIDR_EL1.HAS_HW_SCALE == '0' or MPAMBW3_EL3.HW_SCALE_ENABLE == '0'

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | MAX |

#### Bits [31:16]

Reserved, **RES0**.

#### MAX, bits [15:0]

Maximum memory bandwidth allocated to the PE when executing at EL3 with its current PARTID.

The value is represented as a fraction of the available bandwidth for the PE. The value is represented in base-2 fixed-point format.

Bits [15:(16 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD)] represent the fractional part of the value. When [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD indicates a width less than 16 bits, bits [(15 - [MPAMBWIDR_EL1](AArch64-mpambwidr_el1.md).BWA_WD):0] are **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MPAMBW3_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0101, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = MPAMBW3_EL3();
end;
```

```asm
MSR MPAMBW3_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0101, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_MPAM_PE_BW_CTRL) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    MPAMBW3_EL3() = X{64}(t);
end;
```
