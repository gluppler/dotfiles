# VSESR_EL3 — Virtual SError Exception Syndrome Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-vsesr_el3.html)

Provides the syndrome value reported to software when the Effective value of [SCR_EL3](AArch64-scr_el3.md).DSE is 1 on taking a delegated SError exception to EL2 or EL1, or on executing an `ESB` instruction at EL2 or EL1.

When the delegated SError exception injected using [SCR_EL3](AArch64-scr_el3.md).DSE is taken to EL2 using AArch64, then the syndrome value is reported in [ESR_EL2](AArch64-esr_el2.md).

When the delegated SError exception injected using [SCR_EL3](AArch64-scr_el3.md).DSE is taken to EL1 using AArch64, then the syndrome value is reported in [ESR_EL1](AArch64-esr_el1.md).

When the delegated SError exception injected using [SCR_EL3](AArch64-scr_el3.md).DSE is deferred by an `ESB` instruction, then the syndrome value is written to [VDISR_EL3](AArch64-vdisr_el3.md).

### Configuration

This register is present only when FEAT_E3DSE is implemented. Otherwise, direct accesses to VSESR_EL3 are **UNDEFINED**.

### Attributes

VSESR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:25]` | RES0 |
| `[24]` | IDS |
| `[23:0]` | ISS |

#### Bits [63:25]

Reserved, **RES0**.

#### IDS, bit [24]

When a delegated SError exception triggered by [SCR_EL3](AArch64-scr_el3.md).DSE is taken to EL2 or EL1 using AArch64, ESR_ELx[24] is set to VSESR_EL3.IDS.

When a delegated SError exception triggered by [SCR_EL3](AArch64-scr_el3.md).DSE is deferred by an `ESB` instruction, [VDISR_EL3](AArch64-vdisr_el3.md)[24] is set to VSESR_EL3.IDS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ISS, bits [23:0]

When a delegated SError exception triggered by [SCR_EL3](AArch64-scr_el3.md).DSE is taken to EL2 or EL1 using AArch64, ESR_ELx[23:0] is set to VSESR_EL3.ISS.

When a delegated SError exception triggered by [SCR_EL3](AArch64-scr_el3.md).DSE is deferred by an `ESB` instruction, [VDISR_EL3](AArch64-vdisr_el3.md)[23:0] is set to VSESR_EL3.ISS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, VSESR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0101, CRm = 0b0010, op2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_E3DSE) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = VSESR_EL3();
end;
```

```asm
MSR VSESR_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0101, CRm = 0b0010, op2 = 0b011)`

```asl
if !IsFeatureImplemented(FEAT_E3DSE) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    VSESR_EL3() = X{64}(t);
end;
```
