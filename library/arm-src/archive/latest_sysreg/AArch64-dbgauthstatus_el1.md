# DBGAUTHSTATUS_EL1 — Debug Authentication Status Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dbgauthstatus_el1.html)

Provides information about the state of the **IMPLEMENTATION DEFINED** authentication interface for debug.

### Configuration

AArch64 System register DBGAUTHSTATUS_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGAUTHSTATUS[31:0]](AArch32-dbgauthstatus.md).

AArch64 System register DBGAUTHSTATUS_EL1 bits [31:0] are architecturally mapped to External register [DBGAUTHSTATUS_EL1[31:0]](ext-dbgauthstatus_el1.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to DBGAUTHSTATUS_EL1 are **UNDEFINED**.

### Attributes

DBGAUTHSTATUS_EL1 is a 64-bit register.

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
| `[11:8]` | RES0 |
| `[7:6]` | SNID |
| `[5:4]` | SID |
| `[3:2]` | NSNID |
| `[1:0]` | NSID |

#### Bits [63:28]

Reserved, **RES0**.

#### RTNID, bits [27:26]

Root non-invasive debug.

This field has the same value as [DBGAUTHSTATUS_EL1](AArch64-dbgauthstatus_el1.md).RTID.

#### RTID, bits [25:24]

Root invasive debug.

| RTID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |
| 0b10 | Implemented and disabled.<br>`ExternalRootInvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled.<br>`ExternalRootInvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

If FEAT_RME is not implemented, the only permitted value is `0b00`.

#### Bits [23:16]

Reserved, **RES0**.

#### RLNID, bits [15:14]

Realm non-invasive debug.

This field has the same value as [DBGAUTHSTATUS_EL1](AArch64-dbgauthstatus_el1.md).RLID.

#### RLID, bits [13:12]

Realm invasive debug.

| RLID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |
| 0b10 | Implemented and disabled.<br>`ExternalRealmInvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled.<br>`ExternalRealmInvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

If FEAT_RME is not implemented, the only permitted value is `0b00`.

#### Bits [11:8]

Reserved, **RES0**.

#### SNID, bits [7:6] when FEAT_Debugv8p4 is implemented

Secure non-invasive debug.

This field has the same value as DBGAUTHSTATUS_EL1.SID.

#### Otherwise

Secure non-invasive debug.

| SNID | Meaning |
| --- | --- |
| 0b00 | Secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalSecureNoninvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalSecureNoninvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

#### SID, bits [5:4]

Secure invasive debug.

| SID | Meaning |
| --- | --- |
| 0b00 | Secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalSecureInvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalSecureInvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

#### NSNID, bits [3:2] when FEAT_Debugv8p4 is implemented

Non-secure non-invasive debug.

| NSNID | Meaning |
| --- | --- |
| 0b00 | Non-secure state is not implemented. |
| 0b11 | Implemented and enabled. EL3 is implemented or the Effective value of [SCR_EL3](AArch64-scr_el3.md).NS is 1. |

All other values are reserved.

#### Otherwise

Non-secure non-invasive debug.

| NSNID | Meaning |
| --- | --- |
| 0b00 | Non-secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalNoninvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalNoninvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

#### NSID, bits [1:0]

Non-secure invasive debug.

| NSID | Meaning |
| --- | --- |
| 0b00 | Non-secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalInvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalInvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, DBGAUTHSTATUS_EL1
```

Encoding: `(op0 = 0b10, op1 = 0b000, CRn = 0b0111, CRm = 0b1110, op2 = 0b110)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    Undefined();
elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().DBGAUTHSTATUS_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = DBGAUTHSTATUS_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = DBGAUTHSTATUS_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = DBGAUTHSTATUS_EL1();
end;
```
