# TRCIDR3 — Trace ID Register 3

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-trcidr3.html)

Returns the base architecture of the trace unit.

### Configuration

AArch64 System register TRCIDR3 bits [31:0] are architecturally mapped to External register [TRCIDR3[31:0]](ext-trcidr3.md).

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCIDR3 are **UNDEFINED**.

### Attributes

TRCIDR3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | NOOVERFLOW |
| `[30:28]` | NUMPROC[2:0] |
| `[27]` | SYSSTALL |
| `[26]` | STALLCTL |
| `[25]` | SYNCPR |
| `[24]` | TRCERR |
| `[23]` | RES0 |
| `[22]` | EXLEVEL_NS_EL2 |
| `[21]` | EXLEVEL_NS_EL1 |
| `[20]` | EXLEVEL_NS_EL0 |
| `[19]` | EXLEVEL_S_EL3 |
| `[18]` | EXLEVEL_S_EL2 |
| `[17]` | EXLEVEL_S_EL1 |
| `[16]` | EXLEVEL_S_EL0 |
| `[15:14]` | RES0 |
| `[13:12]` | NUMPROC[4:3] |
| `[11:0]` | CCITMIN |

#### Bits [63:32]

Reserved, **RES0**.

#### NOOVERFLOW, bit [31]

Indicates if overflow prevention is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NOOVERFLOW | Meaning |
| --- | --- |
| 0b0 | Overflow prevention is not implemented. |
| 0b1 | Overflow prevention is implemented. |

If TRCIDR3.STALLCTL == 0 then this field is 0.

Access to this field is **RO**.

#### NUMPROC, bits [13:12, 30:28]

Indicates the number of PEs available for tracing.

| NUMPROC | Meaning |
| --- | --- |
| 0b00000 | The trace unit can trace one PE. |

When FEAT_ETE is implemented, the only permitted value is `0b00000`.

The NUMPROC field is split as follows:

- NUMPROC[2:0] is TRCIDR3[30:28].
- NUMPROC[4:3] is TRCIDR3[13:12].

Access to this field is **RO**.

#### SYSSTALL, bit [27]

Indicates if stalling of the PE is permitted.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SYSSTALL | Meaning |
| --- | --- |
| 0b0 | Stalling of the PE is not permitted. |
| 0b1 | Stalling of the PE is permitted. |

The value of this field might be dynamic and change based on system conditions.

If TRCIDR3.STALLCTL == 0 then this field is 0.

Access to this field is **RO**.

#### STALLCTL, bit [26]

Indicates if trace unit implements stalling of the PE.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| STALLCTL | Meaning |
| --- | --- |
| 0b0 | Stalling of the PE is not implemented. |
| 0b1 | Stalling of the PE is implemented. |

Access to this field is **RO**.

#### SYNCPR, bit [25]

Indicates if an implementation has a fixed synchronization period.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SYNCPR | Meaning |
| --- | --- |
| 0b0 | [TRCSYNCPR](AArch64-trcsyncpr.md) is read/write so software can change the synchronization period. |
| 0b1 | [TRCSYNCPR](AArch64-trcsyncpr.md) is read-only so the synchronization period is fixed. |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is **RO**.

#### TRCERR, bit [24]

Indicates forced tracing of System Error exceptions is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TRCERR | Meaning |
| --- | --- |
| 0b0 | Forced tracing of System Error exceptions is not implemented. |
| 0b1 | Forced tracing of System Error exceptions is implemented. |

When FEAT_ETE is implemented, the only permitted value is 1.

Access to this field is **RO**.

#### Bit [23]

Reserved, **RES0**.

#### EXLEVEL_NS_EL2, bit [22]

Indicates if Non-secure EL2 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_NS_EL2 | Meaning |
| --- | --- |
| 0b0 | Non-secure EL2 is not implemented. |
| 0b1 | Non-secure EL2 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_NS_EL1, bit [21]

Indicates if Non-secure EL1 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_NS_EL1 | Meaning |
| --- | --- |
| 0b0 | Non-secure EL1 is not implemented. |
| 0b1 | Non-secure EL1 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_NS_EL0, bit [20]

Indicates if Non-secure EL0 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_NS_EL0 | Meaning |
| --- | --- |
| 0b0 | Non-secure EL0 is not implemented. |
| 0b1 | Non-secure EL0 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_S_EL3, bit [19]

Indicates if EL3 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_S_EL3 | Meaning |
| --- | --- |
| 0b0 | EL3 is not implemented. |
| 0b1 | EL3 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_S_EL2, bit [18]

Indicates if Secure EL2 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_S_EL2 | Meaning |
| --- | --- |
| 0b0 | Secure EL2 is not implemented. |
| 0b1 | Secure EL2 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_S_EL1, bit [17]

Indicates if Secure EL1 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_S_EL1 | Meaning |
| --- | --- |
| 0b0 | Secure EL1 is not implemented. |
| 0b1 | Secure EL1 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_S_EL0, bit [16]

Indicates if Secure EL0 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_S_EL0 | Meaning |
| --- | --- |
| 0b0 | Secure EL0 is not implemented. |
| 0b1 | Secure EL0 is implemented. |

Access to this field is **RO**.

#### Bits [15:14]

Reserved, **RES0**.

#### CCITMIN, bits [11:0] when TRCIDR0.TRCCCI == '0'

Indicates the minimum value that can be programmed in [TRCCCCTLR](AArch64-trcccctlr.md).THRESHOLD.

Reads as `0x000`.

Access to this field is **RO**.

#### when TRCIDR0.TRCCCI == '1'

Indicates the minimum value that can be programmed in [TRCCCCTLR](AArch64-trcccctlr.md).THRESHOLD.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CCITMIN | Meaning |
| --- | --- |
| 0x001..0xFFF | The minimum value that can be programmed in [TRCCCCTLR](AArch64-trcccctlr.md).THRESHOLD. |

The minimum value of this field is `0x001`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TRCIDR3
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b0000, CRm = 0b1011, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_ETE) && IsFeatureImplemented(FEAT_TRC_SR)) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && CPTR_EL3().TTA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if CPACR_EL1().TTA == '1' then
        AArch64_SystemAccessTrap(EL1, 0x18);
    elsif EL2Enabled() && !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRCID == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCIDR3();
    end;
elsif PSTATE.EL == EL2 then
    if !ELIsInHost(EL2) && CPTR_EL2().E2H0.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif ELIsInHost(EL2) && CPTR_EL2().E2H1.TTA == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && CPTR_EL3().TTA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCIDR3();
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TTA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCIDR3();
    end;
end;
```
