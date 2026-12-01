# ID_AA64MMFR2_EL1 — AArch64 Memory Model Feature Register 2

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-id_aa64mmfr2_el1.html)

Provides information about the implemented memory model and memory management support in AArch64 state.

For general information about the interpretation of the ID registers, see 'Principles of the ID scheme for fields in ID registers'.

### Configuration

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ID_AA64MMFR2_EL1 are **UNDEFINED**.

> Prior to the introduction of the features described by this register, this register was unnamed and reserved, **RES0** from EL1, EL2, and EL3.

### Attributes

ID_AA64MMFR2_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:60]` | E0PD |
| `[59:56]` | EVT |
| `[55:52]` | BBM |
| `[51:48]` | TTL |
| `[47:44]` | HCRMAC |
| `[43:40]` | FWB |
| `[39:36]` | IDS |
| `[35:32]` | AT |
| `[31:28]` | ST |
| `[27:24]` | NV |
| `[23:20]` | CCIDX |
| `[19:16]` | VARange |
| `[15:12]` | IESB |
| `[11:8]` | LSM |
| `[7:4]` | UAO |
| `[3:0]` | CnP |

#### E0PD, bits [63:60]

Indicates support for the E0PD mechanism.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| E0PD | Meaning |
| --- | --- |
| 0b0000 | E0PDx mechanism is not implemented. |
| 0b0001 | E0PDx mechanism is implemented. |

All other values are reserved.

FEAT_E0PD implements the functionality identified by the value `0b0001`.

In Armv8.4, the permitted values are `0b0000` and `0b0001`.

From Armv8.5, the only permitted value is `0b0001`.

If FEAT_E0PD is implemented, FEAT_CSV3 must be implemented.

Access to this field is **RO**.

#### EVT, bits [59:56]

Enhanced Virtualization Traps. If EL2 is implemented, indicates support for the [HCR_EL2](AArch64-hcr_el2.md).{TTLBOS, TTLBIS, TOCU, TICAB, TID4} traps.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EVT | Meaning |
| --- | --- |
| 0b0000 | [HCR_EL2](AArch64-hcr_el2.md).{TTLBOS, TTLBIS, TOCU, TICAB, TID4} traps are not supported. |
| 0b0001 | [HCR_EL2](AArch64-hcr_el2.md).{TOCU, TICAB, TID4} traps are supported. |
| 0b0010 | As `0b0001`, and [HCR_EL2](AArch64-hcr_el2.md).{TTLBOS, TTLBIS} traps are supported. |

All other values are reserved.

FEAT_EVT implements the functionality identified by the value `0b0001`.

FEAT_EVT2 implements the functionality identified by the value `0b0010`.

If EL2 is not implemented, the only permitted value is `0b0000`.

From Armv8.5, if EL2 is implemented, the value `0b0001` is not permitted.

Access to this field is **RO**.

#### BBM, bits [55:52]

Allows identification of the requirements of the hardware to have break-before-make sequences when changing block or table size for a translation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| BBM | Meaning |
| --- | --- |
| 0b0000 | Break-before-make sequence must be used. |
| 0b0001 | Level 1 support for changing block size is supported. |
| 0b0010 | Level 2 support for changing block size is supported. |
| 0b0011 | Level 3 support for changing block size is supported. |

All other values are reserved.

FEAT_BBML1 implements the functionality identified by the value `0b0001`.

FEAT_BBML2 implements the functionality identified by the value `0b0010`.

FEAT_BBML3 implements the functionality identified by the value `0b0011`.

Access to this field is **RO**.

#### TTL, bits [51:48]

Indicates support for TTL field in address operations.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TTL | Meaning |
| --- | --- |
| 0b0000 | TLB maintenance instructions by address have bits[47:44] as **RES0**. |
| 0b0001 | TLB maintenance instructions by address have bits[47:44] holding the TTL field. |

All other values are reserved.

FEAT_TTL implements the functionality identified by the value `0b0001`.

This field affects [TLBI IPAS2E1](AArch64-tlbi-ipas2e1.md), [TLBI IPAS2E1IS](AArch64-tlbi-ipas2e1is.md), [TLBI IPAS2E1OS](AArch64-tlbi-ipas2e1os.md), [TLBI IPAS2LE1](AArch64-tlbi-ipas2le1.md), [TLBI IPAS2LE1IS](AArch64-tlbi-ipas2le1is.md), [TLBI IPAS2LE1OS](AArch64-tlbi-ipas2le1os.md), [TLBI VAAE1](AArch64-tlbi-vaae1.md), [TLBI VAAE1IS](AArch64-tlbi-vaae1is.md), [TLBI VAAE1OS](AArch64-tlbi-vaae1os.md), [TLBI VAALE1](AArch64-tlbi-vaale1.md), [TLBI VAALE1IS](AArch64-tlbi-vaale1is.md), [TLBI VAALE1OS](AArch64-tlbi-vaale1os.md), [TLBI VAE1](AArch64-tlbi-vae1.md), [TLBI VAE1IS](AArch64-tlbi-vae1is.md), [TLBI VAE1OS](AArch64-tlbi-vae1os.md), [TLBI VAE2](AArch64-tlbi-vae2.md), [TLBI VAE2IS](AArch64-tlbi-vae2is.md), [TLBI VAE2OS](AArch64-tlbi-vae2os.md), [TLBI VAE3](AArch64-tlbi-vae3.md), [TLBI VAE3IS](AArch64-tlbi-vae3is.md), [TLBI VAE3OS](AArch64-tlbi-vae3os.md),[TLBI VALE1](AArch64-tlbi-vale1.md), [TLBI VALE1IS](AArch64-tlbi-vale1is.md), [TLBI VALE1OS](AArch64-tlbi-vale1os.md), [TLBI VALE2](AArch64-tlbi-vale2.md), [TLBI VALE2IS](AArch64-tlbi-vale2is.md), [TLBI VALE2OS](AArch64-tlbi-vale2os.md), [TLBI VALE3](AArch64-tlbi-vale3.md), [TLBI VALE3IS](AArch64-tlbi-vale3is.md), [TLBI VALE3OS](AArch64-tlbi-vale3os.md).

From Armv8.4, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### HCRMAC, bits [47:44]

If EL2 is implemented, indicates support for programming [HCR_EL2](AArch64-hcr_el2.md).{DCT, FWB, ID, CD, DC, PTW}.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HCRMAC | Meaning |
| --- | --- |
| 0b0000 | FEAT_HCRMAC is implemented. |
| 0b1111 | FEAT_HCRMAC is not implemented. |

All other values are reserved.

If FEAT_HCRMAC is implemented, then the following fields can be programmed to 0 or 1:

- [HCR_EL2](AArch64-hcr_el2.md).{CD, ID, DC, PTW}.
- If FEAT_MTE2 is implemented, [HCR_EL2](AArch64-hcr_el2.md).DCT.
- If FEAT_S2FWB is implemented, [HCR_EL2](AArch64-hcr_el2.md).FWB.

If FEAT_HCRMAC is not implemented, then all of the following apply:

- [HCR_EL2](AArch64-hcr_el2.md).{CD, ID, DC} are **RES0**.
- If FEAT_MTE2 is implemented, [HCR_EL2](AArch64-hcr_el2.md).DCT is **RES0**.
- [HCR_EL2](AArch64-hcr_el2.md).PTW is **RES1**.
- If FEAT_S2FWB is implemented, [HCR_EL2](AArch64-hcr_el2.md).FWB is **RES1**.

Access to this field is **RO**.

#### FWB, bits [43:40]

Indicates support for [HCR_EL2](AArch64-hcr_el2.md).FWB.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FWB | Meaning |
| --- | --- |
| 0b0000 | [HCR_EL2](AArch64-hcr_el2.md).FWB bit is not supported. |
| 0b0001 | [HCR_EL2](AArch64-hcr_el2.md).FWB is supported. |

All other values are reserved.

FEAT_S2FWB implements the functionality identified by the value `0b0001`.

From Armv8.4, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### IDS, bits [39:36]

Indicates the EC syndrome value in ESR_ELx.EC that is reported if an exception is generated by a read access to the feature ID space.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IDS | Meaning |
| --- | --- |
| 0b0000 | An exception which is generated by a read access to the feature ID space, other than a trap caused by [HCR_EL2](AArch64-hcr_el2.md).TIDx, [SCTLR_EL1](AArch64-sctlr_el1.md).UCT, or [SCTLR_EL2](AArch64-sctlr_el2.md).UCT is reported by ESR_ELx.EC == `0x0`. |
| 0b0001 | All exceptions generated by an AArch64 read access to the feature ID space are reported by ESR_ELx.EC == `0x18`. |
| 0b0010 | As `0b0001` and introduces support for trapping ID register accesses to EL3. |

All other values are reserved.

The Feature ID space is defined as the System register space in AArch64 with op0==3, op1=={0, 1, 3}, CRn==0, CRm=={0-7}, op2=={0-7}.

FEAT_IDST implements the functionality identified by the value `0b0001`.

FEAT_IDTE3 implements the functionality identified by `0b0010`.

From Armv8.4, the value `0b0000` is not permitted.

From Armv9.6, if EL3 is implemented, the value `0b0001` is not permitted.

Access to this field is **RO**.

#### AT, bits [35:32]

Identifies support for unaligned single-copy atomicity.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| AT | Meaning |
| --- | --- |
| 0b0000 | Unaligned single-copy atomicity is not supported. |
| 0b0001 | Unaligned single-copy atomicity is supported for loads, stores, and atomic instructions, if all bytes being accessed are within a single naturally aligned quantity of the size indicated by [CTR_EL0](AArch64-ctr_el0.md).LSE2Size.<br>The SCTLR_ELx.nAA control bit is implemented. |

All other values are reserved.

FEAT_LSE2 implements the functionality identified by the value `0b0001`.

From Armv8.4, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### ST, bits [31:28]

Identifies support for small translation tables.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ST | Meaning |
| --- | --- |
| 0b0000 | The maximum value of the TCR_ELx.{T0SZ,T1SZ} and [VTCR_EL2](AArch64-vtcr_el2.md).T0SZ fields is 39. |
| 0b0001 | The maximum value of the TCR_ELx.{T0SZ,T1SZ} and [VTCR_EL2](AArch64-vtcr_el2.md).T0SZ fields is 48 for 4KB and 16KB granules, and 47 for 64KB granules. |

All other values are reserved.

FEAT_TTST implements the functionality identified by the value `0b0001`.

When FEAT_SEL2 is implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### NV, bits [27:24]

Nested Virtualization. If EL2 is implemented, indicates support for the use of nested virtualization.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NV | Meaning |
| --- | --- |
| 0b0000 | If [ID_AA64MMFR4_EL1](AArch64-id_aa64mmfr4_el1.md).NV_frac != `0b0000`, support for nested virtualization is described in [ID_AA64MMFR4_EL1](AArch64-id_aa64mmfr4_el1.md).NV_frac. Otherwise, nested virtualization is not supported. |
| 0b0001 | The [HCR_EL2](AArch64-hcr_el2.md).{AT, NV1, NV} bits are implemented. |
| 0b0010 | The [VNCR_EL2](AArch64-vncr_el2.md) register and the [HCR_EL2](AArch64-hcr_el2.md).{NV2, AT, NV1, NV} bits are implemented. |

All other values are reserved.

If EL2 is not implemented, the only permitted value is `0b0000`.

FEAT_NV implements the functionality identified by the value `0b0001`.

FEAT_NV2 implements the functionality identified by the value `0b0010`.

In Armv8.3, if EL2 is implemented, the permitted values are `0b0000` and `0b0001`.

From Armv8.4, if EL2 is implemented, the permitted values are `0b0000`, `0b0001`, and `0b0010`.

Access to this field is **RO**.

#### CCIDX, bits [23:20]

Support for the use of revised [CCSIDR_EL1](AArch64-ccsidr_el1.md) register format.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CCIDX | Meaning |
| --- | --- |
| 0b0000 | 32-bit format implemented for all levels of the [CCSIDR_EL1](AArch64-ccsidr_el1.md). |
| 0b0001 | 64-bit format implemented for all levels of the [CCSIDR_EL1](AArch64-ccsidr_el1.md). |

All other values are reserved.

FEAT_CCIDX implements the functionality identified by the value `0b0001`.

From Armv8.3, the permitted values are `0b0000` and `0b0001`.

Access to this field is **RO**.

#### VARange, bits [19:16]

Indicates support for a larger virtual address.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| VARange | Meaning | Applies when |
| --- | --- | --- |
| 0b0000 | VMSAv8-64 supports 48-bit VAs. |  |
| 0b0001 | VMSAv8-64 supports 52-bit VAs when using the 64KB translation granule. The size for other translation granules is not defined by this field. |  |
| 0b0010 | VMSAv9-128 supports 56-bit VAs. | When FEAT_D128 is implemented |

All other values are reserved.

FEAT_LVA implements the functionality identified by the value `0b0001`.

FEAT_LVA3 implements the functionality identified by the value `0b0010`.

Access to this field is **RO**.

#### IESB, bits [15:12]

Indicates support for the IESB fields in the SCTLR_ELx and ESR_ELx registers.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| IESB | Meaning | Applies when |
| --- | --- | --- |
| 0b0000 | IESB fields in the SCTLR_ELx and ESR_ELx registers is not supported. |  |
| 0b0001 | IESB fields in the SCTLR_ELx and ESR_ELx registers is supported.<br>If an SError exception is taken ELx as a result of the error synchronization event generated on exception entry by the FEAT_IESB mechanism, then the PE sets ESR_ELx.IESB bit in the SError exception syndrome to `0b1`.<br>If an SError exception is taken to ELx as a result of the error synchronization event generated on exception return by the FEAT_IESB mechanism, then the PE sets the ESR_ELx.IESB bit in the SError exception syndrome to an **IMPLEMENTATION DEFINED** choice of `0b0` or `0b1`. |  |
| 0b0010 | As `0b0001`, except that if an SError exception is taken to ELx as a result of the error synchronization event generated on exception return by the FEAT_IESB mechanism, then the PE sets the ESR_ELx.IESB bit in the SError exception syndrome to `0b0`. | When FEAT_IESBv1p1 is implemented |

All other values are reserved.

FEAT_IESB implements the functionality identified by the value `0b0001`.

FEAT_IESBv1p1 implements the functionality identified by the value `0b0010`.

Access to this field is **RO**.

#### LSM, bits [11:8]

Indicates support for LSMAOE and nTLSMD bits in [SCTLR_EL1](AArch64-sctlr_el1.md) and [SCTLR_EL2](AArch64-sctlr_el2.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LSM | Meaning |
| --- | --- |
| 0b0000 | LSMAOE and nTLSMD bits not supported. |
| 0b0001 | LSMAOE and nTLSMD bits supported. |

All other values are reserved.

FEAT_LSMAOC implements the functionality identified by the value `0b0001`.

Access to this field is **RO**.

#### UAO, bits [7:4]

User Access Override.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UAO | Meaning |
| --- | --- |
| 0b0000 | UAO not supported. |
| 0b0001 | UAO supported. |

All other values are reserved.

FEAT_UAO implements the functionality identified by the value `0b0001`.

From Armv8.2, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### CnP, bits [3:0]

Indicates support for Common not Private translations.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CnP | Meaning |
| --- | --- |
| 0b0000 | Common not Private translations not supported. |
| 0b0001 | Common not Private translations supported. |

All other values are reserved.

FEAT_TTCNP implements the functionality identified by the value `0b0001`.

From Armv8.2, the value `0b0000` is not permitted.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, ID_AA64MMFR2_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0111, op2 = 0b010)`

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
    if EL2Enabled() && (IsFeatureImplemented(FEAT_FGT) || !IsZero(ID_AA64MMFR2_EL1()) || ImpDefBool("ID_AA64MMFR2_EL1 trapped by HCR_EL2.TID3")) && HCR_EL2().TID3 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64MMFR2_EL1();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID3 == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = ID_AA64MMFR2_EL1();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = ID_AA64MMFR2_EL1();
end;
```
