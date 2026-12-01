# VDISR_EL2 — Virtual Deferred Interrupt Status Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-vdisr_el2.html)

Records that a virtual SError exception has been consumed by an `ESB` instruction executed at EL1 or EL0.

An indirect write to VDISR_EL2 made by an `ESB` instruction does not require an explicit synchronization operation for the value written to be observed by a direct read of one of the following registers occurring in program order after the `ESB` instruction:

- [DISR_EL1](AArch64-disr_el1.md).
- [DISR](AArch32-disr.md).

### Configuration

AArch64 System register VDISR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [VDISR[31:0]](AArch32-vdisr.md).

This register is present only when FEAT_RAS is implemented. Otherwise, direct accesses to VDISR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

### Attributes

VDISR_EL2 is a 64-bit register.

## Field descriptions

### When EL1 is using AArch64:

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

Set to 1 when an `ESB` instruction defers a virtual SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:25]

Reserved, **RES0**.

#### IDS, bit [24]

The value copied from [VSESR_EL2](AArch64-vsesr_el2.md).IDS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ISS, bits [23:0]

The value copied from [VSESR_EL2](AArch64-vsesr_el2.md).ISS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### When EL1 is using AArch32 and VDISR_EL2.LPAE == '0':

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | A |
| `[30:16]` | RES0 |
| `[15:14]` | AET |
| `[13]` | RES0 |
| `[12]` | ExT |
| `[11]` | RES0 |
| `[10]` | FS[4] |
| `[9]` | LPAE |
| `[8:4]` | RES0 |
| `[3:0]` | FS[3:0] |

#### Bits [63:32]

Reserved, **RES0**.

#### A, bit [31]

Set to 1 when an `ESB` instruction defers a virtual SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:16]

Reserved, **RES0**.

#### AET, bits [15:14]

The value copied from [VSESR_EL2](AArch64-vsesr_el2.md).AET.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [13]

Reserved, **RES0**.

#### ExT, bit [12]

The value copied from [VSESR_EL2](AArch64-vsesr_el2.md).ExT.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [11]

Reserved, **RES0**.

#### FS, bits [10, 3:0]

Fault status code. Set to `0b10110` when an `ESB` instruction defers a virtual SError exception.

| FS | Meaning |
| --- | --- |
| 0b10110 | Asynchronous SError exception. |

All other values are reserved.

The FS field is split as follows:

- FS[4] is VDISR_EL2[10].
- FS[3:0] is VDISR_EL2[3:0].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### LPAE, bit [9]

Format.

Set to [TTBCR](AArch32-ttbcr.md).EAE when an `ESB` instruction defers a virtual SError exception.

| LPAE | Meaning |
| --- | --- |
| 0b0 | Using the Short-descriptor translation table format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [8:4]

Reserved, **RES0**.

### When EL1 is using AArch32 and VDISR_EL2.LPAE == '1':

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | A |
| `[30:16]` | RES0 |
| `[15:14]` | AET |
| `[13]` | RES0 |
| `[12]` | ExT |
| `[11:10]` | RES0 |
| `[9]` | LPAE |
| `[8:6]` | RES0 |
| `[5:0]` | STATUS |

#### Bits [63:32]

Reserved, **RES0**.

#### A, bit [31]

Set to 1 when an `ESB` instruction defers a virtual SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:16]

Reserved, **RES0**.

#### AET, bits [15:14]

The value copied from [VSESR_EL2](AArch64-vsesr_el2.md).AET.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [13]

Reserved, **RES0**.

#### ExT, bit [12]

The value copied from [VSESR_EL2](AArch64-vsesr_el2.md).ExT.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [11:10]

Reserved, **RES0**.

#### LPAE, bit [9]

Format.

Set to [TTBCR](AArch32-ttbcr.md).EAE when an `ESB` instruction defers a virtual SError exception.

| LPAE | Meaning |
| --- | --- |
| 0b1 | Using the Long-descriptor translation table format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [8:6]

Reserved, **RES0**.

#### STATUS, bits [5:0]

Fault status code. Set to `0b010001` when an `ESB` instruction defers a virtual SError exception.

| STATUS | Meaning |
| --- | --- |
| 0b010001 | Asynchronous SError exception. |

All other values are reserved.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

An indirect write to VDISR_EL2 made by an `ESB` instruction does not require an explicit synchronization operation for the value that is written to be observed by a direct read of one of the following registers occurring in program order after the `ESB` instruction:

- [DISR_EL1](AArch64-disr_el1.md).
- [DISR](AArch32-disr.md).

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, VDISR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b0001, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_RAS) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x500);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = VDISR_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = VDISR_EL2();
end;
```

```asm
MSR VDISR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1100, CRm = 0b0001, op2 = 0b001)`

```asl
if !IsFeatureImplemented(FEAT_RAS) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x500) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    VDISR_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    VDISR_EL2() = X{64}(t);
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
