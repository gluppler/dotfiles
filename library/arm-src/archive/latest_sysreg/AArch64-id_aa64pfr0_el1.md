# ID_AA64PFR0_EL1 — AArch64 Processor Feature Register 0

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64pfr0_el1.html)

Provides additional information about implemented PE features in AArch64 state.

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64PFR0_EL1 are **UNDEFINED**.

The external register [EDPFR](ext-edpfr.md) gives information from this register.

### Attributes

ID_AA64PFR0_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | CSV3 |
| `[59:56]` | CSV2 |
| `[55:52]` | RME |
| `[51:48]` | DIT |
| `[47:44]` | AMU |
| `[43:40]` | MPAM |
| `[39:36]` | SEL2 |
| `[35:32]` | SVE |
| `[31:28]` | RAS |
| `[27:24]` | GIC |
| `[23:20]` | AdvSIMD |
| `[19:16]` | FP |
| `[15:12]` | EL3 |
| `[11:8]` | EL2 |
| `[7:4]` | EL1 |
| `[3:0]` | EL0 |

#### CSV3, bits [63:60]

Speculative use of faulting data.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CSV3 | Meaning |
| --- | --- |
| 0b0000 | This PE does not disclose whether data loaded or read from a register under speculation where the data load or register read would not be permitted architecturally, can be used by instructions newer than the load or register read in a manner that allows the value of the inaccessible data to be recovered by code architecturally executed. |
| 0b0001 | Data loaded or read from a register under speculation where the data load or register read would not be permitted architecturally, cannot be used by instructions newer than the load or register read in a manner that allows the value of the inaccessible data to be recovered by code architecturally executed. |

All other values are reserved.

FEAT_CSV3 implements the functionality identified by the value `0b0001`.

If FEAT_E0PD is implemented, FEAT_CSV3 must be implemented.

From Armv8.5, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### CSV2, bits [59:56]

Speculative use of out of context prediction resources.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CSV2 | Meaning |
| --- | --- |
| 0b0000 | The implementation does not disclose whether FEAT_CSV2 is implemented. |
| 0b0001 | FEAT_CSV2 is implemented, but FEAT_CSV2_2 and FEAT_CSV2_3 are not implemented.<br>[ID_AA64PFR1_EL1](AArch64-id_aa64pfr1_el1.md).CSV2_frac determines whether either or both of FEAT_CSV2_1p1 or FEAT_CSV2_1p2 are implemented. |
| 0b0010 | FEAT_CSV2_2 is implemented, but FEAT_CSV2_3 is not implemented. |
| 0b0011 | FEAT_CSV2_3 is implemented. |

All other values are reserved.

FEAT_CSV2 implements the functionality identified by the value `0b0001`.

FEAT_CSV2_2 implements the functionality identified by the value `0b0010`.

FEAT_CSV2_3 implements the functionality identified by the feature `0b0011`.

From Armv8.5, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### RME, bits [55:52]

Realm Management Extension (RME).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RME | Meaning |
| --- | --- |
| 0b0000 | Realm Management Extension not implemented. |
| 0b0001 | RMEv1 is implemented. |
| 0b0010 | As `0b0001`, and adds support for the GPC2 Extension. |
| 0b0011 | As `0b0010`, and adds support for the GPC3 Extension. |

All other values are reserved.

FEAT_RME implements the functionality identified by the value `0b0001`.

FEAT_RME_GPC2 implements the functionality identified by the value `0b0010`.

FEAT_RME_GPC3 implements the functionality identified by the value `0b0011`.

Access to this field is **RO**.

#### DIT, bits [51:48]

Data Independent Timing.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DIT | Meaning |
| --- | --- |
| 0b0000 | AArch64 does not guarantee constant execution time of any instructions. |
| 0b0001 | AArch64 provides the PSTATE.DIT mechanism to guarantee constant execution time of certain instructions. |
| 0b0010 | As `0b0001` and adds support for FEAT_FDIT. |

All other values are reserved.

FEAT_DIT implements the functionality identified by the value `0b0001`.

FEAT_FDIT implements the functionality identified by the value `0b0010`.

From Armv8.4, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### AMU, bits [47:44]

Indicates support for Activity Monitors Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| AMU | Meaning |
| --- | --- |
| 0b0000 | Activity Monitors Extension is not implemented. |
| 0b0001 | FEAT_AMUv1 is implemented. |
| 0b0010 | FEAT_AMUv1p1 is implemented. As `0b0001` and adds support for virtualization of the activity monitor event counters. |

All other values are reserved.

FEAT_AMUv1 implements the functionality identified by the value `0b0001`.

FEAT_AMUv1p1 implements the functionality identified by the value `0b0010`.

In Armv8.0, the only permitted value is `0b0000`.

In Armv8.4, the permitted values are `0b0000` and `0b0001`.

From Armv8.6, the permitted values are `0b0000`, `0b0001`, and `0b0010`.

Access to this field is **RO**.

#### MPAM, bits [43:40]

Indicates the major version number of support for the MPAM Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MPAM | Meaning |
| --- | --- |
| 0b0000 | The major version number of the MPAM extension is 0. |
| 0b0001 | The major version number of the MPAM extension is 1. |

All other values are reserved.

When combined with the minor version number from [ID_AA64PFR1_EL1](AArch64-id_aa64pfr1_el1.md).MPAM_frac, the "major.minor" version is:

| MPAM Extension version | MPAM | MPAM_frac |
| --- | --- | --- |
| Not implemented. | `0b0000` | `0b0000` |
| v0.1 is implemented. | `0b0000` | `0b0001` |
| v1.0 is implemented. | `0b0001` | `0b0000` |
| v1.1 is implemented. | `0b0001` | `0b0001` |

If [ID_AA64PFR2_EL1](AArch64-id_aa64pfr2_el1.md).MPAM2 is not `0b0000`, then this field is `0b0000`.

For more information, see 'The Memory Partitioning and Monitoring (MPAM) Extension'.

Access to this field is **RO**.

#### SEL2, bits [39:36]

Secure EL2.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SEL2 | Meaning |
| --- | --- |
| 0b0000 | Secure EL2 is not implemented. |
| 0b0001 | Secure EL2 is implemented. |

All other values are reserved.

FEAT_SEL2 implements the functionality identified by the value `0b0001`.

From Armv8.4, if Secure state and EL2 are implemented, the value `0b0000` is not permitted.

From Armv8.4, if Secure state is not implemented, or if EL2 is not implemented, the only permitted value is `0b0000`.

Access to this field is **RO**.

#### SVE, bits [35:32]

Scalable Vector Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SVE | Meaning |
| --- | --- |
| 0b0000 | SVE architectural state and programmers' model are not implemented. |
| 0b0001 | SVE architectural state and programmers' model are implemented. |

All other values are reserved.

FEAT_SVE implements the functionality identified by the value `0b0001`.

If implemented, refer to [ID_AA64ZFR0_EL1](AArch64-id_aa64zfr0_el1.md) for information about which SVE instructions are available.

Access to this field is **RO**.

#### RAS, bits [31:28]

RAS Extension version.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RAS | Meaning |
| --- | --- |
| 0b0000 | No RAS Extension. |
| 0b0001 | Support for the Reliability, Availability, and Serviceability Extension is implemented. The ESB instruction and the Error synchronization event are supported. |
| 0b0010 | As `0b0001`, and adds support for:<br>• If EL3 is implemented, FEAT_DoubleFault.<br>• Additional ERXMISC\<m\>_EL1 System registers.<br>• Additional System registers [ERXPFGCDN_EL1](AArch64-erxpfgcdn_el1.md), [ERXPFGCTL_EL1](AArch64-erxpfgctl_el1.md), and [ERXPFGF_EL1](AArch64-erxpfgf_el1.md), and the [SCR_EL3](AArch64-scr_el3.md).FIEN and [HCR_EL2](AArch64-hcr_el2.md).FIEN trap controls, to support the optional RAS Common Fault Injection Model Extension.<br>Error records accessed through System registers conform to RAS System Architecture v1.1, which includes simplifications to [ERR\<n\>STATUS](ext-errnstatus.md) and support for the optional RAS Timestamp and RAS Common Fault Injection Model Extensions. |
| 0b0011 | As `0b0010` and adds support for:<br>• The error group status register, [ERXGSR_EL1](AArch64-erxgsr_el1.md).<br>• The [SCR_EL3](AArch64-scr_el3.md).TWERR write trap control for error record System registers.<br>• Additional fields in ESR_ELx.ISS for error exceptions.<br>Error records accessed through System registers conform to either RAS System Architecture v1.1 or RAS System Architecture v2. |

All other values are reserved.

FEAT_RAS implements the functionality identified by the value `0b0001`.

FEAT_DoubleFault implements the functionality identified by the value `0b0010`.

When [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is zero:

- If FEAT_DoubleFault is not implemented, then this field is permitted to have the value `0b0001`, regardless of whether FEAT_RASv1p1 or FEAT_RASv2 are implemented.
- If FEAT_DoubleFault is implemented, then this field is permitted to have the value `0b0010`, regardless of whether FEAT_RASv2 is implemented.

When [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is nonzero:

- FEAT_RASv1p1 implements the functionality identified by the value `0b0010`.
- FEAT_RASv2 implements the functionality identified by the value `0b0011`.

From Armv8.2, the value `0b0000` is not permitted.

From Armv8.4, if FEAT_DoubleFault is implemented or [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is nonzero, the value `0b0001` is not permitted.

> When the value of this field is `0b0001`, [ID_AA64PFR1_EL1](AArch64-id_aa64pfr1_el1.md).RAS_frac indicates whether FEAT_RASv1p1 is implemented.

From Armv8.9, if [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is nonzero, the value `0b0010` is not permitted.

Access to this field is **RO**.

#### GIC, bits [27:24]

System register GIC CPU interface.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| GIC | Meaning |
| --- | --- |
| 0b0000 | GIC CPU interface System registers not implemented. |
| 0b0001 | System register interface to versions 3.0 and 4.0 of the GIC CPU interface is supported. |
| 0b0011 | System register interface to version 4.1 of the GIC CPU interface is supported. |

All other values are reserved.

FEAT_GICv3 implements the functionality identified by the value '0001'.

FEAT_GICv4p1 implements the functionality identified by the value '0011'.

Access to this field is **RO**.

#### AdvSIMD, bits [23:20]

Advanced SIMD.

If FEAT_FP16 is implemented, indicates support for the half-precision floating-point arithmetic instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| AdvSIMD | Meaning |
| --- | --- |
| 0b0000 | Advanced SIMD is implemented, including support for the following SISD and SIMD operations:<br>• Integer byte, halfword, word and doubleword element operations.<br>• Single-precision and double-precision floating-point arithmetic.<br>• Conversions between single-precision and half-precision data types, and double-precision and half-precision data types. |
| 0b0001 | As `0b0000`, and adds support for half-precision floating-point arithmetic. |
| 0b1111 | Advanced SIMD is not implemented. |

All other values are reserved.

This field must have the same value as the FP field.

FEAT_AdvSIMD implements the functionality identified by the value `0b0000`.

FEAT_FP16 implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### FP, bits [19:16]

Indicates floating-point support.

If FEAT_FP16 is implemented, indicates support for the half-precision floating-point arithmetic instructions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FP | Meaning |
| --- | --- |
| 0b0000 | Floating-point is implemented, and includes support for:<br>• Single-precision and double-precision floating-point types.<br>• Conversions between single-precision and half-precision data types, and double-precision and half-precision data types. |
| 0b0001 | As `0b0000`, and adds support for half-precision floating-point arithmetic. |
| 0b1111 | Floating-point is not implemented. |

All other values are reserved.

This field must have the same value as the AdvSIMD field.

FEAT_FP implements the functionality identified by the value `0b0000`.

FEAT_FP16 implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### EL3, bits [15:12]

EL3 Exception level handling.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EL3 | Meaning |
| --- | --- |
| 0b0000 | EL3 is not implemented. |
| 0b0001 | EL3 can be executed in AArch64 state only. |
| 0b0010 | EL3 can be executed in either AArch64 or AArch32 state. |

All other values are reserved.

The value `0b0010` is not permitted in Armv9-A implementations.

Access to this field is **RO**.

#### EL2, bits [11:8]

EL2 Exception level handling.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EL2 | Meaning |
| --- | --- |
| 0b0000 | EL2 is not implemented. |
| 0b0001 | EL2 can be executed in AArch64 state only. |
| 0b0010 | EL2 can be executed in either AArch64 or AArch32 state. |

All other values are reserved.

The value `0b0010` is not permitted in Armv9-A implementations.

Access to this field is **RO**.

#### EL1, bits [7:4]

EL1 Exception level handling.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EL1 | Meaning |
| --- | --- |
| 0b0001 | EL1 can be executed in AArch64 state only. |
| 0b0010 | EL1 can be executed in either AArch64 or AArch32 state. |

All other values are reserved.

The value `0b0010` is not permitted in Armv9-A implementations.

Access to this field is **RO**.

#### EL0, bits [3:0]

EL0 Exception level handling.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EL0 | Meaning |
| --- | --- |
| 0b0001 | EL0 can be executed in AArch64 state only. |
| 0b0010 | EL0 can be executed in either AArch64 or AArch32 state. |

All other values are reserved.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64PFR0_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0100, op2 = 0b000)`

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
        X{64}(t) = ID_AA64PFR0_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64PFR0_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64PFR0_EL1();
end;
```
