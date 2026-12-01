# HACDBSCONS_EL2 — Hardware Accelerator for Cleaning Dirty State Consumer Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hacdbscons_el2.html)

Read index for HACDBS structure.

### Configuration

This register is present only when FEAT_HACDBS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to HACDBSCONS_EL2 are **UNDEFINED**.

### Attributes

HACDBSCONS_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:62]` | ERR_REASON |
| `[61:32]` | RES0 |
| `[31:19]` | RES0 |
| `[18:0]` | INDEX |

#### ERR_REASON, bits [63:62]

Reason for HACDBS error.

| ERR_REASON | Meaning |
| --- | --- |
| 0b00 | The PE has not experienced an error while processing the HACDBS. |
| 0b01 | STRUCTF - A read of an entry from the HACDBS has experienced a fault. |
| 0b10 | IPAF - An MMU fault was generated as part of processing the IPA in the HACDBS entry. |
| 0b11 | IPAHACF - An entry from the HACDBS experienced an error that is not an MMU fault. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [61:19]

Reserved, **RES0**.

#### INDEX, bits [18:0]

This field indicates the index of the HACDBS entry that will be read from next.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HACDBSCONS_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0011, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_HACDBS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HACDBSEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x308);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().HACDBSEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = HACDBSCONS_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = HACDBSCONS_EL2();
end;
```

```asm
MSR HACDBSCONS_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0010, CRm = 0b0011, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_HACDBS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().HACDBSEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x308) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().HACDBSEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        HACDBSCONS_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    HACDBSCONS_EL2() = X{64}(t);
end;
```
