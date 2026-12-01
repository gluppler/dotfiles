# ID_AA64MMFR3_EL1 — AArch64 Memory Model Feature Register 3

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64mmfr3_el1.html)

Provides information about the implemented memory model and memory management support in AArch64 state.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64MMFR3_EL1 are **UNDEFINED**.

> Prior to the introduction of the features described by this register, this register was unnamed and reserved, **RES0** from EL1, EL2, and EL3.

### Attributes

ID_AA64MMFR3_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | Spec_FPACC |
| `[59:56]` | ADERR |
| `[55:52]` | SDERR |
| `[51:48]` | RES0 |
| `[47:44]` | ANERR |
| `[43:40]` | SNERR |
| `[39:36]` | D128_2 |
| `[35:32]` | D128 |
| `[31:28]` | MEC |
| `[27:24]` | AIE |
| `[23:20]` | S2POE |
| `[19:16]` | S1POE |
| `[15:12]` | S2PIE |
| `[11:8]` | S1PIE |
| `[7:4]` | SCTLRX |
| `[3:0]` | TCRX |

#### Spec_FPACC, bits [63:60] when FEAT_FPACCOMBINE is implemented

Speculative behavior in the event of a PAC authentication failure in an implementation that includes FEAT_FPACCOMBINE.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Spec_FPACC | Meaning |
| --- | --- |
| 0b0000 | The implementation does not disclose whether the speculative use of pointers processed by a PAC Authentication is materially different in terms of the impact on cached microarchitectural state between passing and failing of the PAC Authentication. |
| 0b0001 | The speculative use of pointers processed by a PAC Authentication is not materially different in terms of the impact on cached microarchitectural state between passing and failing of the PAC Authentication. |

All other values are reserved.

For the purpose of this definition, cached microarchitecture state is the state of caching agents such as instruction caches, data caches and TLBs which can be altered as a result of speculation caused by a mispredicted execution, but is not restored to the state prior to the speculation when the misprediction is corrected.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### ADERR, bits [59:56]

Asynchronous Device error exceptions. With ID_AA64MMFR3_EL1.SDERR, describes the PE behavior for External aborts signaled on Device memory loads.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ADERR | Meaning |
| --- | --- |
| 0b0000 | If FEAT_RASv2 is not implemented and ID_AA64MMFR3_EL1.SDERR is `0b0000`, then the behavior is not described. Otherwise, the behavior is described by ID_AA64MMFR3_EL1.SDERR. |
| 0b0001 | Some External aborts on Device memory loads are handled asynchronously. |
| 0b0010 | FEAT_ADERR is implemented. SCTLR2_ELx.EnADERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR are implemented.<br>If FEAT_ANERR is also implemented, then software should ensure that all the following apply:<br>• SCTLR2_ELx.EnADERR is set to the value of SCTLR2_ELx.EnANERR.<br>• [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR is set to the value of [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR. |
| 0b0011 | FEAT_ADERR is implemented. SCTLR2_ELx.EnADERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR are implemented.<br>If FEAT_ANERR is also implemented, then SCTLR2_ELx.EnADERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR operate independently of SCTLR2_ELx.EnANERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR. |

All other values are reserved.

Implementation-specific exceptions to applications of this field are described in 'Taking error exceptions'.

When FEAT_RASv2 is implemented and ID_AA64MMFR3_EL1.SDERR is `0b0000`, the value of this field is `0b0001`.

When ID_AA64MMFR3_EL1.SDERR is `0b0001`, the value of this field is `0b0000`.

When ID_AA64MMFR3_EL1.SDERR is `0b0010`, the value of this field is `0b0010`.

When ID_AA64MMFR3_EL1.SDERR is `0b0011`, the value of this field is `0b0011`.

FEAT_ADERR implements the functionality described by the value `0b0010`.

Access to this field is **RO**.

#### SDERR, bits [55:52]

Synchronous Device error exceptions. With ID_AA64MMFR3_EL1.ADERR, describes the PE behavior for External aborts signaled on Device memory loads.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SDERR | Meaning |
| --- | --- |
| 0b0000 | If FEAT_RASv2 is not implemented and ID_AA64MMFR3_EL1.ADERR is `0b0000`, then the behavior is not described. Otherwise, the behavior is described by ID_AA64MMFR3_EL1.ADERR. |
| 0b0001 | All External aborts on Device memory loads are handled synchronously. |
| 0b0010 | FEAT_ADERR is implemented. SCTLR2_ELx.EnADERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR are implemented.<br>If FEAT_ANERR is also implemented, then software should ensure that all the following apply:<br>• SCTLR2_ELx.EnADERR is set to the value of SCTLR2_ELx.EnANERR.<br>• [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR is set to the value of [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR. |
| 0b0011 | FEAT_ADERR is implemented. SCTLR2_ELx.EnADERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR are implemented.<br>If FEAT_ANERR is also implemented, then SCTLR2_ELx.EnADERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR operate independently of SCTLR2_ELx.EnANERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR. |

All other values are reserved.

Implementation-specific exceptions to applications of this field are described in 'Taking error exceptions'.

When FEAT_RASv2 is implemented and ID_AA64MMFR3_EL1.ADERR is `0b0000`, the value of this field is `0b0001`.

When ID_AA64MMFR3_EL1.ADERR is `0b0001`, the value of this field is `0b0000`.

When ID_AA64MMFR3_EL1.ADERR is `0b0010`, the value of this field is `0b0010`.

When ID_AA64MMFR3_EL1.ADERR is `0b0011`, the value of this field is `0b0011`.

FEAT_ADERR implements the functionality described by the value `0b0010`.

Access to this field is **RO**.

#### Bits [51:48]

Reserved, **RES0**.

#### ANERR, bits [47:44]

Asynchronous Normal error exceptions. With ID_AA64MMFR3_EL1.SNERR, describes the PE behavior for External aborts signaled on Normal memory loads.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ANERR | Meaning |
| --- | --- |
| 0b0000 | If FEAT_RASv2 is not implemented and ID_AA64MMFR3_EL1.SNERR is `0b0000`, then the behavior is not described. Otherwise, the behavior is described by ID_AA64MMFR3_EL1.SNERR. |
| 0b0001 | Some External aborts on Normal memory loads are handled asynchronously. |
| 0b0010 | FEAT_ANERR is implemented. SCTLR2_ELx.EnANERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR are implemented.<br>If FEAT_ADERR is also implemented, then software should ensure that all the following apply:<br>• SCTLR2_ELx.EnANERR is set to the value of SCTLR2_ELx.EnADERR.<br>• [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR is set to the value of [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR. |
| 0b0011 | FEAT_ANERR is implemented. SCTLR2_ELx.EnANERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR are implemented.<br>If FEAT_ADERR is also implemented, then SCTLR2_ELx.EnANERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR operate independently of SCTLR2_ELx.EnADERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR. |

All other values are reserved.

Implementation-specific exceptions to applications of this field are described in 'Taking error exceptions'.

When FEAT_RASv2 is implemented and ID_AA64MMFR3_EL1.SNERR is `0b0000`, the value of this field is `0b0001`.

When ID_AA64MMFR3_EL1.SNERR is `0b0001`, the value of this field is `0b0000`.

When ID_AA64MMFR3_EL1.SNERR is `0b0010`, the value of this field is `0b0010`.

When ID_AA64MMFR3_EL1.SNERR is `0b0011`, the value of this field is `0b0011`.

FEAT_ANERR implements the functionality described by the value `0b0010`.

Access to this field is **RO**.

#### SNERR, bits [43:40]

Synchronous Normal error exceptions. With ID_AA64MMFR3_EL1.ANERR, describes the PE behavior for External aborts signaled on Normal memory loads.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SNERR | Meaning |
| --- | --- |
| 0b0000 | If FEAT_RASv2 is not implemented and ID_AA64MMFR3_EL1.ANERR is `0b0000`, then the behavior is not described. Otherwise, the behavior is described by ID_AA64MMFR3_EL1.ANERR. |
| 0b0001 | All External aborts on Normal memory loads are handled synchronously. |
| 0b0010 | FEAT_ANERR is implemented. SCTLR2_ELx.EnANERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR are implemented.<br>If FEAT_ADERR is also implemented, then software should ensure that all the following apply:<br>• SCTLR2_ELx.EnANERR is set to the value of SCTLR2_ELx.EnADERR.<br>• [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR is set to the value of [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR. |
| 0b0011 | FEAT_ANERR is implemented. SCTLR2_ELx.EnANERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR are implemented.<br>If FEAT_ADERR is also implemented, then SCTLR2_ELx.EnANERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSNERR operate independently of SCTLR2_ELx.EnADERR and [HCRX_EL2](AArch64-hcrx_el2.md).EnSDERR. |

All other values are reserved.

Implementation-specific exceptions to applications of this field are described in 'Taking error exceptions'.

When FEAT_RASv2 is implemented and ID_AA64MMFR3_EL1.ANERR is `0b0000`, the value of this field is `0b0001`.

When ID_AA64MMFR3_EL1.ANERR is `0b0001`, the value of this field is `0b0000`.

When ID_AA64MMFR3_EL1.ANERR is `0b0010`, the value of this field is `0b0010`.

When ID_AA64MMFR3_EL1.ANERR is `0b0011`, the value of this field is `0b0011`.

FEAT_ANERR implements the functionality described by the value `0b0010`.

Access to this field is **RO**.

#### D128_2, bits [39:36]

128-bit translation table descriptor at stage 2. Indicates support for 128-bit translation table descriptor at stage 2.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| D128_2 | Meaning |
| --- | --- |
| 0b0000 | 128-bit translation table descriptor Extension at stage 2 is not supported. |
| 0b0001 | 128-bit translation table descriptor Extension at stage 2 is supported. |

All other values are reserved.

> FEAT_D128 allows a hypervisor to support VMSAv9-128 independently for stage 2 and stage 1 translation, and the ID_AA64MMFR3_EL1.D128_2 field allows a nested hypervisor to determine what stage 2 translation table formats are available.

Access to this field is **RO**.

#### D128, bits [35:32]

128-bit translation table descriptor at stage 1. Indicates support for 128-bit translation table descriptor at stage 1.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| D128 | Meaning |
| --- | --- |
| 0b0000 | 128-bit translation table descriptor at stage 1 is not supported. |
| 0b0001 | 128-bit translation table descriptor at stage 1 is supported. |

All other values are reserved.

> FEAT_D128 allows a hypervisor to support VMSAv9-128 independently for stage 2 and stage 1 translation, and the ID_AA64MMFR3_EL1.D128_2 field allows a nested hypervisor to determine what stage 2 translation table formats are available.

Access to this field is **RO**.

#### MEC, bits [31:28]

Indicates support for Memory Encryption Contexts.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MEC | Meaning |
| --- | --- |
| 0b0000 | Memory Encryption Contexts is not supported. |
| 0b0001 | Memory Encryption Contexts is supported, with multiple contexts in the Realm physical address space. |

All other values are reserved.

FEAT_MEC implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### AIE, bits [27:24]

Attribute Indexing. Indicates support for the Attribute Index Enhancement.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| AIE | Meaning |
| --- | --- |
| 0b0000 | The Attribute Index Enhancement is not supported. |
| 0b0001 | The Attribute Index Enhancement at stage 1 is supported. |

All other values are reserved.

FEAT_AIE implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### S2POE, bits [23:20]

Stage 2 Permission Overlay. Indicates support for Permission Overlay at stage 2.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| S2POE | Meaning |
| --- | --- |
| 0b0000 | Permission Overlay at stage 2 is not supported. |
| 0b0001 | Permission Overlay at stage 2 is supported. |

All other values are reserved.

FEAT_S2POE implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### S1POE, bits [19:16]

Stage 1 Permission Overlay. Indicates support for Permission Overlay at stage 1.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| S1POE | Meaning |
| --- | --- |
| 0b0000 | Permission Overlay at stage 1 is not supported. |
| 0b0001 | Permission Overlay at stage 1 is supported. |

All other values are reserved.

FEAT_S1POE implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### S2PIE, bits [15:12]

Stage 2 Permission Indirection. Indicates support for Permission Indirection at stage 2.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| S2PIE | Meaning |
| --- | --- |
| 0b0000 | Permission Indirection at stage 2 is not supported. |
| 0b0001 | Permission Indirection at stage 2 is supported. |

All other values are reserved.

FEAT_S2PIE implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### S1PIE, bits [11:8]

Stage 1 Permission Indirection. Indicates support for Permission Indirection at stage 1.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| S1PIE | Meaning |
| --- | --- |
| 0b0000 | Permission Indirection at stage 1 is not supported. |
| 0b0001 | Permission Indirection at stage 1 is supported. |

All other values are reserved.

FEAT_S1PIE implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### SCTLRX, bits [7:4]

SCTLR Extension. Indicates support for extension of SCTLR_ELx.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SCTLRX | Meaning |
| --- | --- |
| 0b0000 | [SCTLR2_EL1](AArch64-sctlr2_el1.md), [SCTLR2_EL2](AArch64-sctlr2_el2.md), [SCTLR2_EL3](AArch64-sctlr2_el3.md) registers, and their associated trap controls are not implemented. |
| 0b0001 | [SCTLR2_EL1](AArch64-sctlr2_el1.md), [SCTLR2_EL2](AArch64-sctlr2_el2.md), [SCTLR2_EL3](AArch64-sctlr2_el3.md) resisters, and their associated trap controls are implemented. |

All other values are reserved.

From Armv8.9, the value `0b0000` is not permitted.

FEAT_SCTLR2 implements the functionality described by the value `0b0001`.

Access to this field is **RO**.

#### TCRX, bits [3:0]

TCR Extension. Indicates support for extension of TCR_ELx.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TCRX | Meaning |
| --- | --- |
| 0b0000 | [TCR2_EL1](AArch64-tcr2_el1.md), [TCR2_EL2](AArch64-tcr2_el2.md), and their associated trap controls are not implemented. |
| 0b0001 | [TCR2_EL1](AArch64-tcr2_el1.md), [TCR2_EL2](AArch64-tcr2_el2.md), and their associated trap controls are implemented. |

All other values are reserved.

From Armv8.9, the value `0b0000` is not permitted.

FEAT_TCR2 implements the functionality described by the value `0b0001`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64MMFR3_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0111, op2 = 0b011)`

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
    if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_AA64MMFR3_EL1()) || ImpDefBool("ID_AA64MMFR3_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64MMFR3_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64MMFR3_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64MMFR3_EL1();
end;
```
