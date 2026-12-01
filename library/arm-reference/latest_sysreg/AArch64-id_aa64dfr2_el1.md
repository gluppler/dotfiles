# ID_AA64DFR2_EL1 — AArch64 Debug Feature Register 2

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64dfr2_el1.html)

Provides top-level information about the debug system in AArch64.

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64DFR2_EL1 are **UNDEFINED**.

> Prior to the introduction of the features described by this register, this register was unnamed and reserved, **RES0** from EL1, EL2, and EL3.

### Attributes

ID_AA64DFR2_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | RES0 |
| `[27:24]` | TRBE_EXC |
| `[23:20]` | SPE_nVM |
| `[19:16]` | SPE_EXC |
| `[15:8]` | RES0 |
| `[7:4]` | BWE |
| `[3:0]` | STEP |

#### Bits [63:28]

Reserved, **RES0**.

#### TRBE_EXC, bits [27:24]

TRBE Profiling exception extension. Describes support for reporting trace buffer management events as TRBE Profiling exceptions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TRBE_EXC | Meaning |
| --- | --- |
| 0b0000 | TRBE Profiling exception not implemented. |
| 0b0001 | TRBE Profiling exception implemented. |

All other values are reserved.

FEAT_TRBE_EXC implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### SPE_nVM, bits [23:20]

Profiling Buffer physical address mode supported. Describes support for defining the Profiling Buffer using physical addresses or intermediate physical addresses.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SPE_nVM | Meaning |
| --- | --- |
| 0b0000 | Profiling Buffer physical address mode not implemented. |
| 0b0001 | Profiling Buffer physical address mode implemented. |

All other values are reserved.

FEAT_SPE_nVM implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### SPE_EXC, bits [19:16]

SPE Profiling exception extension. Describes support for reporting Profiling Buffer management events as SPE Profiling exceptions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SPE_EXC | Meaning |
| --- | --- |
| 0b0000 | SPE Profiling exception not implemented. |
| 0b0001 | SPE Profiling exception implemented. |

All other values are reserved.

FEAT_SPE_EXC implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### Bits [15:8]

Reserved, **RES0**.

#### BWE, bits [7:4]

Breakpoints and watchpoint enhancements.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BWE | Meaning |
| --- | --- |
| 0b0000 | This field does not indicate whether [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).MASK and address mismatch breakpoints are implemented. |
| 0b0001 | [DBGBCR\<n\>_EL1](AArch64-dbgbcrn_el1.md).MASK and address mismatch breakpoints are implemented. |
| 0b0010 | As `0b0001`, and address mismatch watchpoints are implemented. |

All other values are reserved.

FEAT_BWE implements the functionality identified by the value `0b0001`.

FEAT_BWE2 implements the functionality identified by the value `0b0010`.

From Armv9.5, the value `0b0001` is not permitted.

Access to this field is **RO**.

#### STEP, bits [3:0]

Enhanced Software Step Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| STEP | Meaning |
| --- | --- |
| 0b0000 | Execution from [MDSTEPOP_EL1](AArch64-mdstepop_el1.md) is not supported for Software Step. |
| 0b0001 | Execution from [MDSTEPOP_EL1](AArch64-mdstepop_el1.md) is supported for Software Step. |

All other values are reserved.

FEAT_STEP2 implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64DFR2_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0101, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    UnimplementedIDRegister();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_IDST) then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_AA64DFR2_EL1()) || ImpDefBool("ID_AA64DFR2_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64DFR2_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64DFR2_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64DFR2_EL1();
end;
```
