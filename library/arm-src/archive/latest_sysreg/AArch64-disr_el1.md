# DISR_EL1 — Deferred Interrupt Status Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-disr_el1.html)

Records that an SError exception has been consumed by an `ESB` instruction.

### Configuration

AArch64 System register DISR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DISR[31:0]](AArch32-disr.md).

This register is present only when FEAT_RAS is implemented. Otherwise, direct accesses to DISR_EL1 are **UNDEFINED**.

### Attributes

DISR_EL1 is a 64-bit register.

## Field descriptions

### When DISR_EL1.IDS == '0':

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | A |
| `[30:25]` | RES0 |
| `[24]` | IDS |
| `[23:18]` | RES0 |
| `[17:16]` | WU |
| `[15:13]` | RES0 |
| `[12:10]` | AET |
| `[9]` | EA |
| `[8]` | RES0 |
| `[7]` | WnRV |
| `[6]` | WnR |
| `[5:0]` | DFSC |

#### Bits [63:32]

Reserved, **RES0**.

#### A, bit [31]

Set to 1 when an `ESB` instruction defers an asynchronous SError exception. If the implementation does not include any sources of SError exception that can be synchronized by an Error Synchronization Barrier, then this bit is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:25]

Reserved, **RES0**.

#### IDS, bit [24]

Indicates the deferred SError exception type.

| IDS | Meaning |
| --- | --- |
| 0b0 | Deferred error uses architecturally-defined format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [23:18]

Reserved, **RES0**.

#### WU, bits [17:16] when FEAT_RASv2 is implemented

Write update. See the description of ESR_ELx.WU for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [15:13]

Reserved, **RES0**.

#### AET, bits [12:10]

Asynchronous Error Type. See the description of ESR_ELx.AET for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### EA, bit [9]

External abort Type. See the description of ESR_ELx.EA for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [8]

Reserved, **RES0**.

#### WnRV, bit [7] when FEAT_RASv2 is implemented

Write-not-Read Valid. See the description of ESR_ELx.WnRV for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### WnR, bit [6] when FEAT_RASv2 is implemented

Write-not-Read. See the description of ESR_ELx.WnR for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DFSC, bits [5:0]

Fault Status Code. See the description of ESR_ELx.DFSC for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### When DISR_EL1.IDS == '1':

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

Set to 1 when an `ESB` instruction defers an asynchronous SError exception. If the implementation does not include any sources of SError exception that can be synchronized by an Error Synchronization Barrier, then this bit is **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [30:25]

Reserved, **RES0**.

#### IDS, bit [24]

Indicates the deferred SError exception type.

| IDS | Meaning |
| --- | --- |
| 0b1 | Deferred error uses **IMPLEMENTATION DEFINED** format. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ISS, bits [23:0]

**IMPLEMENTATION DEFINED** syndrome. See the description of ESR_ELx[23:0] for an SError exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

An indirect write to DISR_EL1 made by an `ESB` instruction does not require an explicit synchronization operation for the value that is written to be observed by a direct read of DISR_EL1 occurring in program order after the `ESB` instruction.

Accesses to this register use the following encodings in the System register encoding space:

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
