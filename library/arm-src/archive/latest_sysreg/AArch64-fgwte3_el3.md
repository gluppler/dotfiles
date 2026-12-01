# FGWTE3_EL3 — Fine-Grained Write Traps EL3

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-fgwte3_el3.html)

Provides controls for traps of `MSR` and `MSRR` writes to specified EL3 System registers.

### Configuration

This register is present only when EL3 is implemented, FEAT_FGWTE3 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to FGWTE3_EL3 are **UNDEFINED**.

### Attributes

FGWTE3_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:23]` | RES0 |
| `[22]` | GPCBW_EL3 |
| `[21]` | VBAR_EL3 |
| `[20]` | TTBR0_EL3 |
| `[19]` | TPIDR_EL3 |
| `[18]` | TCR_EL3 |
| `[17]` | SPMROOTCR_EL3 |
| `[16]` | SCTLR2_EL3 |
| `[15]` | SCTLR_EL3 |
| `[14]` | PIR_EL3 |
| `[13]` | MPAM3_EL3 |
| `[12]` | MECID_RL_A_EL3 |
| `[11]` | MDCR_EL3 |
| `[10]` | MAIR2_EL3 |
| `[9]` | MAIR_EL3 |
| `[8]` | GPTBR_EL3 |
| `[7]` | GPCCR_EL3 |
| `[6]` | GCSPR_EL3 |
| `[5]` | GCSCR_EL3 |
| `[4]` | AMAIR2_EL3 |
| `[3]` | AMAIR_EL3 |
| `[2]` | AFSR1_EL3 |
| `[1]` | AFSR0_EL3 |
| `[0]` | ACTLR_EL3 |

`MSR` accesses are trapped to EL3 and reported with EC syndrome value `0x18`.

`MSRR` accesses are trapped to EL3 and reported with EC syndrome value `0x14`.

The bits in this register are sticky. Writes to these bits have the following properties:

- A write of '0' is ignored.
- A write of '1' updates the bit to 1.

#### Bits [63:23]

Reserved, **RES0**.

#### GPCBW_EL3, bit [22] when FEAT_RME_GPC3 is implemented

Traps accesses of [GPCBW_EL3](AArch64-gpcbw_el3.md) to EL3.

| GPCBW_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### VBAR_EL3, bit [21]

Traps accesses of [VBAR_EL3](AArch64-vbar_el3.md) to EL3.

| VBAR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### TTBR0_EL3, bit [20]

Traps accesses of [TTBR0_EL3](AArch64-ttbr0_el3.md) to EL3.

| TTBR0_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### TPIDR_EL3, bit [19]

Traps accesses of [TPIDR_EL3](AArch64-tpidr_el3.md) to EL3.

| TPIDR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### TCR_EL3, bit [18]

Traps accesses of [TCR_EL3](AArch64-tcr_el3.md) to EL3.

| TCR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### SPMROOTCR_EL3, bit [17] when FEAT_RME is implemented and FEAT_SPMU is implemented

Traps accesses of [SPMROOTCR_EL3](AArch64-spmrootcr_el3.md) to EL3.

| SPMROOTCR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### SCTLR2_EL3, bit [16] when FEAT_SCTLR2 is implemented

Traps accesses of [SCTLR2_EL3](AArch64-sctlr2_el3.md) to EL3.

| SCTLR2_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### SCTLR_EL3, bit [15]

Traps accesses of [SCTLR_EL3](AArch64-sctlr_el3.md) to EL3.

| SCTLR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### PIR_EL3, bit [14] when FEAT_S1PIE is implemented

Traps accesses of [PIR_EL3](AArch64-pir_el3.md) to EL3.

| PIR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### MPAM3_EL3, bit [13] when FEAT_MPAM is implemented

Traps accesses of [MPAM3_EL3](AArch64-mpam3_el3.md) to EL3.

| MPAM3_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### MECID_RL_A_EL3, bit [12] when FEAT_MEC is implemented

Traps accesses of [MECID_RL_A_EL3](AArch64-mecid_rl_a_el3.md) to EL3.

| MECID_RL_A_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### MDCR_EL3, bit [11]

Traps accesses of [MDCR_EL3](AArch64-mdcr_el3.md) to EL3.

| MDCR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### MAIR2_EL3, bit [10] when FEAT_AIE is implemented

Traps accesses of [MAIR2_EL3](AArch64-mair2_el3.md) to EL3.

| MAIR2_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### MAIR_EL3, bit [9]

Traps accesses of [MAIR_EL3](AArch64-mair_el3.md) to EL3.

| MAIR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### GPTBR_EL3, bit [8] when FEAT_RME is implemented

Traps accesses of [GPTBR_EL3](AArch64-gptbr_el3.md) to EL3.

| GPTBR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### GPCCR_EL3, bit [7] when FEAT_RME is implemented

Traps accesses of [GPCCR_EL3](AArch64-gpccr_el3.md) to EL3.

| GPCCR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### GCSPR_EL3, bit [6] when FEAT_GCS is implemented

Traps accesses of [GCSPR_EL3](AArch64-gcspr_el3.md) to EL3.

| GCSPR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### GCSCR_EL3, bit [5] when FEAT_GCS is implemented

Traps accesses of [GCSCR_EL3](AArch64-gcscr_el3.md) to EL3.

| GCSCR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### AMAIR2_EL3, bit [4] when FEAT_AIE is implemented

Traps accesses of [AMAIR2_EL3](AArch64-amair2_el3.md) to EL3.

| AMAIR2_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### Otherwise

Reserved, **RES0**.

#### AMAIR_EL3, bit [3]

Traps accesses of [AMAIR_EL3](AArch64-amair_el3.md) to EL3.

| AMAIR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### AFSR1_EL3, bit [2]

Traps accesses of [AFSR1_EL3](AArch64-afsr1_el3.md) to EL3.

| AFSR1_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### AFSR0_EL3, bit [1]

Traps accesses of [AFSR0_EL3](AArch64-afsr0_el3.md) to EL3.

| AFSR0_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

#### ACTLR_EL3, bit [0]

Traps accesses of [ACTLR_EL3](AArch64-actlr_el3.md) to EL3.

| ACTLR_EL3 | Meaning |
| --- | --- |
| 0b0 | This control does not cause any instructions to be trapped. |
| 0b1 | `MSR` write accesses to the specified register are trapped to EL3 with EC syndrome value `0x18`. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **W1S**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, FGWTE3_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0001, op2 = 0b101)`

```asl
if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_FGWTE3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = FGWTE3_EL3();
end;
```

```asm
MSR FGWTE3_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0001, op2 = 0b101)`

```asl
if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_FGWTE3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    FGWTE3_EL3() = X{64}(t);
end;
```
