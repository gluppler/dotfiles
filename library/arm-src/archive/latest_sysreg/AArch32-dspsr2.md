# DSPSR2 — Debug Saved Process State Register 2

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dspsr2.html)

Holds the saved process state for Debug state. On entering Debug state, PSTATE information is written to this register. On exiting Debug state, values are copied from this register to PSTATE.

### Configuration

AArch32 System register DSPSR2 bits [31:0] are architecturally mapped to AArch64 System register [DSPSR_EL0[63:32]](AArch64-dspsr_el0.md) when FEAT_Debugv8p9 is implemented.

This register is present only when FEAT_Debugv8p9 is implemented and FEAT_AA32 is implemented. Otherwise, direct accesses to DSPSR2 are **UNDEFINED**.

This register is a Special-purpose register.

### Attributes

DSPSR2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:5]` | RES0 |
| `[4]` | UINJ |
| `[3:0]` | RES0 |

#### Bits [31:5]

Reserved, **RES0**.

#### UINJ, bit [4] when FEAT_UINJ is implemented

Inject Undefined Instruction exception. Set to the value of PSTATE.UINJ on entering Debug state, and copied to PSTATE.UINJ on exiting Debug state.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [3:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b011, CRn = 0b0100, CRm = 0b0101, opc2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_Debugv8p9) && IsFeatureImplemented(FEAT_AA32)) then
    Undefined();
elsif !Halted() then
    Undefined();
else
    R(t) = DSPSR2();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b011, CRn = 0b0100, CRm = 0b0101, opc2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_Debugv8p9) && IsFeatureImplemented(FEAT_AA32)) then
    Undefined();
elsif !Halted() then
    Undefined();
else
    DSPSR2() = R(t);
end;
```
