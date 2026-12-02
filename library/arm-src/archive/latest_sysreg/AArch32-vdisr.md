# VDISR — Virtual Deferred Interrupt Status Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-vdisr.html)

Records that an SError exception has been consumed by an `ESB` instruction.

### Configuration

AArch32 System register VDISR bits [31:0] are architecturally mapped to AArch64 System register [VDISR_EL2[31:0]](AArch64-vdisr_el2.md).

This register is present only when FEAT_AA32EL1 is implemented and FEAT_RAS is implemented. Otherwise, direct accesses to VDISR are **UNDEFINED**.

If EL2 is not implemented, then VDISR is **RES0** from Monitor mode when SCR.NS == 1.

### Attributes

VDISR is a 32-bit register.

## Field descriptions

### When TTBCR.EAE == '0':

| Bits | Field |
| --- | --- |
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

#### A, bit [31]

Set to 1 when an `ESB` instruction defers a virtual SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:16]

Reserved, **RES0**.

#### AET, bits [15:14]

The value copied from [VDFSR](AArch32-vdfsr.md).AET.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [13]

Reserved, **RES0**.

#### ExT, bit [12]

The value copied from [VDFSR](AArch32-vdfsr.md).ExT.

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

- FS[4] is VDISR[10].
- FS[3:0] is VDISR[3:0].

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

### When TTBCR.EAE == '1':

| Bits | Field |
| --- | --- |
| `[31]` | A |
| `[30:16]` | RES0 |
| `[15:14]` | AET |
| `[13]` | RES0 |
| `[12]` | ExT |
| `[11:10]` | RES0 |
| `[9]` | LPAE |
| `[8:6]` | RES0 |
| `[5:0]` | STATUS |

#### A, bit [31]

Set to 1 when an `ESB` instruction defers a virtual SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:16]

Reserved, **RES0**.

#### AET, bits [15:14]

The value copied from [VDFSR](AArch32-vdfsr.md).AET.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [13]

Reserved, **RES0**.

#### ExT, bit [12]

The value copied from [VDFSR](AArch32-vdfsr.md).ExT.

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

Direct reads and writes of VDFSR are **UNDEFINED** if EL3 is implemented and using AArch32 in all Secure privileged modes other than Monitor mode.

An indirect write to VDISR made by an `ESB` instruction does not require an explicit synchronization operation for the value that is written to be observed by a direct read of [DISR](AArch32-disr.md) occurring in program order after the `ESB` instruction.

If EL2 is not implemented, then VDISR is **RES0** from Monitor mode when [SCR](AArch32-scr.md).NS == 1.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b0001, opc2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_RAS)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = VDISR();
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        R(t) = VDISR();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b1100, CRm = 0b0001, opc2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_RAS)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    VDISR() = R(t);
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        VDISR() = R(t);
    end;
end;
```

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1100, CRm = 0b0001, opc2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_RAS) && IsFeatureImplemented(FEAT_AA32EL1)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (HCR_EL2().AMO == '1' || (IsFeatureImplemented(FEAT_DoubleFault2) && IsHCRXEL2Enabled() && HCRX_EL2().TMEA == '1')) then
        R(t) = VDISR_EL2()[31:0];
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().AMO == '1' then
        R(t) = VDISR();
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && !Halted() && SCR_EL3().EA == '1' then
        R(t) = Zeros{32};
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && !Halted() && SCR().EA == '1' then
        R(t) = Zeros{32};
    else
        R(t) = DISR();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && !Halted() && SCR_EL3().EA == '1' then
        R(t) = Zeros{32};
    elsif HaveEL(EL3) && ELUsingAArch32(EL3) && !Halted() && SCR().EA == '1' then
        R(t) = Zeros{32};
    else
        R(t) = DISR();
    end;
elsif PSTATE.EL == EL3 then
    R(t) = DISR();
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b000, CRn = 0b1100, CRm = 0b0001, opc2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_RAS) && IsFeatureImplemented(FEAT_AA32EL1)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
        AArch32_TakeHypTrapException(0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && (HCR_EL2().AMO == '1' || (IsFeatureImplemented(FEAT_DoubleFault2) && IsHCRXEL2Enabled() && HCRX_EL2().TMEA == '1')) then
        VDISR_EL2()[31:0] = R(t);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().AMO == '1' then
        VDISR() = R(t);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && !Halted() && SCR_EL3().EA == '1' then
        return;
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) && !Halted() && SCR().EA == '1' then
        return;
    else
        DISR() = R(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && !Halted() && SCR_EL3().EA == '1' then
        return;
    elsif HaveEL(EL3) && ELUsingAArch32(EL3) && !Halted() && SCR().EA == '1' then
        return;
    else
        DISR() = R(t);
    end;
elsif PSTATE.EL == EL3 then
    DISR() = R(t);
end;
```
