# ID_DFR0_EL1 — AArch32 Debug Feature Register 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_dfr0_el1.html)

Provides top-level information about the debug system in AArch32 state.

Must be interpreted with the Main ID Register, [MIDR_EL1](AArch64-midr_el1.md).

For general information about the interpretation of the ID registers see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

AArch64 System register ID_DFR0_EL1 bits [31:0] are architecturally mapped to AArch32 System register [ID_DFR0[31:0]](AArch32-id_dfr0.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_DFR0_EL1 are **UNDEFINED**.

### Attributes

ID_DFR0_EL1 is a 64-bit register.

## Field descriptions

### When FEAT_AA32 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:28]` | TraceFilt |
| `[27:24]` | PerfMon |
| `[23:20]` | MProfDbg |
| `[19:16]` | MMapTrc |
| `[15:12]` | CopTrc |
| `[11:8]` | MMapDbg |
| `[7:4]` | CopSDbg |
| `[3:0]` | CopDbg |

#### Bits [63:32]

Reserved, **RES0**.

#### TraceFilt, bits [31:28]

Armv8.4 Self-hosted Trace Extension version.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TraceFilt | Meaning |
| --- | --- |
| 0b0000 | Armv8.4 Self-hosted Trace Extension not implemented. |
| 0b0001 | Armv8.4 Self-hosted Trace Extension implemented. |

All other values are reserved.

FEAT_TRF implements the functionality identified by the value `0b0001`.

From Armv8.4, if FEAT_ETMv4 is implemented, the value `0b0000` is not permitted.

If FEAT_ETE is implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### PerfMon, bits [27:24]

Performance Monitors Extension version.

This field does not follow the standard ID scheme, but uses the alternative ID scheme described in 'Alternative ID scheme used for the Performance Monitors Extension version'

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PerfMon | Meaning |
| --- | --- |
| 0b0000 | Performance Monitors Extension not implemented. |
| 0b0001 | Performance Monitors Extension, PMUv1 implemented. |
| 0b0010 | Performance Monitors Extension, PMUv2 implemented. |
| 0b0011 | Performance Monitors Extension, PMUv3 implemented. |
| 0b0100 | PMUv3 for Armv8.1. As `0b0011`, and adds support for:<br>• Extended 16-bit [PMEVTYPER\<n\>](AArch32-pmevtypern.md).evtCount field.<br>• If EL2 is implemented, the [HDCR](AArch32-hdcr.md).HPMD control. |
| 0b0101 | PMUv3 for Armv8.4. As `0b0100`, and adds support for the [PMMIR](AArch32-pmmir.md) register. |
| 0b0110 | PMUv3 for Armv8.5. As `0b0101`, and adds support for:<br>• 64-bit event counters.<br>• If EL2 is implemented, the [HDCR](AArch32-hdcr.md).HCCD control.<br>• If EL3 is implemented, the [MDCR_EL3](AArch64-mdcr_el3.md).SCCD control. |
| 0b0111 | PMUv3 for Armv8.7. As `0b0110`, and adds support for:<br>• The [PMCR](AArch32-pmcr.md).FZO and, if EL2 is implemented, [HDCR](AArch32-hdcr.md).HPMFZO controls.<br>• If EL3 is implemented, the [MDCR_EL3](AArch64-mdcr_el3.md).{MPMX,MCCD} controls. |
| 0b1000 | PMUv3 for Armv8.8. As `0b0111`, and:<br>• Extends the Common event number space to include `0x0040` to `0x00BF` and `0x4040` to `0x40BF`.<br>• Removes the **CONSTRAINED UNPREDICTABLE** behaviors if a reserved or unimplemented PMU event number is selected. |
| 0b1001 | PMUv3 for Armv8.9. As `0b1000`, and:<br>• Updates the definitions of existing PMU events.<br>• Adds support for the [EDECR](ext-edecr.md).PME control. |
| 0b1111 | **IMPLEMENTATION DEFINED** form of performance monitors supported, PMUv3 not supported. Arm does not recommend this value for new implementations. |

All other values are reserved.

FEAT_PMUv3 implements the functionality identified by the value `0b0011`.

FEAT_PMUv3p1 implements the functionality identified by the value `0b0100`.

FEAT_PMUv3p4 implements the functionality identified by the value `0b0101`.

FEAT_PMUv3p5 implements the functionality identified by the value `0b0110`.

FEAT_PMUv3p7 implements the functionality identified by the value `0b0111`.

FEAT_PMUv3p8 implements the functionality identified by the value `0b1000`.

FEAT_PMUv3p9 implements the functionality identified by the value `0b1001`.

In any Armv8 implementation, the values `0b0001` and `0b0010` are not permitted.

From Armv8.1, if FEAT_PMUv3 is implemented, the value `0b0011` is not permitted.

From Armv8.4, if FEAT_PMUv3 is implemented, the value `0b0100` is not permitted.

From Armv8.5, if FEAT_PMUv3 is implemented, the value `0b0101` is not permitted.

From Armv8.7, if FEAT_PMUv3 is implemented, the value `0b0110` is not permitted.

From Armv8.8, if FEAT_PMUv3 is implemented, the value `0b0111` is not permitted.

From Armv8.9, if FEAT_PMUv3 is implemented, the value `0b1000` is not permitted.

Access to this field is **RO**.

#### MProfDbg, bits [23:20]

M-profile Debug. Support for memory-mapped debug model for M-profile processors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MProfDbg | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0001 | Support for M-profile Debug architecture, with memory-mapped access. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### MMapTrc, bits [19:16]

Memory-mapped Trace. Support for memory-mapped trace model.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MMapTrc | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0001 | Support for Arm trace architecture, with memory-mapped access. |

All other values are reserved.

In Armv8-A, the permitted values are `0b0000` and `0b0001`.

For more information, see the Arm® Embedded Trace Macrocell Architecture Specification, ETMv4 (ARM IHI 0064).

Access to this field is **RO**.

#### CopTrc, bits [15:12]

Support for System registers-based trace model, using registers in the coproc == `0b1110` encoding space.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CopTrc | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0001 | Support for Arm trace architecture, with System registers access. |

All other values are reserved.

In Armv8-A, the permitted values are `0b0000` and `0b0001`.

For more information, see the Arm® Embedded Trace Macrocell Architecture Specification, ETMv4 (ARM IHI 0064).

Access to this field is **RO**.

#### MMapDbg, bits [11:8]

Memory-mapped Debug. Support for Armv7 memory-mapped debug model for A and R-profile processors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MMapDbg | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0100 | Support for Armv7, v7 Debug architecture, with memory-mapped access. |
| 0b0101 | Support for Armv7, v7.1 Debug architecture, with memory-mapped access. |

All other values are reserved.

In Armv8-A, the only permitted value is `0b0000`.

The optional memory map defined by Armv8 is not compatible with Armv7.

Access to this field is **RO**.

#### CopSDbg, bits [7:4]

Support for a System registers-based Secure debug model, using registers in the coproc = `0b1110` encoding space, for an A-profile processor that includes EL3.

If EL3 is not implemented and the implemented Security state is Non-secure state, this field is **RES0**. Otherwise, this field reads the same as bits [3:0].

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### CopDbg, bits [3:0]

Debug architecture version. Indicates presence of Armv8 debug architecture.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CopDbg | Meaning |
| --- | --- |
| 0b0000 | Not supported. |
| 0b0010 | Armv6, v6 Debug architecture, with System registers access. |
| 0b0011 | Armv6, v6.1 Debug architecture, with System registers access. |
| 0b0100 | Armv7, v7 Debug architecture, with System registers access. |
| 0b0101 | Armv7, v7.1 Debug architecture, with System registers access. |
| 0b0110 | Armv8 debug architecture. |
| 0b0111 | Armv8.1 debug architecture, FEAT_Debugv8p1. |
| 0b1000 | Armv8.2 debug architecture, FEAT_Debugv8p2. |
| 0b1001 | Armv8.4 debug architecture, FEAT_Debugv8p4. |
| 0b1010 | Armv8.8 debug architecture, FEAT_Debugv8p8. |
| 0b1011 | Armv8.9 debug architecture, FEAT_Debugv8p9. |

All other values are reserved.

The values `0b0000`, `0b0010`, `0b0011`, `0b0100`, and `0b0101` are not permitted in Armv8.

FEAT_Debugv8p1 implements the functionality identified by the value `0b0111`.

FEAT_Debugv8p2 implements the functionality identified by the value `0b1000`.

FEAT_Debugv8p4 implements the functionality identified by the value `0b1001`.

FEAT_Debugv8p8 implements the functionality identified by the value `0b1010`.

FEAT_Debugv8p9 implements the functionality identified by the value `0b1011`.

From Armv8.1, when FEAT_Debugv8p1 is implemented the value `0b0110` is not permitted.

From Armv8.2, the values `0b0110` and `0b0111` are not permitted.

From Armv8.4, the value `0b1000` is not permitted.

From Armv8.8, the value `0b1001` is not permitted.

From Armv8.9, the value `0b1010` is not permitted.

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63:0]` | UNKNOWN |

#### Bits [63:0]

Reserved, **UNKNOWN**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_DFR0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0001, op2 = 0b010)`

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
    if EL2Enabled() && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_DFR0_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_DFR0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_DFR0_EL1();
end;
```
