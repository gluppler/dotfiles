# DSPSR_EL0 — Debug Saved Program Status Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dspsr_el0.html)

Holds the saved process state for Debug state. On entering Debug state, PSTATE information is written to this register. On exiting Debug state, values are copied from this register to PSTATE.

### Configuration

AArch64 System register DSPSR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [DSPSR[31:0]](AArch32-dspsr.md).

AArch64 System register DSPSR_EL0 bits [63:32] are architecturally mapped to AArch32 System register [DSPSR2[31:0]](AArch32-dspsr2.md) when FEAT_Debugv8p9 is implemented.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DSPSR_EL0 are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

DSPSR_EL0 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented and exiting Debug state to AArch32 state:

| Bits | Field |
| --- | --- |
| `[63:37]` | RES0 |
| `[36]` | UINJ |
| `[35:32]` | RES0 |
| `[31]` | N |
| `[30]` | Z |
| `[29]` | C |
| `[28]` | V |
| `[27]` | Q |
| `[26:25]` | IT[1:0] |
| `[24]` | DIT |
| `[23]` | SSBS |
| `[22]` | PAN |
| `[21]` | SS |
| `[20]` | IL |
| `[19:16]` | GE |
| `[15:10]` | IT[7:2] |
| `[9]` | E |
| `[8]` | A |
| `[7]` | I |
| `[6]` | F |
| `[5]` | T |
| `[4]` | M[4] |
| `[3:0]` | M[3:0] |

#### Bits [63:37]

Reserved, **RES0**.

#### UINJ, bit [36] when FEAT_UINJ is implemented

Inject Undefined Instruction exception. Copied to PSTATE.UINJ on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [35:32]

Reserved, **RES0**.

#### N, bit [31]

Negative Condition flag. Copied to PSTATE.N on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Z, bit [30]

Zero Condition flag. Copied to PSTATE.Z on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### C, bit [29]

Carry Condition flag. Copied to PSTATE.C on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### V, bit [28]

Overflow Condition flag. Copied to PSTATE.V on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Q, bit [27]

Overflow or saturation flag. Copied to PSTATE.Q on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### IT, bits [15:10, 26:25]

If-Then. Copied to PSTATE.IT on exiting Debug state.

On exiting Debug state, DSPSR_EL0.IT must contain a value that is valid for the instruction being returned to.

The IT field is split as follows:

- IT[1:0] is DSPSR_EL0[26:25].
- IT[7:2] is DSPSR_EL0[15:10].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### DIT, bit [24] when FEAT_DIT is implemented

Data Independent Timing. Copied to PSTATE.DIT on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SSBS, bit [23] when FEAT_SSBS is implemented

Speculative Store Bypass. Copied to PSTATE.SSBS on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PAN, bit [22] when FEAT_PAN is implemented

Privileged Access Never. Copied to PSTATE.PAN on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SS, bit [21]

Software Step. Copied to PSTATE.SS on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### IL, bit [20]

Illegal Execution state. Copied to PSTATE.IL on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### GE, bits [19:16]

Greater than or Equal flags. Copied to PSTATE.GE on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### E, bit [9]

Endianness. Copied to PSTATE.E on exiting Debug state.

If the implementation does not support big-endian operation, DSPSR_EL0.E is **RES0**. If the implementation does not support little-endian operation, DSPSR_EL0.E is **RES1**. On exiting Debug state, if the implementation does not support big-endian operation at the Exception level being returned to, DSPSR_EL0.E is **RES0**, and if the implementation does not support little-endian operation at the Exception level being returned to, DSPSR_EL0.E is **RES1**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### A, bit [8]

SError exception mask. Copied to PSTATE.A on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### I, bit [7]

IRQ interrupt mask. Copied to PSTATE.I on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### F, bit [6]

FIQ interrupt mask. Copied to PSTATE.F on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### T, bit [5]

T32 Instruction set state. Copied to PSTATE.T on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### M[4], bit [4]

Execution state. Copied to PSTATE.nRW on exiting Debug state.

| M[4] | Meaning |
| --- | --- |
| 0b1 | AArch32 execution state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### M[3:0], bits [3:0]

AArch32 Mode. Copied to PSTATE.M[3:0] on exiting Debug state.

| M[3:0] | Meaning | Applies when |
| --- | --- | --- |
| 0b0000 | User. |  |
| 0b0001 | FIQ. |  |
| 0b0010 | IRQ. |  |
| 0b0011 | Supervisor. |  |
| 0b0110 | Monitor. | When FEAT_EL3 is implemented |
| 0b0111 | Abort. |  |
| 0b1010 | Hyp. |  |
| 0b1011 | Undefined. |  |
| 0b1111 | System. |  |

Other values are reserved. If DSPSR_EL0.M[3:0] has a Reserved value, or a value for an unimplemented Exception level, exiting Debug state is an illegal return event, as described in 'Illegal return events from AArch64 state'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### When FEAT_AA64 is implemented and entering or exiting Debug state from or to AArch64 state:

| Bits | Field |
| --- | --- |
| `[63:37]` | RES0 |
| `[36]` | UINJ |
| `[35]` | PACM |
| `[34]` | EXLOCK |
| `[33]` | RES0 |
| `[32]` | PM |
| `[31]` | N |
| `[30]` | Z |
| `[29]` | C |
| `[28]` | V |
| `[27:26]` | RES0 |
| `[25]` | TCO |
| `[24]` | DIT |
| `[23]` | UAO |
| `[22]` | PAN |
| `[21]` | SS |
| `[20]` | IL |
| `[19:14]` | RES0 |
| `[13]` | ALLINT |
| `[12]` | SSBS |
| `[11:10]` | BTYPE |
| `[9]` | D |
| `[8]` | A |
| `[7]` | I |
| `[6]` | F |
| `[5]` | RES0 |
| `[4]` | M[4] |
| `[3:0]` | M[3:0] |

#### Bits [63:37]

Reserved, **RES0**.

#### UINJ, bit [36] when FEAT_UINJ is implemented

Inject Undefined Instruction exception. Set to the value of PSTATE.UINJ on entering Debug state, and copied to PSTATE.UINJ on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PACM, bit [35] when FEAT_PAuth_LR is implemented

PACM. Set to the value of PSTATE.PACM on entering Debug state, and copied to PSTATE.PACM on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EXLOCK, bit [34] when FEAT_GCS is implemented

Exception return state lock. Set to the value of PSTATE.EXLOCK on entering Debug state, and copied to PSTATE.EXLOCK on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [33]

Reserved, **RES0**.

#### PM, bit [32] when FEAT_EBEP is implemented

Profiling exception mask bit. Set to the value of PSTATE.PM on entering Debug state, and copied to PSTATE.PM on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### N, bit [31]

Negative Condition flag. Set to the value of PSTATE.N on entering Debug state, and copied to PSTATE.N on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Z, bit [30]

Zero Condition flag. Set to the value of PSTATE.Z on entering Debug state, and copied to PSTATE.Z on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### C, bit [29]

Carry Condition flag. Set to the value of PSTATE.C on entering Debug state, and copied to PSTATE.C on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### V, bit [28]

Overflow Condition flag. Set to the value of PSTATE.V on entering Debug state, and copied to PSTATE.V on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [27:26]

Reserved, **RES0**.

#### TCO, bit [25] when FEAT_MTE is implemented

Tag Check Override. Set to the value of PSTATE.TCO on entering Debug state, and copied to PSTATE.TCO on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DIT, bit [24] when FEAT_DIT is implemented

Data Independent Timing. Set to the value of PSTATE.DIT on entering Debug state, and copied to PSTATE.DIT on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### UAO, bit [23] when FEAT_UAO is implemented

User Access Override. Set to the value of PSTATE.UAO on entering Debug state, and copied to PSTATE.UAO on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PAN, bit [22] when FEAT_PAN is implemented

Privileged Access Never. Set to the value of PSTATE.PAN on entering Debug state, and copied to PSTATE.PAN on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SS, bit [21]

Software Step. Set to the value of PSTATE.SS on entering Debug state, and conditionally copied to PSTATE.SS on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### IL, bit [20]

Illegal Execution state. Set to the value of PSTATE.IL on entering Debug state, and copied to PSTATE.IL on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [19:14]

Reserved, **RES0**.

#### ALLINT, bit [13] when FEAT_NMI is implemented

All IRQ or FIQ interrupts mask. Set to the value of PSTATE.ALLINT on entering Debug state, and copied to PSTATE.ALLINT on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SSBS, bit [12] when FEAT_SSBS is implemented

Speculative Store Bypass. Set to the value of PSTATE.SSBS on entering Debug state, and copied to PSTATE.SSBS on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### BTYPE, bits [11:10] when FEAT_BTI is implemented

Branch Type Indicator. Set to the value of PSTATE.BTYPE on entering Debug state, and copied to PSTATE.BTYPE on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### D, bit [9]

Debug exception mask. Set to the value of PSTATE.D on entering Debug state, and copied to PSTATE.D on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### A, bit [8]

SError exception mask. Set to the value of PSTATE.A on entering Debug state, and copied to PSTATE.A on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### I, bit [7]

IRQ interrupt mask. Set to the value of PSTATE.I on entering Debug state, and copied to PSTATE.I on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### F, bit [6]

FIQ interrupt mask. Set to the value of PSTATE.F on entering Debug state, and copied to PSTATE.F on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [5]

Reserved, **RES0**.

#### M[4], bit [4]

Execution state. Set to 0, the value of PSTATE.nRW, on entering Debug state from AArch64 state, and copied to PSTATE.nRW on exiting Debug state.

| M[4] | Meaning |
| --- | --- |
| 0b0 | AArch64 execution state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### M[3:0], bits [3:0]

AArch64 Exception level and selected Stack Pointer.

| M[3:0] | Meaning | Applies when |
| --- | --- | --- |
| 0b0000 | EL0. |  |
| 0b0100 | EL1 with SP_EL0 (EL1t). |  |
| 0b0101 | EL1 with SP_EL1 (EL1h). |  |
| 0b1000 | EL2 with SP_EL0 (EL2t). |  |
| 0b1001 | EL2 with SP_EL2 (EL2h). |  |
| 0b1100 | EL3 with SP_EL0 (EL3t). | When FEAT_EL3 is implemented |
| 0b1101 | EL3 with SP_EL3 (EL3h). | When FEAT_EL3 is implemented |

Other values are reserved. If DSPSR_EL0.M[3:0] has a Reserved value, or a value for an unimplemented Exception level, exiting Debug state is an illegal return event, as described in 'Illegal return events from AArch64 state'.

The bits in this field are interpreted as follows:

- M[3:2] is set to the value of PSTATE.EL on entering Debug state and copied to PSTATE.EL on exiting Debug state.
- M[1] is unused and is 0 for all non-reserved values.
- M[0] is set to the value of PSTATE.SP on entering Debug state and copied to PSTATE.SP on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, DSPSR_EL0
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0101, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif !Halted() then
    Undefined();
else
    X{64}(t) = DSPSR_EL0();
end;
```

```asm
MSR DSPSR_EL0, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b0100, CRm = 0b0101, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif !Halted() then
    Undefined();
else
    DSPSR_EL0() = X{64}(t);
end;
```
