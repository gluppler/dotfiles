# SPMACCESSR_EL1 — System Performance Monitors Access Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-spmaccessr_el1.html)

Controls access to System PMUs from EL0.

### Configuration

This register is present only when FEAT_SPMU is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SPMACCESSR_EL1 are **UNDEFINED**.

### Attributes

SPMACCESSR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:62]` | P31 |
| `[61:60]` | P30 |
| `[59:58]` | P29 |
| `[57:56]` | P28 |
| `[55:54]` | P27 |
| `[53:52]` | P26 |
| `[51:50]` | P25 |
| `[49:48]` | P24 |
| `[47:46]` | P23 |
| `[45:44]` | P22 |
| `[43:42]` | P21 |
| `[41:40]` | P20 |
| `[39:38]` | P19 |
| `[37:36]` | P18 |
| `[35:34]` | P17 |
| `[33:32]` | P16 |
| `[31:30]` | P15 |
| `[29:28]` | P14 |
| `[27:26]` | P13 |
| `[25:24]` | P12 |
| `[23:22]` | P11 |
| `[21:20]` | P10 |
| `[19:18]` | P9 |
| `[17:16]` | P8 |
| `[15:14]` | P7 |
| `[13:12]` | P6 |
| `[11:10]` | P5 |
| `[9:8]` | P4 |
| `[7:6]` | P3 |
| `[5:4]` | P2 |
| `[3:2]` | P1 |
| `[1:0]` | P0 |

#### P<m>, bits [2m+1:2m], for m = 31 to 0

System PMU \<m\> access. Controls access to System PMU \<m\>.

| P\<m\> | Meaning |
| --- | --- |
| 0b00 | `MRS` read and `MSR` write System register accesses to System PMU \<m\> at EL0 are trapped to EL1, unless the instruction generates a higher priority exception. |
| 0b01 | `MSR` write System register accesses to System PMU \<m\> at EL0 are trapped to EL1, unless the instruction generates a higher priority exception. |
| 0b11 | This control does not cause any instructions to be trapped. |

All other values are reserved.

The registers trapped by this control are:

AArch64: [SPMCNTENCLR_EL0](AArch64-spmcntenclr_el0.md), [SPMCNTENSET_EL0](AArch64-spmcntenset_el0.md), [SPMCR_EL0](AArch64-spmcr_el0.md), [SPMEVCNTR\<n\>_EL0](AArch64-spmevcntrn_el0.md), [SPMEVFILT2R\<n\>_EL0](AArch64-spmevfilt2rn_el0.md), [SPMEVFILTR\<n\>_EL0](AArch64-spmevfiltrn_el0.md), [SPMEVTYPER\<n\>_EL0](AArch64-spmevtypern_el0.md), [SPMOVSCLR_EL0](AArch64-spmovsclr_el0.md), and [SPMOVSSET_EL0](AArch64-spmovsset_el0.md).

This field is ignored by the PE when all of the following are true:

- EL2 is implemented and enabled in the current Security state.
- The Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H,TGE} is {1,1}.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m > UInt(ID_AA64DFR1_EL1.SYSPMUID), access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name SPMACCESSR_EL1 or SPMACCESSR_EL12 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SPMACCESSR_EL1
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b1001, CRm = 0b1101, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGRTR2_EL2().nSPMACCESSR_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x8E8);
    else
        X{64}(t) = SPMACCESSR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = SPMACCESSR_EL2();
    else
        X{64}(t) = SPMACCESSR_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = SPMACCESSR_EL1();
end;
```

```asm
MSR SPMACCESSR_EL1, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b1001, CRm = 0b1101, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT2) && ((HaveEL(EL3) && SCR_EL3().FGTEn2 == '0') || HDFGWTR2_EL2().nSPMACCESSR_EL1 == '0') then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().EnSPM == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x8E8) = X{64}(t);
    else
        SPMACCESSR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        SPMACCESSR_EL2() = X{64}(t);
    else
        SPMACCESSR_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    SPMACCESSR_EL1() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, SPMACCESSR_EL12
```

Encoding: `(op0 = 0b10, op1 = 0b101, CRn = 0b1001, CRm = 0b1101, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        X{64}(t) = NVMem(0x8E8);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = SPMACCESSR_EL1();
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        X{64}(t) = SPMACCESSR_EL1();
    else
        Undefined();
    end;
end;
```

#### When FEAT_VHE is implemented

```asm
MSR SPMACCESSR_EL12, <Xt>
```

Encoding: `(op0 = 0b10, op1 = 0b101, CRn = 0b1001, CRm = 0b1101, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SPMU) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().EnPM2 == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        NVMem(0x8E8) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && MDCR_EL3().EnPM2 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            SPMACCESSR_EL1() = X{64}(t);
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        SPMACCESSR_EL1() = X{64}(t);
    else
        Undefined();
    end;
end;
```
