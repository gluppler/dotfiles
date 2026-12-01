# ID_AA64MMFR1_EL1 — AArch64 Memory Model Feature Register 1

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64mmfr1_el1.html)

Provides information about the implemented memory model and memory management support in AArch64 state.

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64MMFR1_EL1 are **UNDEFINED**.

### Attributes

ID_AA64MMFR1_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | ECBHB |
| `[59:56]` | CMOW |
| `[55:52]` | TIDCP1 |
| `[51:48]` | nTLBPA |
| `[47:44]` | AFP |
| `[43:40]` | HCX |
| `[39:36]` | ETS |
| `[35:32]` | TWED |
| `[31:28]` | XNX |
| `[27:24]` | SpecSEI |
| `[23:20]` | PAN |
| `[19:16]` | LO |
| `[15:12]` | HPDS |
| `[11:8]` | VH |
| `[7:4]` | VMIDBits |
| `[3:0]` | HAFDBS |

#### ECBHB, bits [63:60]

Indicates support for restrictions on branch history speculation around exceptions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ECBHB | Meaning |
| --- | --- |
| 0b0000 | The implementation does not disclose whether restrictions are imposed on branch history speculation around exceptions. |
| 0b0001 | The implementation imposes restrictions on branch history speculation around exceptions. |

All other values are reserved.

FEAT_ECBHB implements the functionality identified by the value `0b0001`.

From Armv8.9, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### CMOW, bits [59:56]

Indicates support for cache maintenance instruction permission.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CMOW | Meaning |
| --- | --- |
| 0b0000 | [SCTLR_EL1](AArch64-sctlr_el1.md).CMOW, [SCTLR_EL2](AArch64-sctlr_el2.md).CMOW, and [HCRX_EL2](AArch64-hcrx_el2.md).CMOW bits are not implemented. |
| 0b0001 | [SCTLR_EL1](AArch64-sctlr_el1.md).CMOW is implemented. If EL2 is implemented, [SCTLR_EL2](AArch64-sctlr_el2.md).CMOW and [HCRX_EL2](AArch64-hcrx_el2.md).CMOW bits are implemented. |

All other values are reserved.

FEAT_CMOW implements the functionality identified by the value `0b0001`.

From Armv8.8, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### TIDCP1, bits [55:52]

Indicates whether [SCTLR_EL1](AArch64-sctlr_el1.md).TIDCP and [SCTLR_EL2](AArch64-sctlr_el2.md).TIDCP are implemented in AArch64 state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TIDCP1 | Meaning |
| --- | --- |
| 0b0000 | [SCTLR_EL1](AArch64-sctlr_el1.md).TIDCP and [SCTLR_EL2](AArch64-sctlr_el2.md).TIDCP bits are not implemented and are **RES0**. |
| 0b0001 | [SCTLR_EL1](AArch64-sctlr_el1.md).TIDCP bit is implemented. If EL2 is implemented, [SCTLR_EL2](AArch64-sctlr_el2.md).TIDCP bit is implemented. |

All other values are reserved.

FEAT_TIDCP1 implements the functionality identified by the value `0b0001`.

From Armv8.8, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### nTLBPA, bits [51:48]

Indicates support for intermediate caching of translation table walks.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| nTLBPA | Meaning |
| --- | --- |
| 0b0000 | The intermediate caching of translation table walks might include non-coherent physical translation caches. |
| 0b0001 | The intermediate caching of translation table walks does not include non-coherent physical translation caches. |

Non-coherent physical translation caches are non-coherent caches of previous valid translation table entries since the last completed relevant TLBI applicable to the PE, where either:

- The caching is indexed by the physical address of the location holding the translation table entry.
- The caching is used for stage 1 translations and is indexed by the intermediate physical address of the location holding the translation table entry.

All other values are reserved.

FEAT_nTLBPA implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### AFP, bits [47:44]

Indicates support for [FPCR](AArch64-fpcr.md).{AH, FIZ, NEP}.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| AFP | Meaning |
| --- | --- |
| 0b0000 | The [FPCR](AArch64-fpcr.md).{AH, FIZ, NEP} fields are not supported. |
| 0b0001 | The [FPCR](AArch64-fpcr.md).{AH, FIZ, NEP} fields are supported. |

All other values are reserved.

FEAT_AFP implements the functionality identified by the value `0b0001`.

From Armv8.7, if Advanced SIMD and floating-point is implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### HCX, bits [43:40]

Indicates support for [HCRX_EL2](AArch64-hcrx_el2.md) and its associated EL3 trap.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HCX | Meaning |
| --- | --- |
| 0b0000 | [HCRX_EL2](AArch64-hcrx_el2.md) and its associated EL3 trap are not supported. |
| 0b0001 | [HCRX_EL2](AArch64-hcrx_el2.md) and its associated EL3 trap are supported. |

All other values are reserved.

FEAT_HCX implements the functionality identified by the value `0b0001`.

From Armv8.7, if EL2 is implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### ETS, bits [39:36]

Indicates support for Enhanced Translation Synchronization.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ETS | Meaning |
| --- | --- |
| 0b0000..0b0001 | Enhanced Translation Synchronization is not supported. |
| 0b0010 | FEAT_ETS2 is implemented. |
| 0b0011 | FEAT_ETS3 is implemented. |
| 0b0100 | FEAT_ETS4 is implemented. |

All other values are reserved.

FEAT_ETS2 implements the functionality identified by the value `0b0010`.

FEAT_ETS3 implements the functionality identified by the value `0b0011`.

FEAT_ETS4 implements the functionality identified by the value `0b0100`.

From Armv8.8, the values `0b0000` and `0b0001` are not permitted.

From Armv9.5, the value `0b0010` is not permitted.

From Armv9.8, the value `0b0011` is not permitted.

Access to this field is **RO**.

#### TWED, bits [35:32]

Indicates support for the configurable delayed trapping of WFE and WFET.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TWED | Meaning |
| --- | --- |
| 0b0000 | Configurable delayed trapping of WFE and WFET are not supported. |
| 0b0001 | Configurable delayed trapping of WFE and WFET are supported. |

All other values are reserved.

FEAT_TWED implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### XNX, bits [31:28]

Indicates support for execute-never control distinction by Exception level at stage 2.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| XNX | Meaning |
| --- | --- |
| 0b0000 | Distinction between EL0 and EL1 execute-never control at stage 2 not supported. |
| 0b0001 | Distinction between EL0 and EL1 execute-never control at stage 2 supported. |

All other values are reserved.

FEAT_XNX implements the functionality identified by the value `0b0001`.

From Armv8.2, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### SpecSEI, bits [27:24] when FEAT_RAS is implemented

Describes whether the PE can generate SError exceptions from speculative reads of memory, including speculative instruction fetches.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SpecSEI | Meaning |
| --- | --- |
| 0b0000 | The PE never generates an SError exception due to an External abort on a speculative read. |
| 0b0001 | The PE might generate an SError exception due to an External abort on a speculative read. |

All other values are reserved.

FEAT_SpecSEI implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### PAN, bits [23:20]

Privileged Access Never. Indicates support for the PAN bit in PSTATE, [SPSR_EL1](AArch64-spsr_el1.md), [SPSR_EL2](AArch64-spsr_el2.md), [SPSR_EL3](AArch64-spsr_el3.md), and [DSPSR_EL0](AArch64-dspsr_el0.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PAN | Meaning |
| --- | --- |
| 0b0000 | PAN not supported. |
| 0b0001 | PAN supported. |
| 0b0010 | PAN supported and [AT S1E1RP](AArch64-at-s1e1rp.md) and [AT S1E1WP](AArch64-at-s1e1wp.md) instructions supported. |
| 0b0011 | PAN supported, [AT S1E1RP](AArch64-at-s1e1rp.md) and [AT S1E1WP](AArch64-at-s1e1wp.md) instructions supported, and [SCTLR_EL1](AArch64-sctlr_el1.md).EPAN and [SCTLR_EL2](AArch64-sctlr_el2.md).EPAN bits supported. |

All other values are reserved.

FEAT_PAN implements the functionality identified by the value `0b0001`.

FEAT_PAN2 implements the functionality added by the value `0b0010`.

FEAT_PAN3 implements the functionality added by the value `0b0011`.

From Armv8.1, the value `0b0000` is not permitted.

From Armv8.2, the value `0b0001` is not permitted.

From Armv8.7, the value `0b0010` is not permitted.

Access to this field is **RO**.

#### LO, bits [19:16]

LORegions. Indicates support for LORegions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LO | Meaning |
| --- | --- |
| 0b0000 | LORegions not supported. |
| 0b0001 | LORegions supported. |

All other values are reserved.

FEAT_LOR implements the functionality identified by the value `0b0001`.

From Armv8.1, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### HPDS, bits [15:12]

Hierarchical Permission Disables. Indicates support for disabling hierarchical controls in translation tables.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HPDS | Meaning |
| --- | --- |
| 0b0000 | Disabling of hierarchical controls not supported. |
| 0b0001 | Disabling of hierarchical controls supported with the [TCR_EL1](AArch64-tcr_el1.md).{HPD1, HPD0}, [TCR_EL2](AArch64-tcr_el2.md).HPD or [TCR_EL2](AArch64-tcr_el2.md).{HPD1, HPD0}, and [TCR_EL3](AArch64-tcr_el3.md).HPD bits. |
| 0b0010 | As for value `0b0001`, and adds possible hardware allocation of bits[62:59] of the Translation table descriptors from the final lookup level for **IMPLEMENTATION DEFINED** use. |

All other values are reserved.

FEAT_HPDS implements the functionality identified by the value `0b0001`.

FEAT_HPDS2 implements the functionality identified by the value `0b0010`.

From Armv8.1, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### VH, bits [11:8]

Virtualization Host Extensions.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| VH | Meaning |
| --- | --- |
| 0b0000 | Virtualization Host Extensions not supported. |
| 0b0001 | Virtualization Host Extensions supported. |

All other values are reserved.

FEAT_VHE implements the functionality identified by the value `0b0001`.

From Armv8.1, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### VMIDBits, bits [7:4]

Number of VMID bits.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| VMIDBits | Meaning |
| --- | --- |
| 0b0000 | 8 bits |
| 0b0010 | 16 bits |

All other values are reserved.

FEAT_VMID16 implements the functionality identified by the value `0b0010`.

Access to this field is **RO**.

#### HAFDBS, bits [3:0]

Hardware updates to Access flag and Dirty state in translation tables.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAFDBS | Meaning |
| --- | --- |
| 0b0000 | Hardware update of the Access flag and dirty state are not supported. |
| 0b0001 | Support for hardware update of the Access flag for Block and Page descriptors. |
| 0b0010 | As `0b0001`, and adds support for hardware update of dirty state. |
| 0b0011 | As `0b0010`, and adds support for hardware update of the Access flag for Table descriptors. |
| 0b0100 | As `0b0011`, and adds support for hardware tracking of Dirty state Structure. |

All other values are reserved.

FEAT_HAF implements the functionality identified by the value `0b0001`.

FEAT_HAFDBS implements the functionality identified by the value `0b0010`.

FEAT_HAFT implements the functionality identified by the value `0b0011`.

FEAT_HDBSS implements the functionality identified by the value `0b0100`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64MMFR1_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0111, op2 = 0b001)`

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
        X{64}(t) = ID_AA64MMFR1_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64MMFR1_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64MMFR1_EL1();
end;
```
