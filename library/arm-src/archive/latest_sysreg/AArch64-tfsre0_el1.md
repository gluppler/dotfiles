# TFSRE0_EL1 — Tag Fault Status Register (EL0).

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tfsre0_el1.html)

Holds accumulated Tag Check Faults occurring at EL0 that are not taken precisely.

### Configuration

This register is present only when FEAT_MTE_ASYNC is implemented or FEAT_MTE2 is implemented. Otherwise, direct accesses to TFSRE0_EL1 are **UNDEFINED**.

### Attributes

TFSRE0_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_MTE_ASYNC is not implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RAZ |
| `[31:0]` | RAZ |

#### Bits [63:0]

Reserved, RAZ.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:2]` | RES0 |
| `[1]` | TF1 |
| `[0]` | TF0 |

#### Bits [63:2]

Reserved, **RES0**.

#### TF1, bit [1]

Tag Check Fault. Asynchronously set to 1 when a Tag Check Fault using a virtual address with bit[55] == '1' occurs.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### TF0, bit [0]

Tag Check Fault. Asynchronously set to 1 when a Tag Check Fault using a virtual address with bit[55] == '0' occurs.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TFSRE0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0101, CRm = 0b0110, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && !ELIsInHost(EL0) && !(IsFeatureImplemented(FEAT_MTE2) && HCR_EL2().ATA == '1') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = TFSRE0_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = TFSRE0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = TFSRE0_EL1();
end;
```

```asm
MSR TFSRE0_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0101, CRm = 0b0110, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && !ELIsInHost(EL0) && !(IsFeatureImplemented(FEAT_MTE2) && HCR_EL2().ATA == '1') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        TFSRE0_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        TFSRE0_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    TFSRE0_EL1() = X{64}(t);
end;
```
