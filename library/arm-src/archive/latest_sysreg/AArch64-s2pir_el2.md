# S2PIR_EL2 — Stage 2 Permission Indirection Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-s2pir_el2.html)

Stage 2 Permission Indirection Register for EL1&0 translation regime.

### Configuration

This register is present only when FEAT_S2PIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to S2PIR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

S2PIR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | Perm15 |
| `[59:56]` | Perm14 |
| `[55:52]` | Perm13 |
| `[51:48]` | Perm12 |
| `[47:44]` | Perm11 |
| `[43:40]` | Perm10 |
| `[39:36]` | Perm9 |
| `[35:32]` | Perm8 |
| `[31:28]` | Perm7 |
| `[27:24]` | Perm6 |
| `[23:20]` | Perm5 |
| `[19:16]` | Perm4 |
| `[15:12]` | Perm3 |
| `[11:8]` | Perm2 |
| `[7:4]` | Perm1 |
| `[3:0]` | Perm0 |

#### Perm<m>, bits [4m+3:4m], for m = 15 to 0

Represents stage 2 Base Permissions.

| Perm\<m\> | Meaning |
| --- | --- |
| 0b0000 | No Access. |
| 0b0001 | Reserved - treated as No Access. |
| 0b0010 | MRO. |
| 0b0011 | MRO-TL1. |
| 0b0100 | WO. |
| 0b0101 | Reserved - treated as No Access. |
| 0b0110 | MRO-TL0. |
| 0b0111 | MRO-TL01. |
| 0b1000 | RO. |
| 0b1001 | RO+uX. |
| 0b1010 | RO+pX. |
| 0b1011 | RO+puX. |
| 0b1100 | RW. |
| 0b1101 | RW+uX. |
| 0b1110 | RW+pX. |
| 0b1111 | RW+puX. |

This field is permitted to be cached in a TLB.

When stage 2 Indirect Permission mechanism is disabled, the contents of this register are ignored.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, S2PIR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1010, CRm = 0b0010, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_S2PIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        X{64}(t) = NVMem(0x2B0);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = S2PIR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = S2PIR_EL2();
end;
```

```asm
MSR S2PIR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b1010, CRm = 0b0010, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_S2PIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'1x1'} then
        NVMem(0x2B0) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        S2PIR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    S2PIR_EL2() = X{64}(t);
end;
```
