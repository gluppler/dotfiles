# MPAMCTL_EL1 — MPAM Control Register (EL1)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mpamctl_el1.html)

Controls the generation of MPAM information for memory requests when executing at EL1 and EL0.

### Configuration

AArch64 System register MPAMCTL_EL1 bit [63] is architecturally mapped to AArch64 System register [MPAMCTL_EL3[63]](AArch64-mpamctl_el3.md) when EL3 is implemented and EL1 is implemented.

AArch64 System register MPAMCTL_EL1 bit [63] is architecturally mapped to AArch64 System register [MPAMCTL_EL2[63]](AArch64-mpamctl_el2.md) when EL2 is implemented and EL1 is implemented.

This register is present only when FEAT_MPAMv2 is implemented. Otherwise, direct accesses to MPAMCTL_EL1 are **UNDEFINED**.

### Attributes

MPAMCTL_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | MPAMEN |
| `[62:53]` | RES0 |
| `[52]` | EN_ALT_IPMG |
| `[51]` | EN_ALT_IPARTID |
| `[50]` | EN_ALT_IPMG_EL0 |
| `[49]` | EN_ALT_IPARTID_EL0 |
| `[48:32]` | RES0 |
| `[31:0]` | RES0 |

#### MPAMEN, bit [63]

MPAM Enable. MPAM is enabled when MPAMEN == 1. When disabled, all PARTIDs and PMGs are output as their default value in the corresponding ID space.

| MPAMEN | Meaning |
| --- | --- |
| 0b0 | The default PARTID and default PMG are output in MPAM information from all Exception levels. |
| 0b1 | MPAM information is output based on the MPAMn_ELx register for ELn according to the MPAM configuration. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- Access to this field is **RAZ/WI** if all the following are true:
  - EL3 is implemented.
  - MPAMCTL_EL3.MPAMEN == '0'.
- Access to this field is **RAO/WI** if all the following are true:
  - EL3 is implemented.
  - MPAMCTL_EL3.MPAMEN == '1'.
- Access to this field is **RAZ/WI** if all the following are true:
  - EL2 is implemented.
  - MPAMCTL_EL2.MPAMEN == '0'.
- Access to this field is **RAO/WI** if all the following are true:
  - EL2 is implemented.
  - MPAMCTL_EL2.MPAMEN == '1'.

#### Bits [62:53]

Reserved, **RES0**.

#### EN_ALT_IPMG, bit [52] when MPAMIDR_EL1.HAS_INSTR_ALT_ID == '1'

Enables use of the alternative PMG configured in [MPAM1_EL1](AArch64-mpam1_el1.md).altPMG for instruction fetch accesses originating at EL1.

| EN_ALT_IPMG | Meaning |
| --- | --- |
| 0b0 | The alternative PMG configured in [MPAM1_EL1](AArch64-mpam1_el1.md).altPMG is not used for generating MPAM information for instruction fetch accesses. |
| 0b1 | The alternative PMG configured in [MPAM1_EL1](AArch64-mpam1_el1.md).altPMG is used for generating MPAM information for instruction fetch accesses. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EN_ALT_IPARTID, bit [51] when MPAMIDR_EL1.HAS_INSTR_ALT_ID == '1'

Enables use of the alternative PARTID configured in [MPAM1_EL1](AArch64-mpam1_el1.md).altPARTID for instruction fetch accesses originating at EL1.

| EN_ALT_IPARTID | Meaning |
| --- | --- |
| 0b0 | The alternative PARTID configured in [MPAM1_EL1](AArch64-mpam1_el1.md).altPARTID is not used for generating MPAM information for instruction fetch accesses. |
| 0b1 | The alternative PARTID configured in [MPAM1_EL1](AArch64-mpam1_el1.md).altPARTID is used for generating MPAM information for instruction fetch accesses. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EN_ALT_IPMG_EL0, bit [50] when MPAMIDR_EL1.HAS_INSTR_ALT_ID == '1'

Enables use of the alternative PMG configured in [MPAM0_EL1](AArch64-mpam0_el1.md).altPMG for instruction fetch accesses originating at EL0.

| EN_ALT_IPMG_EL0 | Meaning |
| --- | --- |
| 0b0 | The alternative PMG configured in [MPAM0_EL1](AArch64-mpam0_el1.md).altPMG is not used for generating MPAM information for instruction fetch accesses. |
| 0b1 | The alternative PMG configured in [MPAM0_EL1](AArch64-mpam0_el1.md).altPMG is used for generating MPAM information for instruction fetch accesses. |

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EN_ALT_IPARTID_EL0, bit [49] when MPAMIDR_EL1.HAS_INSTR_ALT_ID == '1'

Enables use of the alternative PARTID configured in [MPAM0_EL1](AArch64-mpam0_el1.md).altPARTID for instruction fetch accesses originating at EL0.

| EN_ALT_IPARTID_EL0 | Meaning |
| --- | --- |
| 0b0 | The alternative PARTID configured in [MPAM0_EL1](AArch64-mpam0_el1.md).altPARTID is not used for generating MPAM information for instruction fetch accesses. |
| 0b1 | The alternative PARTID configured in [MPAM0_EL1](AArch64-mpam0_el1.md).altPARTID is used for generating MPAM information for instruction fetch accesses. |

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, this bit has no effect on execution at EL0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [48:0]

Reserved, **RES0**.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name MPAMCTL_EL1 or MPAMCTL_EL12 are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MPAMCTL_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1010, CRm = 0b0101, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_MPAMv2) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMHCR_EL2().nTRAPMPAM1EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        X{64}(t) = NVMem(0x918);
    else
        X{64}(t) = MPAMCTL_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        X{64}(t) = MPAMCTL_EL2();
    else
        X{64}(t) = MPAMCTL_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = MPAMCTL_EL1();
end;
```

```asm
MSR MPAMCTL_EL1, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b1010, CRm = 0b0101, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_MPAMv2) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMHCR_EL2().nTRAPMPAM1EL1 == '0' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EffectiveHCR_EL2_NVx() IN {'111'} then
        NVMem(0x918) = X{64}(t);
    else
        MPAMCTL_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif ELIsInHost(EL2) then
        MPAMCTL_EL2() = X{64}(t);
    else
        MPAMCTL_EL1() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    MPAMCTL_EL1() = X{64}(t);
end;
```

#### When FEAT_VHE is implemented

```asm
MRS <Xt>, MPAMCTL_EL12
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b1010, CRm = 0b0101, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_MPAMv2) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        X{64}(t) = NVMem(0x918);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = MPAMCTL_EL1();
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        X{64}(t) = MPAMCTL_EL1();
    else
        Undefined();
    end;
end;
```

#### When FEAT_VHE is implemented

```asm
MSR MPAMCTL_EL12, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b101, CRn = 0b1010, CRm = 0b0101, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_MPAMv2) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() == '101' then
        NVMem(0x918) = X{64}(t);
    elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if ELIsInHost(EL2) then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_MPAMv2) && MPAMCTL_EL3().nTRAPLOWER == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            MPAMCTL_EL1() = X{64}(t);
        end;
    else
        Undefined();
    end;
elsif PSTATE.EL == EL3 then
    if ELIsInHost(EL2) then
        MPAMCTL_EL1() = X{64}(t);
    else
        Undefined();
    end;
end;
```
