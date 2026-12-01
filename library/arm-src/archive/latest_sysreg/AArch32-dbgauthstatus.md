# DBGAUTHSTATUS — Debug Authentication Status register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dbgauthstatus.html)

Provides information about the state of the **IMPLEMENTATION DEFINED** authentication interface for debug.

### Configuration

AArch32 System register DBGAUTHSTATUS bits [31:0] are architecturally mapped to AArch64 System register [DBGAUTHSTATUS_EL1[31:0]](AArch64-dbgauthstatus_el1.md).

AArch32 System register DBGAUTHSTATUS bits [31:0] are architecturally mapped to External register [DBGAUTHSTATUS_EL1[31:0]](ext-dbgauthstatus_el1.md).

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGAUTHSTATUS are **UNDEFINED**.

This register is required in all implementations.

### Attributes

DBGAUTHSTATUS is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:6]` | SNID |
| `[5:4]` | SID |
| `[3:2]` | NSNID |
| `[1:0]` | NSID |

#### Bits [31:8]

Reserved, **RES0**.

#### SNID, bits [7:6] when FEAT_Debugv8p4 is implemented

Secure Non-Invasive Debug.

This field has the same value as DBGAUTHSTATUS.SID.

#### Otherwise

Secure Non-Invasive Debug.

| SNID | Meaning |
| --- | --- |
| 0b00 | Secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalSecureNoninvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalSecureNoninvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

#### SID, bits [5:4]

Secure Invasive Debug.

| SID | Meaning |
| --- | --- |
| 0b00 | Secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalSecureInvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalSecureInvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

#### NSNID, bits [3:2] when FEAT_Debugv8p4 is implemented

Non-secure Non-invasive debug.

| NSNID | Meaning |
| --- | --- |
| 0b00 | Non-secure state is not implemented. |
| 0b11 | Implemented and enabled. EL3 is implemented or the Effective value of [SCR](AArch32-scr.md).NS is 1. |

All other values are reserved.

#### Otherwise

Non-secure Non-Invasive Debug.

| NSNID | Meaning |
| --- | --- |
| 0b00 | Non-secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalNoninvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalNoninvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

#### NSID, bits [1:0]

Non-secure Invasive Debug.

| NSID | Meaning |
| --- | --- |
| 0b00 | Non-secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalInvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalInvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0111, CRm = 0b1110, opc2 = 0b110)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL1) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL IN {EL1, EL2} && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && MDCR_EL2().[TDE,TDA] != '00' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x05);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HDCR().[TDE,TDA] != '00' then
        AArch32_TakeHypTrapException(0x05);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    else
        R(t) = DBGAUTHSTATUS();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    else
        R(t) = DBGAUTHSTATUS();
    end;
elsif PSTATE.EL == EL3 then
    R(t) = DBGAUTHSTATUS();
end;
```
