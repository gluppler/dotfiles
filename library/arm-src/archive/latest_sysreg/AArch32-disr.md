# DISR — Deferred Interrupt Status Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-disr.html)

Records that an SError exception has been consumed by an `ESB` instruction.

### Configuration

AArch32 System register DISR bits [31:0] are architecturally mapped to AArch64 System register [DISR_EL1[31:0]](AArch64-disr_el1.md).

This register is present only when FEAT_RAS is implemented and FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DISR are **UNDEFINED**.

### Attributes

DISR is a 32-bit register.

## Field descriptions

### When the ESB instruction is executed at EL2:

| Bits | Field |
| --- | --- |
| `[31]` | A |
| `[30:12]` | RES0 |
| `[11:10]` | AET |
| `[9]` | EA |
| `[8:6]` | RES0 |
| `[5:0]` | DFSC |

#### A, bit [31]

Set to 1 when an `ESB` instruction defers an asynchronous SError exception. If the implementation does not include any sources of SError exception that can be synchronized by an Error Synchronization Barrier, then this bit is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:12]

Reserved, **RES0**.

#### AET, bits [11:10]

Asynchronous Error Type. See the description of [HSR](AArch32-hsr.md).AET for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EA, bit [9]

External abort Type. See the description of [HSR](AArch32-hsr.md).EA for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [8:6]

Reserved, **RES0**.

#### DFSC, bits [5:0]

Fault Status Code. See the description of [HSR](AArch32-hsr.md).DFSC for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### When the ESB instruction is executed at EL0 or EL1 and TTBCR.EAE == '0':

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

Set to 1 when an `ESB` instruction defers an asynchronous SError exception. If the implementation does not include any sources of SError exception that can be synchronized by an Error Synchronization Barrier, then this bit is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:16]

Reserved, **RES0**.

#### AET, bits [15:14]

Asynchronous Error Type. See the description of [DFSR](AArch32-dfsr.md).AET for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [13]

Reserved, **RES0**.

#### ExT, bit [12]

External abort Type. See the description of [DFSR](AArch32-dfsr.md).ExT for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [11]

Reserved, **RES0**.

#### FS, bits [10, 3:0]

Fault Status Code. See the description of [DFSR](AArch32-dfsr.md).FS for an SError exception.

The FS field is split as follows:

- FS[4] is DISR[10].
- FS[3:0] is DISR[3:0].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### LPAE, bit [9]

Format.

| LPAE | Meaning |
| --- | --- |
| 0b0 | Using the Short-descriptor translation table format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [8:4]

Reserved, **RES0**.

### When the ESB instruction is executed at EL0 or EL1 and TTBCR.EAE == '1':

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

Set to 1 when an `ESB` instruction defers an asynchronous SError exception. If the implementation does not include any sources of SError exception that can be synchronized by an Error Synchronization Barrier, then this bit is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:16]

Reserved, **RES0**.

#### AET, bits [15:14]

Asynchronous Error Type. See the description of [DFSR](AArch32-dfsr.md).AET for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [13]

Reserved, **RES0**.

#### ExT, bit [12]

External abort Type. See the description of [DFSR](AArch32-dfsr.md).ExT for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [11:10]

Reserved, **RES0**.

#### LPAE, bit [9]

Format.

| LPAE | Meaning |
| --- | --- |
| 0b1 | Using the Long-descriptor translation table format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [8:6]

Reserved, **RES0**.

#### STATUS, bits [5:0]

Fault Status Code. See the description of [DFSR](AArch32-dfsr.md).FS for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

An indirect write to DISR made by an `ESB` instruction does not require an explicit synchronization operation for the value that is written to be observed by a direct read of DISR occurring in program order after the `ESB` instruction.

Accesses to this register use the following encodings in the System register encoding space:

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
