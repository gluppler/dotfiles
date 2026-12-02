# TRCAUTHSTATUS — Trace Authentication Status Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-trcauthstatus.html)

Provides information about the state of the **IMPLEMENTATION DEFINED** authentication interface for debug.

For additional information, see the CoreSight Architecture Specification.

### Configuration

AArch64 System register TRCAUTHSTATUS bits [31:0] are architecturally mapped to External register [TRCAUTHSTATUS[31:0]](ext-trcauthstatus.md).

This register is present only when FEAT_ETE is implemented and System register access to the trace unit registers is implemented. Otherwise, direct accesses to TRCAUTHSTATUS are **UNDEFINED**.

### Attributes

TRCAUTHSTATUS is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | RES0 |
| `[27:26]` | RTNID |
| `[25:24]` | RTID |
| `[23:16]` | RES0 |
| `[15:14]` | RLNID |
| `[13:12]` | RLID |
| `[11:10]` | HNID |
| `[9:8]` | HID |
| `[7:6]` | SNID |
| `[5:4]` | SID |
| `[3:2]` | NSNID |
| `[1:0]` | NSID |

#### Bits [63:28]

Reserved, **RES0**.

#### RTNID, bits [27:26]

Root non-invasive debug.

This field has the same value as [DBGAUTHSTATUS_EL1](AArch64-dbgauthstatus_el1.md).RTNID.

#### RTID, bits [25:24]

Root invasive debug.

| RTID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |

#### Bits [23:16]

Reserved, **RES0**.

#### RLNID, bits [15:14]

Realm non-invasive debug.

This field has the same value as [DBGAUTHSTATUS_EL1](AArch64-dbgauthstatus_el1.md).RLNID.

#### RLID, bits [13:12]

Realm invasive debug.

| RLID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |

#### HNID, bits [11:10]

Hyp Non-invasive Debug. Indicates whether a separate enable control for EL2 non-invasive debug features is implemented and enabled.

| HNID | Meaning |
| --- | --- |
| 0b00 | Separate Hyp non-invasive debug enable not implemented, or EL2 non-invasive debug features not implemented. |
| 0b10 | Implemented and disabled. |
| 0b11 | Implemented and enabled. |

All other values are reserved.

This field reads as `0b00`.

#### HID, bits [9:8]

Hyp Invasive Debug. Indicates whether a separate enable control for EL2 invasive debug features is implemented and enabled.

| HID | Meaning |
| --- | --- |
| 0b00 | Separate Hyp invasive debug enable not implemented, or EL2 invasive debug features not implemented. |
| 0b10 | Implemented and disabled. |
| 0b11 | Implemented and enabled. |

All other values are reserved.

This field reads as `0b00`.

#### SNID, bits [7:6]

Secure Non-invasive Debug. Indicates whether Secure non-invasive debug features are implemented and enabled.

| SNID | Meaning |
| --- | --- |
| 0b00 | Secure non-invasive debug features not implemented. |
| 0b10 | Implemented and disabled. |
| 0b11 | Implemented and enabled. |

All other values are reserved.

When Secure state is implemented, this field reads as `0b10` or `0b11` depending whether Secure non-invasive debug is enabled.

When Secure state is not implemented, this field reads as `0b00`.

#### SID, bits [5:4]

Secure Invasive Debug. Indicates whether Secure invasive debug features are implemented and enabled.

| SID | Meaning |
| --- | --- |
| 0b00 | Secure invasive debug features not implemented. |
| 0b10 | Implemented and disabled. |
| 0b11 | Implemented and enabled. |

All other values are reserved.

This field reads as `0b00`.

#### NSNID, bits [3:2]

Non-secure Non-invasive Debug. Indicates whether Non-secure non-invasive debug features are implemented and enabled.

| NSNID | Meaning |
| --- | --- |
| 0b00 | Non-secure non-invasive debug features not implemented. |
| 0b10 | Implemented and disabled. |
| 0b11 | Implemented and enabled. |

All other values are reserved.

When Non-secure state is implemented, this field reads as `0b11`.

When Non-secure state is not implemented, this field reads as `0b00`.

#### NSID, bits [1:0]

Non-secure Invasive Debug. Indicates whether Non-secure invasive debug features are implemented and enabled.

| NSID | Meaning |
| --- | --- |
| 0b00 | Non-secure invasive debug features not implemented. |
| 0b10 | Implemented and disabled. |
| 0b11 | Implemented and enabled. |

All other values are reserved.

This field reads as `0b00`.

## Access Instructions

For implementations that support multiple access mechanisms, different access mechanisms can return different values for reads of TRCAUTHSTATUS if the authentication signals have changed and that change has not yet been synchronized by a Context synchronization event. This scenario can happen if, for example, the external debugger view is implemented separately from the system instruction view to allow for separate power domains, and so observes changes on the signals differently.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, TRCAUTHSTATUS
```

Encoding: `(op0 = 0b10, op1 = 0b001, CRn = 0b0111, CRm = 0b1110, op2 = 0b110)`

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
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().TRCAUTHSTATUS == '1' then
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
        X{64}(t) = TRCAUTHSTATUS();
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
        X{64}(t) = TRCAUTHSTATUS();
    end;
elsif PSTATE.EL == EL3 then
    if CPTR_EL3().TTA == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    elsif IsFeatureImplemented(FEAT_TRBE_EXT) && OSLSR_EL1().OSLK == '0' && HaltingAllowed() && EDSCR2().TTA == '1' then
        Halt(DebugHalt_SoftwareAccess);
    else
        X{64}(t) = TRCAUTHSTATUS();
    end;
end;
```
