# MECID_A0_EL2 — Alternate MECID for EL2 and EL2&0 translation regimes

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mecid_a0_el2.html)

Alternate MECID for EL2 and EL2&0 accesses translated by [TTBR0_EL2](AArch64-ttbr0_el2.md).

### Configuration

This register is present only when FEAT_MEC is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to MECID_A0_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

MECID_A0_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | MECID |

#### Bits [63:16]

Reserved, **RES0**.

#### MECID, bits [15:0]

If MECIDWidth is less than 16 bits, bits[15:MECIDWidth] are **RES0**.

> MECIDWidth is defined in [MECIDR_EL2](AArch64-mecidr_el2.md).MECIDWidthm1.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MECID_A0_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1010, CRm = 0b1000, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_MEC) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().MECEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    if !IsCurrentSecurityState(SS_Realm) then
        Undefined();
    elsif HaveEL(EL3) && SCR_EL3().MECEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = MECID_A0_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = MECID_A0_EL2();
end;
```

```asm
MSR MECID_A0_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1010, CRm = 0b1000, op2 = 0b001)`

```asl
if !(IsFeatureImplemented(FEAT_MEC) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().MECEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    if !IsCurrentSecurityState(SS_Realm) then
        Undefined();
    elsif HaveEL(EL3) && SCR_EL3().MECEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        MECID_A0_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    MECID_A0_EL2() = X{64}(t);
end;
```
