# ID_AA64MMFR4_EL1 — AArch64 Memory Model Feature Register 4

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64mmfr4_el1.html)

Provides additional information about implemented memory model and memory management support in AArch64.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64MMFR4_EL1 are **UNDEFINED**.

> Prior to the introduction of the features described by this register, this register was unnamed and reserved, **RES0** from EL1, EL2, and EL3.

### Attributes

ID_AA64MMFR4_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | RES0 |
| `[59:56]` | SCRX |
| `[55:48]` | RES0 |
| `[47:44]` | SRMASK |
| `[43:40]` | TLBID |
| `[39:36]` | E3DSE |
| `[35:32]` | EAESR |
| `[31:28]` | RMEGDI |
| `[27:24]` | E2H0 |
| `[23:20]` | NV_frac |
| `[19:16]` | FGWTE3 |
| `[15:12]` | HACDBS |
| `[11:8]` | ASID2 |
| `[7:4]` | EIESB |
| `[3:0]` | PoPS |

#### Bits [63:60]

Reserved, **RES0**.

#### SCRX, bits [59:56]

Indicates support for [SCR2_EL3](AArch64-scr2_el3.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SCRX | Meaning |
| --- | --- |
| 0b0000 | [SCR2_EL3](AArch64-scr2_el3.md) is not supported. |
| 0b0001 | [SCR2_EL3](AArch64-scr2_el3.md) is supported. |

All other values are reserved.

FEAT_SCR2 implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### Bits [55:48]

Reserved, **RES0**.

#### SRMASK, bits [47:44]

Indicates support for bitwise write masks for the following registers:

- [ACTLR_EL1](AArch64-actlr_el1.md).
- [CPACR_EL1](AArch64-cpacr_el1.md).
- [SCTLR_EL1](AArch64-sctlr_el1.md).
- [SCTLR2_EL1](AArch64-sctlr2_el1.md).
- [TCR_EL1](AArch64-tcr_el1.md).
- [TCR2_EL1](AArch64-tcr2_el1.md).
- [ACTLR_EL2](AArch64-actlr_el2.md).
- [CPTR_EL2](AArch64-cptr_el2.md).
- [SCTLR_EL2](AArch64-sctlr_el2.md).
- [SCTLR2_EL2](AArch64-sctlr2_el2.md).
- [TCR_EL2](AArch64-tcr_el2.md).
- [TCR2_EL2](AArch64-tcr2_el2.md).

When FEAT_SRMASK2 is implemented, indicates support for bitwise write masks for the following registers:

- [HCR_EL2](AArch64-hcr_el2.md) and [HCRX_EL2](AArch64-hcrx_el2.md).
- If FEAT_NV3 is implemented, indicates support for the following:
  - The [NVHCRX_EL2](AArch64-nvhcrx_el2.md) register.
  - Bitwise masks for [NVHCRX_EL2](AArch64-nvhcrx_el2.md) and [NVHCR_EL2](AArch64-nvhcr_el2.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SRMASK | Meaning |
| --- | --- |
| 0b0000 | Bitwise write masks for the specified registers are not supported. |
| 0b0001 | Bitwise write masks for the specified registers are supported. |
| 0b0010 | As `0b0001`, and FEAT_SRMASK2 is implemented. |

FEAT_SRMASK implements the functionality identified by the value `0b0001`.

FEAT_SRMASK2 implements the functionality identified by the value `0b0010`.

From Armv9.6, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### TLBID, bits [43:40]

Support for TLBI Domains.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TLBID | Meaning |
| --- | --- |
| 0b0000 | FEAT_TLBID is not implemented. |
| 0b0001 | FEAT_TLBID is implemented. |

FEAT_TLBID implements the functionality identified by the value `0b0001`.

The number of bits of TLBI Domains supported is described in [TLBIDIDR_El1](AArch64-tlbididr_el1.md).

Access to this field is **RO**.

#### E3DSE, bits [39:36]

Delegated SError exceptions from EL3. Describes support for delegated SError injection from EL3.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| E3DSE | Meaning |
| --- | --- |
| 0b0000 | FEAT_E3DSE is not implemented. |
| 0b0001 | FEAT_E3DSE is implemented. The following are implemented:<br>• Register fields [SCR_EL3](AArch64-scr_el3.md).DSE and [SCR_EL3](AArch64-scr_el3.md).EnDSE.<br>• Registers [VSESR_EL3](AArch64-vsesr_el3.md) and [VDISR_EL3](AArch64-vdisr_el3.md). |

All other values are reserved.

FEAT_E3DSE implements the functionality described by the value `0b0001`.

Access to this field is **RO**.

#### EAESR, bits [35:32]

Indicates support for Enhanced Abort Syndrome.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EAESR | Meaning |
| --- | --- |
| 0b0000 | FEAT_EAESR is not implemented. |
| 0b0001 | FEAT_EAESR is implemented. |

All other values are reserved.

FEAT_EAESR implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### RMEGDI, bits [31:28]

RME Granular Data Isolation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RMEGDI | Meaning |
| --- | --- |
| 0b0000 | The Granular Data isolation GPI encodings are reserved. |
| 0b0001 | The Granular Data Isolation GPI encodings can be configured to be either reserved or No Access from this PE. |

All other values are reserved.

FEAT_RME_GDI implements the functionality described by the value `0b0001`.

Access to this field is **RO**.

#### E2H0, bits [27:24] when FEAT_AA64EL2 is implemented

Indicates support for programming [HCR_EL2](AArch64-hcr_el2.md).E2H.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| E2H0 | Meaning |
| --- | --- |
| 0b0000 | FEAT_E2H0 is implemented. |
| 0b1110 | FEAT_E2H0 is not implemented. [HCR_EL2](AArch64-hcr_el2.md).NV1 is **RES0**. |
| 0b1111 | FEAT_E2H0 is not implemented. |

All other values are reserved.

If FEAT_NV is not implemented, then the value `0b1110` is not permitted.

If FEAT_E2H0 is implemented and FEAT_VHE is not implemented, then [HCR_EL2](AArch64-hcr_el2.md).E2H is **RES0**.

If FEAT_E2H0 is implemented and FEAT_VHE is implemented, then [HCR_EL2](AArch64-hcr_el2.md).E2H can be programmed to 0 or 1.

If FEAT_E2H0 is not implemented then:

- FEAT_VHE is implemented.
- [HCR_EL2](AArch64-hcr_el2.md).E2H is **RES1** and behaves as though it is 1.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### NV_frac, bits [23:20]

Indicates support for a subset of FEAT_NV and FEAT_NV2 behaviors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NV_frac | Meaning |
| --- | --- |
| 0b0000 | Support for FEAT_NV and FEAT_NV2 is described in [ID_AA64MMFR2_EL1](AArch64-id_aa64mmfr2_el1.md).NV. |
| 0b0001 | FEAT_NV and FEAT_NV2 are implemented, but all of the following apply:<br>• [ID_AA64MMFR2_EL1](AArch64-id_aa64mmfr2_el1.md).NV is `0b0000`.<br>• Programming [HCR_EL2](AArch64-hcr_el2.md).{NV, NV2} to {1, 0} behaves as {1, 1}. |
| 0b0010 | As `0b0001` and adds stateful bits in specified _EL1 registers for software usage under nested virtualization. |
| 0b0011 | As `0b0010` and adds support for FEAT_NV3. |

FEAT_NV2p1 implements the functionality indicated by the value `0b0010`.

FEAT_NV3 implements the functionality indicated by the value `0b0011`.

Access to this field is **RO**.

#### FGWTE3, bits [19:16]

Indicates support for Fine Grained Write Trap EL3 feature.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FGWTE3 | Meaning |
| --- | --- |
| 0b0000 | Fine Grained Write Trap EL3 is not supported. |
| 0b0001 | Fine Grained Write Trap EL3 is supported. |

All other values are reserved.

FEAT_FGWTE3 implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### HACDBS, bits [15:12]

Support for Hardware accelerator for cleaning Dirty state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HACDBS | Meaning |
| --- | --- |
| 0b0000 | Hardware accelerator for cleaning Dirty state is not supported. |
| 0b0001 | Hardware accelerator for cleaning Dirty state is supported. |

All other values are reserved.

FEAT_HACDBS implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### ASID2, bits [11:8]

Indicates support for concurrent use of two ASIDs.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ASID2 | Meaning |
| --- | --- |
| 0b0000 | FEAT_ASID2 is not implemented. |
| 0b0001 | FEAT_ASID2 is implemented. |

All other values are reserved.

From Armv9.5, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### EIESB, bits [7:4] when FEAT_IESB is implemented

Early Implicit Error Synchronization event. Indicates whether the implicit Error synchronization event inserted on taking an exception to ELx when SCTLR_ELx.IESB is 1 is inserted before or after the exception is taken.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EIESB | Meaning |
| --- | --- |
| 0b1111 | When FEAT_IESB is implemented and enabled, SError exceptions are routed to EL3, and either FEAT_DoubleFault is not implemented or the Effective value of [SCR_EL3](AArch64-scr_el3.md).NMEA is 1, an implicit Error synchronization event might be inserted after an exception is taken to EL3, unless that exception is also an SError exception. |
| 0b0000 | FEAT_IESB is not implemented, or behavior is not described. |
| 0b0001 | When FEAT_IESB is implemented and enabled, SError exceptions are routed to EL3, and either FEAT_DoubleFault is not implemented or the Effective value of [SCR_EL3](AArch64-scr_el3.md).NMEA is 1, an implicit Error synchronization event is inserted before an exception taken to EL3, unless that exception is also an SError exception. |
| 0b0010 | As `0b0001`, and also:<br>• When FEAT_IESB is implemented and enabled, SError exceptions are routed to EL1, and either FEAT_DoubleFault2 is not implemented or the Effective value of [SCTLR2_EL1](AArch64-sctlr2_el1.md).NMEA is 1, an implicit Error synchronization event is inserted before an exception taken to EL1, unless that exception is also an SError exception.<br>• When FEAT_IESB is implemented and enabled, SError exceptions are routed to EL2, and either FEAT_DoubleFault2 is not implemented or the Effective value of [SCTLR2_EL2](AArch64-sctlr2_el2.md).NMEA is 1, an implicit Error synchronization event is inserted before an exception taken to EL2, unless that exception is also an SError exception. |
| 0b0011 | When FEAT_IESB is implemented and enabled, an implicit Error synchronization event is inserted before taking an exception other than an SError exception, regardless of the Effective values of [SCR_EL3](AArch64-scr_el3.md).NMEA and SCTLR2_ELx.NMEA. |

All other values are reserved.

This field describes the PE behavior on taking an exception to ELx when SCTLR_ELx.IESB is 1. This field does not describe the behavior when SCTLR_ELx.IESB is 0.

The behavior described by this field only applies for the conditions described above. For example, if ID_AA64MMFR4_EL1.EIESB reads as `0b0001`, then it does not describe the behavior when SError exceptions are not routed to EL3, or when FEAT_DoubleFault is implemented and the Effective value of [SCR_EL3](AArch64-scr_el3.md).NMEA is 0.

Inserting the event before the exception is taken means that if the Error synchronization event causes an SError exception to become pending, and SError exceptions are not masked and not disabled, then the SError exception is taken in place of the original exception.

When FEAT_IESB is not implemented, the only permitted value of this field is `0b0000`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### PoPS, bits [3:0]

Support for the clean and invalidate to the Point of Physical Storage instructions:

- `DC CIVAPS`.
- If FEAT_MTE2 is implemented, `DC CIGDVAPS`.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PoPS | Meaning |
| --- | --- |
| 0b0000 | The System instructions to clean and invalidate to the Point of Physical Storage are not implemented. |
| 0b0001 | The specified System instructions to clean and invalidate to the Point of Physical Storage are implemented. |

FEAT_PoPS implements the functionality described by the value `0b0001`.

All other values are reserved.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64MMFR4_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0111, op2 = 0b100)`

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
    if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_AA64MMFR4_EL1()) || ImpDefBool("ID_AA64MMFR4_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64MMFR4_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64MMFR4_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64MMFR4_EL1();
end;
```
