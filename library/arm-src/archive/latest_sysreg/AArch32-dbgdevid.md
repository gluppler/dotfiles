# DBGDEVID — Debug Device ID register 0

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-dbgdevid.html)

Adds to the information given by the [DBGDIDR](AArch32-dbgdidr.md) by describing other features of the debug implementation.

### Configuration

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DBGDEVID are **UNDEFINED**.

This register is required in all implementations.

### Attributes

DBGDEVID is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | CIDMask |
| `[27:24]` | AuxRegs |
| `[23:20]` | DoubleLock |
| `[19:16]` | VirtExtns |
| `[15:12]` | VectorCatch |
| `[11:8]` | BPAddrMask |
| `[7:4]` | WPAddrMask |
| `[3:0]` | PCSample |

#### CIDMask, bits [31:28]

Indicates the level of support for the Context ID matching breakpoint masking capability.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CIDMask | Meaning |
| --- | --- |
| 0b0000 | Context ID masking is not implemented. |
| 0b0001 | Context ID masking is implemented. |

All other values are reserved. The value of this for Armv8 is `0b0000`.

Access to this field is **RO**.

#### AuxRegs, bits [27:24]

Indicates support for Auxiliary registers.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| AuxRegs | Meaning |
| --- | --- |
| 0b0000 | None supported. |
| 0b0001 | Support for External Debug Auxiliary Control Register, [EDACR](ext-edacr.md). |

All other values are reserved.

Access to this field is **RO**.

#### DoubleLock, bits [23:20]

OS Double Lock implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DoubleLock | Meaning |
| --- | --- |
| 0b0000 | OS Double Lock is not implemented. [DBGOSDLR](AArch32-dbgosdlr.md) is RAZ/WI. |
| 0b0001 | OS Double Lock is implemented. [DBGOSDLR](AArch32-dbgosdlr.md) is RW. |

FEAT_DoubleLock implements the functionality identified by the value `0b0001`.

All other values are reserved.

Access to this field is **RO**.

#### VirtExtns, bits [19:16]

Indicates whether EL2 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| VirtExtns | Meaning |
| --- | --- |
| 0b0000 | EL2 is not implemented. |
| 0b0001 | EL2 is implemented. |

All other values are reserved.

Access to this field is **RO**.

#### VectorCatch, bits [15:12]

Defines the form of Vector Catch exception implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| VectorCatch | Meaning |
| --- | --- |
| 0b0000 | Address matching Vector Catch exception implemented. |
| 0b0001 | Exception matching Vector Catch exception implemented. |

All other values are reserved.

Access to this field is **RO**.

#### BPAddrMask, bits [11:8]

Indicates the level of support for the instruction address matching breakpoint masking capability.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BPAddrMask | Meaning |
| --- | --- |
| 0b0000 | Breakpoint address masking might be implemented. If not implemented, [DBGBCR\<n\>](AArch32-dbgbcrn.md)[28:24] is RAZ/WI. |
| 0b0001 | Breakpoint address masking is implemented. |
| 0b1111 | Breakpoint address masking is not implemented. [DBGBCR\<n\>](AArch32-dbgbcrn.md)[28:24] is **RES0**. |

All other values are reserved. The value of this for Armv8 is `0b1111`.

Access to this field is **RO**.

#### WPAddrMask, bits [7:4]

Indicates the level of support for the data address matching watchpoint masking capability.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| WPAddrMask | Meaning |
| --- | --- |
| 0b0000 | Watchpoint address masking might be implemented. If not implemented, [DBGWCR\<n\>](AArch32-dbgwcrn.md).MASK (Address mask) is RAZ/WI. |
| 0b0001 | Watchpoint address masking is implemented. |
| 0b1111 | Watchpoint address masking is not implemented. [DBGWCR\<n\>](AArch32-dbgwcrn.md).MASK (Address mask) is **RES0**. |

All other values are reserved. The value of this for Armv8 is `0b0001`.

Access to this field is **RO**.

#### PCSample, bits [3:0]

Indicates the level of PC Sample-based Profiling support using external debug registers.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PCSample | Meaning |
| --- | --- |
| 0b0000 | PC Sample-based Profiling Extension is not implemented in the external debug registers space. |
| 0b0010 | Only [EDPCSR](ext-edpcsr.md) and [EDCIDSR](ext-edcidsr.md) are implemented. This option is only permitted if EL3 and EL2 are not implemented. |
| 0b0011 | [EDPCSR](ext-edpcsr.md), [EDCIDSR](ext-edcidsr.md), and [EDVIDSR](ext-edvidsr.md) are implemented. |

All other values are reserved.

When FEAT_PCSRv8p2 is implemented, the only permitted value is `0b0000`.

> FEAT_PCSRv8p2 implements the PC Sample-based Profiling Extension in the Performance Monitors register space, as indicated by the value of [PMDEVID](pmu.pmdevid.md).PCSample.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1110, opc1 = 0b000, CRn = 0b0111, CRm = 0b0010, opc2 = 0b111)`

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
        R(t) = DBGDEVID();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && !ELUsingAArch32(EL3) && MDCR_EL3().TDA == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_AArch32SystemAccessTrap(EL3, 0x05);
        end;
    else
        R(t) = DBGDEVID();
    end;
elsif PSTATE.EL == EL3 then
    R(t) = DBGDEVID();
end;
```
