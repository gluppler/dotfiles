# ID_AA64PFR1_EL1 — AArch64 Processor Feature Register 1

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64pfr1_el1.html)

Provides additional information about implemented PE features in AArch64 state.

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64PFR1_EL1 are **UNDEFINED**.

### Attributes

ID_AA64PFR1_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | PFAR |
| `[59:56]` | DF2 |
| `[55:52]` | MTEX |
| `[51:48]` | THE |
| `[47:44]` | GCS |
| `[43:40]` | MTE_frac |
| `[39:36]` | NMI |
| `[35:32]` | CSV2_frac |
| `[31:28]` | RNDR_trap |
| `[27:24]` | SME |
| `[23:20]` | RES0 |
| `[19:16]` | MPAM_frac |
| `[15:12]` | RAS_frac |
| `[11:8]` | MTE |
| `[7:4]` | SSBS |
| `[3:0]` | BT |

#### PFAR, bits [63:60]

Support for physical fault address registers, FEAT_PFAR.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PFAR | Meaning |
| --- | --- |
| 0b0000 | FEAT_PFAR is not implemented. |
| 0b0001 | FEAT_PFAR is implemented. Includes support for the PFAR_ELx and, if EL3 is implemented, [MFAR_EL3](AArch64-mfar_el3.md) registers. |

All other values are reserved.

FEAT_PFAR implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### DF2, bits [59:56]

Support for error exception routing extensions, FEAT_DoubleFault2.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DF2 | Meaning |
| --- | --- |
| 0b0000 | FEAT_DoubleFault2 is not implemented.<br>This does not mean that FEAT_DoubleFault, as identified by [ID_AA64PFR0_EL1](AArch64-id_aa64pfr0_el1.md).RAS >= `0b0010`, is not implemented. |
| 0b0001 | FEAT_DoubleFault2 is implemented. As [ID_AA64PFR0_EL1](AArch64-id_aa64pfr0_el1.md).RAS == `0b0010`, and also includes support for routing error exceptions:<br>• Traps for masked error exceptions, [HCRX_EL2](AArch64-hcrx_el2.md).TMEA and [SCR_EL3](AArch64-scr_el3.md).TMEA.<br>• Additional controls for masking SError exceptions, [SCTLR2_EL1](AArch64-sctlr2_el1.md).NMEA, and [SCTLR2_EL2](AArch64-sctlr2_el2.md).NMEA.<br>• Additional controls for taking external aborts to the SError exception vector, [SCTLR2_EL1](AArch64-sctlr2_el1.md).EASE and [SCTLR2_EL2](AArch64-sctlr2_el2.md).EASE. |

All other values are reserved.

FEAT_DoubleFault2 implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### MTEX, bits [55:52]

Support for additional MTE tag checking modes.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MTEX | Meaning |
| --- | --- |
| 0b0000 | Canonical Tag checking and Memory tagging with Address tagging disabled are not supported. |
| 0b0001 | The following additional tag checking modes for MTE are supported:<br>• Canonical Tag checking.<br>• Memory tagging with Address tagging disabled. |

All other values are reserved.

This field is valid only if ID_AA64PFR1_EL1.MTE >= `0b0010`.

FEAT_MTE_NO_ADDRESS_TAGS and FEAT_MTE_CANONICAL_TAGS implement the functionality identified by the value `0b0001`.

If FEAT_MTE2 is not implemented, the value `0b0001` is not permitted.

From Armv8.9, if FEAT_MTE2 is implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### THE, bits [51:48]

Support for Translation Hardening Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| THE | Meaning |
| --- | --- |
| 0b0000 | Translation Hardening Extension is not implemented. |
| 0b0001 | The `RCW` and `RCWS` instructions, their associated registers and traps are supported.<br>If EL2 is implemented, the AssuredOnly check, TopLevel check, and their associated controls are implemented.<br>If EL2 and FEAT_GCS are implemented, [VTCR_EL2](AArch64-vtcr_el2.md).GCSH is implemented. |

All other values are reserved.

FEAT_THE implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### GCS, bits [47:44]

Support for Guarded Control Stack.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| GCS | Meaning |
| --- | --- |
| 0b0000 | Guarded Control Stack is not implemented. |
| 0b0001 | Guarded Control Stack is implemented. |

All other values are reserved.

FEAT_GCS implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### MTE_frac, bits [43:40]

Support for Asynchronous reporting of a Tag Check Fault.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MTE_frac | Meaning |
| --- | --- |
| 0b0000 | Asynchronous reporting of a Tag Check Fault is supported. |
| 0b1111 | Asynchronous reporting of a Tag Check Fault is not supported. |

All other values are reserved.

This field is valid only if ID_AA64PFR1_EL1.MTE >= `0b0010`.

FEAT_MTE_ASYNC implements the functionality identified by the value `0b0000`.

If FEAT_MTE_ASYM_FAULT is implemented this field must be `0b0000`.

Access to this field is **RO**.

#### NMI, bits [39:36]

Non-maskable Interrupt. Indicates support for Non-maskable interrupts.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NMI | Meaning |
| --- | --- |
| 0b0000 | SCTLR_ELx.{SPINTMASK, NMI} and PSTATE.ALLINT with its associated instructions are not supported. |
| 0b0001 | SCTLR_ELx.{SPINTMASK, NMI} and PSTATE.ALLINT with its associated instructions are supported. |

All other values are reserved.

FEAT_NMI implements the functionality identified by the value `0b0001`.

From Armv8.8, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### CSV2_frac, bits [35:32]

CSV2 fractional field.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CSV2_frac | Meaning |
| --- | --- |
| 0b0000 | Either [ID_AA64PFR0_EL1](AArch64-id_aa64pfr0_el1.md).CSV2 is not `0b0001`, or the implementation does not disclose whether FEAT_CSV2_1p1 is implemented.<br>FEAT_CSV2_1p2 is not implemented. |
| 0b0001 | FEAT_CSV2_1p1 is implemented, but FEAT_CSV2_1p2 is not implemented. |
| 0b0010 | FEAT_CSV2_1p2 is implemented. |

All other values are reserved.

FEAT_CSV2_1p1 implements the functionality identified by the value `0b0001`.

FEAT_CSV2_1p2 implements the functionality identified by the value `0b0010`.

From Armv8.0, the permitted values are `0b0000`, `0b0001`, and `0b0010`.

The values `0b0001` and `0b0010` are permitted only when [ID_AA64PFR0_EL1](AArch64-id_aa64pfr0_el1.md).CSV2 is `0b0001`.

Access to this field is **RO**.

#### RNDR_trap, bits [31:28]

Random Number trap to EL3 field.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RNDR_trap | Meaning |
| --- | --- |
| 0b0000 | Trapping of [RNDR](AArch64-rndr.md) and [RNDRRS](AArch64-rndrrs.md) to EL3 is not supported. |
| 0b0001 | Trapping of [RNDR](AArch64-rndr.md) and [RNDRRS](AArch64-rndrrs.md) to EL3 is supported.<br>[SCR_EL3](AArch64-scr_el3.md).TRNDR is present. |

All other values are reserved.

FEAT_RNG_TRAP implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### SME, bits [27:24]

Scalable Matrix Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SME | Meaning |
| --- | --- |
| 0b0000 | SME architectural state and programmers' model are not implemented. |
| 0b0001 | SME architectural state and programmers' model are implemented. |
| 0b0010 | As `0b0001`, plus the SME2 ZT0 register. |

All other values are reserved.

FEAT_SME implements the functionality identified by the value `0b0001`.

FEAT_SME2 implements the functionality identified by the value `0b0010`.

From Armv9.2, the permitted values are `0b0000`, `0b0001`, and `0b0010`.

If implemented, refer to [ID_AA64SMFR0_EL1](AArch64-id_aa64smfr0_el1.md) and [ID_AA64ZFR0_EL1](AArch64-id_aa64zfr0_el1.md) for information about which SME and SVE instructions are available.

Access to this field is **RO**.

#### Bits [23:20]

Reserved, **RES0**.

#### MPAM_frac, bits [19:16]

Indicates the minor version number of support for the MPAM Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MPAM_frac | Meaning |
| --- | --- |
| 0b0000 | The minor version number of the MPAM extension is 0. |
| 0b0001 | The minor version number of the MPAM extension is 1. |

All other values are reserved.

When combined with the major version number from [ID_AA64PFR0_EL1](AArch64-id_aa64pfr0_el1.md).MPAM, The combined "major.minor" version is:

| MPAM Extension version | MPAM | MPAM_frac |
| --- | --- | --- |
| Not implemented. | `0b0000` | `0b0000` |
| v0.1 is implemented. | `0b0000` | `0b0001` |
| v1.0 is implemented. | `0b0001` | `0b0000` |
| v1.1 is implemented. | `0b0001` | `0b0001` |

If [ID_AA64PFR2_EL1](AArch64-id_aa64pfr2_el1.md).MPAM2 is not `0b0000`, then this field is `0b0000`.

For more information, see 'The Memory Partitioning and Monitoring (MPAM) Extension'.

Access to this field is **RO**.

#### RAS_frac, bits [15:12]

RAS Extension fractional field.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RAS_frac | Meaning |
| --- | --- |
| 0b0000 | If [ID_AA64PFR0_EL1](AArch64-id_aa64pfr0_el1.md).RAS == `0b0001`, support for the Reliability, Availability, and Serviceability Extension is implemented. |
| 0b0001 | If [ID_AA64PFR0_EL1](AArch64-id_aa64pfr0_el1.md).RAS == `0b0001`, as `0b0000` and adds support for:<br>• Additional ERXMISC\<m\>_EL1 System registers.<br>• Additional System registers [ERXPFGCDN_EL1](AArch64-erxpfgcdn_el1.md), [ERXPFGCTL_EL1](AArch64-erxpfgctl_el1.md), and [ERXPFGF_EL1](AArch64-erxpfgf_el1.md), and the [SCR_EL3](AArch64-scr_el3.md).FIEN and [HCR_EL2](AArch64-hcr_el2.md).FIEN trap controls, to support the optional RAS Common Fault Injection Model Extension.<br>Error records accessed through System registers conform to RAS System Architecture v1.1, which includes simplifications to [ERR\<n\>STATUS](ext-errnstatus.md), and support for the optional RAS Timestamp and RAS Common Fault Injection Model Extensions. |

All other values are reserved.

FEAT_RAS implements the functionality identified by the value `0b0000`.

When [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is zero, this field is permitted to have the value `0b0000`, regardless of whether FEAT_RASv1p1 is implemented.

When [ERRIDR_EL1](AArch64-erridr_el1.md).NUM is nonzero, FEAT_RASv1p1 implements the functionality identified by the value `0b0001`.

This field is valid only if [ID_AA64PFR0_EL1](AArch64-id_aa64pfr0_el1.md).RAS == `0b0001`.

Access to this field is **RO**.

#### MTE, bits [11:8]

Support for the Memory Tagging Extension.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MTE | Meaning |
| --- | --- |
| 0b0000 | Memory Tagging Extension is not implemented. |
| 0b0001 | Instruction-only Memory Tagging Extension is implemented. |
| 0b0010 | As `0b0001`, and adds:<br>• Support for in-memory Allocation tags.<br>• Support for synchronous tag checking.<br>• Optional support for Asynchronous reporting of a Tag Check Fault, identified as FEAT_MTE_ASYNC.<br>Support for FEAT_MTE_ASYNC is indicated by ID_AA64PFR1_EL1.MTE_frac. |
| 0b0011 | As `0b0010`, except that support for FEAT_MTE_ASYNC is mandatory, and adds support for Asymmetric Tag Check Fault handling, identified as FEAT_MTE_ASYM_FAULT. |

All other values are reserved.

FEAT_MTE implements the functionality identified by the value `0b0001`.

FEAT_MTE2 implements the functionality identified by the value `0b0010`.

FEAT_MTE3 implements the functionality identified by the value `0b0011`.

From Armv8.7, when the value of this field is >= `0b0010`, [ID_AA64PFR2_EL1](AArch64-id_aa64pfr2_el1.md).MTEPERM indicates support for FEAT_MTE_PERM.

From Armv8.7, when the value of this field is >= `0b0010`, the following fields indicate support for FEAT_MTE4:

- ID_AA64PFR1_EL1.MTEX
- [ID_AA64PFR2_EL1](AArch64-id_aa64pfr2_el1.md).MTEFAR
- [ID_AA64PFR2_EL1](AArch64-id_aa64pfr2_el1.md).MTESTOREONLY

Access to this field is **RO**.

#### SSBS, bits [7:4]

Speculative Store Bypassing controls in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SSBS | Meaning |
| --- | --- |
| 0b0000 | AArch64 provides no mechanism to control the use of Speculative Store Bypassing. |
| 0b0001 | AArch64 provides the PSTATE.SSBS mechanism to mark regions that are Speculative Store Bypass Safe. |
| 0b0010 | As `0b0001`, and adds the `MSR` and `MRS` instructions to directly read and write the PSTATE.SSBS field. |

All other values are reserved.

FEAT_SSBS implements the functionality identified by the value `0b0001`.

FEAT_SSBS2 implements the functionality identified by the value `0b0010`.

Access to this field is **RO**.

#### BT, bits [3:0]

Branch Target Identification mechanism support in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BT | Meaning |
| --- | --- |
| 0b0000 | The Branch Target Identification mechanism is not implemented. |
| 0b0001 | The Branch Target Identification mechanism is implemented. |

All other values are reserved.

FEAT_BTI implements the functionality identified by the value `0b0001`.

From Armv8.5, the value `0b0000` is not permitted.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64PFR1_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0100, op2 = 0b001)`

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
        X{64}(t) = ID_AA64PFR1_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64PFR1_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64PFR1_EL1();
end;
```
