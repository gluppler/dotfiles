# PIRE0_EL1 — Permission Indirection Register 0 (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pire0_el1.html)

Stage 1 Permission Indirection Register for unprivileged access of the EL1&0 translation regime.

### Configuration

This register is present only when FEAT_S1PIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PIRE0_EL1 are **UNDEFINED**.

### Attributes

PIRE0_EL1 is a 64-bit register.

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

Represents stage 1 Base Permissions.

| Perm\<m\> | Meaning |
| --- | --- |
| 0b0000 | No access. Overlay applied. |
| 0b0001 | Read. Overlay applied. |
| 0b0010 | Execute. Overlay applied. |
| 0b0011 | Read and Execute. Overlay applied. |
| 0b0100 | Reserved. Treated as No access. Overlay applied. |
| 0b0101 | Read and Write. Overlay applied. |
| 0b0110 | Read, Write, and Execute. Overlay applied. WXN control applied. |
| 0b0111 | Read, Write, and Execute. Overlay applied. |
| 0b1000 | Read. Overlay not applied. |
| 0b1001 | If FEAT_GCS is implemented:<br>Read, GCS Read, and GCS Write. Overlay not applied.<br>Otherwise:<br>Reserved. Treated as No access. Overlay not applied. |
| 0b1010 | Read and Execute. Overlay not applied. |
| 0b1011 | Reserved. Treated as No access. Overlay not applied. |
| 0b1100 | Read and Write. Overlay not applied. |
| 0b1101 | Reserved. Treated as No access. Overlay not applied. |
| 0b1110 | Read, Write, and Execute. Overlay not applied. |
| 0b1111 | Reserved. Treated as No access. Overlay not applied. |

This field is permitted to be cached in a TLB.

When stage 1 Indirect Permission mechanism is disabled, this register is ignored.

If the Effective value of HCR_EL2.{NV, NV1} is {1, 1}, the Effective value of this field is `0b0000`.

Unless otherwise specified, the WXN control is not applied.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name PIRE0_EL1 or PIRE0_EL12 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PIRE0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1010, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TRVM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().nPIRE0_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().PIEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x290);
    else
        X{64}(t) = PIRE0_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = PIRE0_EL2();
    else
        X{64}(t) = PIRE0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PIRE0_EL1();
end;
```

```asm
MSR PIRE0_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1010, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && HCR_EL2().TVM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().nPIRE0_EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && SCR_EL3().PIEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x290) = X{64}(t);
    else
        PIRE0_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        PIRE0_EL2() = X{64}(t);
    else
        PIRE0_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PIRE0_EL1() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, PIRE0_EL12
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b1010, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        X{64}(t) = NVMem(0x290);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = PIRE0_EL1();
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        X{64}(t) = PIRE0_EL1();
    else
        Undefined();
    end;
end;
```

#### When FEAT_VHE is implemented

```asm
MSR PIRE0_EL12, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b1010, CRm = 0b0010, op2 = 0b010)`

```asl
if !(IsFeatureImplemented(FEAT_S1PIE) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        NVMem(0x290) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            PIRE0_EL1() = X{64}(t);
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        PIRE0_EL1() = X{64}(t);
    else
        Undefined();
    end;
end;
```
