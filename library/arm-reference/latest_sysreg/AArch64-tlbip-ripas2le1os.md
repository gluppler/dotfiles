# TLBIP RIPAS2LE1OS, TLBIP RIPAS2LE1OSNXS — TLB Range Invalidate by Intermediate Physical Address, Stage 2, Last level, EL1, Outer Shareable

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tlbip-ripas2le1os.html)

If EL2 is implemented and enabled in the current Security state, invalidates cached copies of translation table entries from TLBs that meet all the following requirements:

- The entry is one of the following:
  - A 128-bit stage 2 only translation table entry, from the leaf level of the translation table walk, to the level indicated by the TTL hint, and one of the following applies:
    - TTL64 is 0.
    - TTL64 is 1 and TTL is `0b00` or treated as `0b00`.
  - A 64-bit stage 2 only translation table entry, from the leaf level of the translation table walk, to the level indicated by the TTL hint, and one of the following applies:
    - TTL64 is 0 and TTL is `0b00` or treated as `0b00`.
    - TTL64 is 1.
- The entry is within the address range determined by the formula [BaseADDR <= VA < BaseADDR + ((NUM +1)*2<sup>(5*SCALE +1)</sup> * Translation_Granule_Size)].
- If FEAT_RME is implemented, one of the following applies:
  - [SCR_EL3](AArch64-scr_el3.md).{NSE, NS} is {0, 0} and the entry would be required to translate any IPA in the specified address range using the Secure EL1&0 translation regime.
  - [SCR_EL3](AArch64-scr_el3.md).{NSE, NS} is {0, 1} and the entry would be required to translate any IPA in the specified address range using the Non-secure EL1&0 translation regime.
  - [SCR_EL3](AArch64-scr_el3.md).{NSE, NS} is {1, 1} and the entry would be required to translate any IPA in the specified address range using the Realm EL1&0 translation regime.
- If FEAT_RME is not implemented, one of the following applies:
  - [SCR_EL3](AArch64-scr_el3.md).NS is 0 and the entry would be required to translate any IPA in the specified address range using the Secure EL1&0 translation regime.
  - [SCR_EL3](AArch64-scr_el3.md).NS is 1 and the entry would be required to translate any IPA in the specified address range using the Non-secure EL1&0 translation regime.
- The entry would be used with the current VMID.

The invalidation is not required to apply to caching structures that combine stage 1 and stage 2 translation table entries.

The invalidation applies to all PEs in the same Outer Shareable shareability domain as the PE that executes this System instruction.

If FEAT_TLBID is implemented, the set of PEs is reduced to be PEs that are also within the TLBI Domain specified in the TLBID field and System register configuration.

> When a TLB maintenance instruction is generated to the Secure EL1&0 translation regime and is defined to pass a VMID argument, or would be defined to pass a VMID argument if [SCR_EL3](AArch64-scr_el3.md).EEL2==1, then:
>
> - A PE with [SCR_EL3](AArch64-scr_el3.md).EEL2==1 is not architecturally required to invalidate any entries in the Secure EL1&0 translation of a PE in the same required shareability domain with [SCR_EL3](AArch64-scr_el3.md).EEL2==0.
> - A PE with [SCR_EL3](AArch64-scr_el3.md).EEL2==0 is not architecturally required to invalidate any entries in the Secure EL1&0 translation of a PE in the same required shareability domain with [SCR_EL3](AArch64-scr_el3.md).EEL2==1.
> - A PE is architecturally required to invalidate all relevant entries in the Secure EL1&0 translation of a System MMU in the same required shareability domain with a VMID of 0.

For 128-bit translation table entry, the range of addresses invalidated is **UNPREDICTABLE** when Block or Page size corresponding to TTL and TG, for the translation system is not aligned.

For more information about the architectural requirements for this System instruction, see 'Invalidating TLB entries from stage 2 translations'.

If FEAT_XS is implemented, the nXS variant of this System instruction is defined.

It is **IMPLEMENTATION SPECIFIC** whether the TLBI System instruction with the nXS qualifier invalidates TLB entries with the XS attribute set to 1.

The TLBI System instruction without the nXS qualifier waits for all memory accesses using in-scope old translation information to complete before it is considered complete.

The TLBI System instruction with the nXS qualifier is considered complete when the subset of these memory accesses with XS attribute set to 0 are complete.

### Configuration

This instruction is present only when (FEAT_D128 is implemented or FEAT_TLBID is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBIP RIPAS2LE1OS, TLBIP RIPAS2LE1OSNXS are **UNDEFINED**.

### Attributes

TLBIP RIPAS2LE1OS, TLBIP RIPAS2LE1OSNXS is a 128-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[127:108]` | RES0 |
| `[107:64]` | BaseADDR[55:12] |
| `[63]` | NS |
| `[62:48]` | RES0 |
| `[47:46]` | TG |
| `[45:44]` | SCALE |
| `[43:39]` | NUM |
| `[38:37]` | TTL |
| `[36:33]` | RES0 |
| `[32]` | TTL64 |
| `[31:16]` | RES0 |
| `[15:0]` | TLBID |

#### Bits [127:108]

Reserved, **RES0**.

#### BaseADDR[55:12], bits [107:64]

The starting address for the range of the maintenance instructions. This field is BaseADDR[55:12] for all translation granules.

#### NS, bit [63] when FEAT_RME is implemented

When the instruction is executed and [SCR_EL3](AArch64-scr_el3.md).{NSE, NS} == {0, 0}, NS selects the IPA space.

| NS | Meaning |
| --- | --- |
| 0b0 | IPA is in the Secure IPA space. |
| 0b1 | IPA is in the Non-secure IPA space. |

When the instruction is executed and SCR_EL3.{NSE, NS} == {1, 1}, this field is **RES0**, and the instruction applies only to the Realm IPA space.

When the instruction is executed and SCR_EL3.{NSE, NS} == {0, 1}, this field is **RES0**, and the instruction applies only to the Non-secure IPA space.

#### when FEAT_SEL2 is implemented and FEAT_RME is not implemented

Not Secure. Specifies the IPA space.

| NS | Meaning |
| --- | --- |
| 0b0 | IPA is in the Secure IPA space. |
| 0b1 | IPA is in the Non-secure IPA space. |

When the instruction is executed in Non-secure state, this field is **RES0**, and the instruction applies only to the Non-secure IPA space.

When FEAT_SEL2 is not implemented, or if EL2 is disabled in the current Security state, this field is **RES0**.

#### Otherwise

Reserved, **RES0**.

#### Bits [62:48]

Reserved, **RES0**.

#### TG, bits [47:46]

Translation granule size.

| TG | Meaning |
| --- | --- |
| 0b00 | Reserved. |
| 0b01 | 4K translation granule. |
| 0b10 | 16K translation granule. |
| 0b11 | 64K translation granule. |

The instruction takes a translation granule size for the translations that are being invalidated. If the translations used a different translation granule size than the one being specified, then the architecture does not require that the instruction invalidates any entries.

#### SCALE, bits [45:44]

The exponent element of the calculation that is used to produce the upper range.

#### NUM, bits [43:39]

The base element of the calculation that is used to produce the upper range.

#### TTL, bits [38:37]

TTL Level hint. The TTL hint is only guaranteed to invalidate:

- Non-leaf-level entries in the range up to but not including the level described by the TTL hint.
- Leaf-level entries in the range that match the level described by the TTL hint.

| TTL | Meaning |
| --- | --- |
| 0b00 | The entries in the range can be using any level for the translation table entries. |
| 0b01 | The TTL hint indicates level 1. |
| 0b10 | The TTL hint indicates level 2. |
| 0b11 | The TTL hint indicates level 3. |

#### Bits [36:33]

Reserved, **RES0**.

#### TTL64, bit [32] when FEAT_TLBID is implemented

Specifies that the TTL hint applies to VMSAv8-64 TLB entries.

| TTL64 | Meaning |
| --- | --- |
| 0b0 | The TTL field applies to cached copies of VMSAv9-128 translation table entries. |
| 0b1 | The TTL field applies to cached copies of VMSAv8-64 translation table entries. |

#### Otherwise

Reserved, **RES0**.

#### Bits [31:16]

Reserved, **RES0**.

#### TLBID, bits [15:0] when FEAT_TLBID is implemented

TLBI Domain.

#### Otherwise

Reserved, **RES0**.

## Executing TLBIP RIPAS2LE1OS, TLBIP RIPAS2LE1OSNXS

This system instruction is an alias of the SYSP instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
TLBIP RIPAS2LE1OS{, <Xt>, <Xt2>}
```

Encoding: `(op0 = 0b01, op1 = 0b100, CRn = 0b1000, CRm = 0b0100, op2 = 0b111)`

```asl
if !((IsFeatureImplemented(FEAT_D128) || IsFeatureImplemented(FEAT_TLBID)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x14);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    AArch64_TLBIP_RIPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_OSH, TLBILevel_Last, TLBI_AllAttr, X{128}(t, t2));
elsif PSTATE.EL == EL3 then
    if !EL2Enabled() then
        return;
    else
        if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL1) then
            return;
        else
            AArch64_TLBIP_RIPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_OSH, TLBILevel_Last, TLBI_AllAttr, X{128}(t, t2));
        end;
    end;
end;
```

```asm
TLBIP RIPAS2LE1OSNXS{, <Xt>, <Xt2>}
```

Encoding: `(op0 = 0b01, op1 = 0b100, CRn = 0b1001, CRm = 0b0100, op2 = 0b111)`

```asl
if !((IsFeatureImplemented(FEAT_D128) || IsFeatureImplemented(FEAT_TLBID)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif !IsFeatureImplemented(FEAT_XS) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x14);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    AArch64_TLBIP_RIPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_OSH, TLBILevel_Last, TLBI_ExcludeXS, X{128}(t, t2));
elsif PSTATE.EL == EL3 then
    if !EL2Enabled() then
        return;
    else
        if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL1) then
            return;
        else
            AArch64_TLBIP_RIPAS2(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_OSH, TLBILevel_Last, TLBI_ExcludeXS, X{128}(t, t2));
        end;
    end;
end;
```
