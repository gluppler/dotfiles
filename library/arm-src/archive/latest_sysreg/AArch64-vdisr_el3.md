# VDISR_EL3 — Virtual Deferred Interrupt Status Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-vdisr_el3.html)

Records that a delegated SError exception has been consumed by an `ESB` instruction executed at EL2, EL1, or EL0 when the Effective value of [SCR_EL3](AArch64-scr_el3.md).DSE is 1.

An indirect write to VDISR_EL3 made by an `ESB` instruction does not require an explicit synchronization operation for the value written to be observed by a direct read of [DISR_EL1](AArch64-disr_el1.md) occurring in program order after the `ESB` instruction.

### Configuration

This register is present only when FEAT_E3DSE is implemented. Otherwise, direct accesses to VDISR_EL3 are **UNDEFINED**.

> The encoding for this register is subject to change.

### Attributes

VDISR_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | A |
| `[30:25]` | RES0 |
| `[24]` | IDS |
| `[23:0]` | ISS |

#### Bits [63:32]

Reserved, **RES0**.

#### A, bit [31]

Set to 1 when an `ESB` instruction defers a delegated SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:25]

Reserved, **RES0**.

#### IDS, bit [24]

The value copied from [VSESR_EL3](AArch64-vsesr_el3.md).IDS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ISS, bits [23:0]

The value copied from [VSESR_EL3](AArch64-vsesr_el3.md).ISS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

An indirect write to VDISR_EL3 made by an `ESB` instruction does not require an explicit synchronization operation for the value that is written to be observed by a direct read of [DISR_EL1](AArch64-disr_el1.md) occurring in program order after the `ESB` instruction.

> The accessibility pseudocode for [DISR_EL1](AArch64-disr_el1.md) has not been updated to show the effect of VDISR_EL3.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, VDISR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b0001, op2 = 0b001)`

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
    X{64}(t) = VDISR_EL3();
end;
```

```asm
MSR VDISR_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1100, CRm = 0b0001, op2 = 0b001)`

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
    VDISR_EL3() = X{64}(t);
end;
```

```asm
MRS <Xt>, DISR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b0001, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_RAS) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && (HCR_EL2().AMO == '1' || (IsFeatureImplemented(FEAT_DoubleFault2) && IsHCRXEL2Enabled() && HCRX_EL2().TMEA == '1')) then
        X{64}(t) = VDISR_EL2();
    elsif HaveEL(EL3) && EffectiveSCR_EL3_EnDSE() == '1' then
        X{64}(t) = VDISR_EL3();
    elsif HaveEL(EL3) && !Halted() && SCR_EL3().EA == '1' then
        X{64}(t) = Zeros{64};
    else
        X{64}(t) = DISR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && EffectiveSCR_EL3_EnDSE() == '1' then
        X{64}(t) = VDISR_EL3();
    elsif HaveEL(EL3) && !Halted() && SCR_EL3().EA == '1' then
        X{64}(t) = Zeros{64};
    else
        X{64}(t) = DISR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = DISR_EL1();
end;
```

```asm
MSR DISR_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1100, CRm = 0b0001, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_RAS) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && (HCR_EL2().AMO == '1' || (IsFeatureImplemented(FEAT_DoubleFault2) && IsHCRXEL2Enabled() && HCRX_EL2().TMEA == '1')) then
        VDISR_EL2() = X{64}(t);
    elsif HaveEL(EL3) && EffectiveSCR_EL3_EnDSE() == '1' then
        VDISR_EL3() = X{64}(t);
    elsif HaveEL(EL3) && !Halted() && SCR_EL3().EA == '1' then
        return;
    else
        DISR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && EffectiveSCR_EL3_EnDSE() == '1' then
        VDISR_EL3() = X{64}(t);
    elsif HaveEL(EL3) && !Halted() && SCR_EL3().EA == '1' then
        return;
    else
        DISR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    DISR_EL1() = X{64}(t);
end;
```
