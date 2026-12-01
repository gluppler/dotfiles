# TLBIP VAE1IS, TLBIP VAE1ISNXS — TLB Invalidate Pair by VA, EL1, Inner Shareable

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tlbip-vae1is.html)

Invalidates cached copies of translation table entries from TLBs that meet all the following requirements:

- The entry is one of the following:
  - A 128-bit stage 1 translation table entry, and one of the following applies:
    - TTL64 is 0.
    - TTL64 is 1 and TTL[3:2] is `0b00` or treated as `0b00`.
  - A 64-bit stage 1 translation table entry, and one of the following applies:
    - TTL64 is 0 and TTL[3:2] is `0b00` or treated as `0b00`.
    - TTL64 is 1.
- The entry would be required to translate the specified VA, and one of the following applies:
  - The entry is from a level of lookup above the final level and matches the specified ASID.
  - The entry is a global entry from the final level of lookup.
  - The entry is a non-global entry from the final level of lookup that matches the specified ASID.
- When EL2 is implemented and enabled in the current Security state:
  - If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is not {1, 1}, the entry would be used with the current VMID and would be required to translate the specified VA using the EL1&0 translation regime for the Security state.
  - If the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}, the entry would be required to translate the specified VA using the EL2&0 translation regime for the Security state.
- When EL2 is not implemented or is disabled in the current Security state, the entry would be required to translate the specified VA using the EL1&0 translation regime for the Security state.
- The Security state is indicated by the value of [SCR_EL3](AArch64-scr_el3.md).NS if FEAT_RME is not implemented, or [SCR_EL3](AArch64-scr_el3.md).{NSE, NS} if FEAT_RME is implemented.

The invalidation applies to all PEs in the same Inner Shareable shareability domain as the PE that executes this System instruction.

If FEAT_TLBID is implemented, the set of PEs is reduced to be PEs that are also within the TLBI Domain specified in the TLBID field and System register configuration.

> From Armv8.4, when a TLB maintenance instruction is generated to the Secure EL1&0 translation regime and is defined to pass a VMID argument, or would be defined to pass a VMID argument if [SCR_EL3](AArch64-scr_el3.md).EEL2==1, then:
>
> - A PE with [SCR_EL3](AArch64-scr_el3.md).EEL2==1 is not architecturally required to invalidate any entries in the Secure EL1&0 translation of a PE in the same required shareability domain with [SCR_EL3](AArch64-scr_el3.md).EEL2==0.
> - A PE with [SCR_EL3](AArch64-scr_el3.md).EEL2==0 is not architecturally required to invalidate any entries in the Secure EL1&0 translation of a PE in the same required shareability domain with [SCR_EL3](AArch64-scr_el3.md).EEL2==1.
> - A PE is architecturally required to invalidate all relevant entries in the Secure EL1&0 translation of a System MMU in the same required shareability domain with a VMID of 0.

If FEAT_XS is implemented, the nXS variant of this System instruction is defined.

It is **IMPLEMENTATION SPECIFIC** whether the TLBI System instruction with the nXS qualifier invalidates TLB entries with the XS attribute set to 1.

The TLBI System instruction without the nXS qualifier waits for all memory accesses using in-scope old translation information to complete before it is considered complete.

The TLBI System instruction with the nXS qualifier is considered complete when the subset of these memory accesses with XS attribute set to 0 are complete.

### Configuration

This instruction is present only when (FEAT_D128 is implemented or FEAT_TLBID is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBIP VAE1IS, TLBIP VAE1ISNXS are **UNDEFINED**.

### Attributes

TLBIP VAE1IS, TLBIP VAE1ISNXS is a 128-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[127:108]` | RES0 |
| `[107:64]` | VA[55:12] |
| `[63:48]` | ASID |
| `[47:44]` | TTL |
| `[43:33]` | RES0 |
| `[32]` | TTL64 |
| `[31:16]` | RES0 |
| `[15:0]` | TLBID |

#### Bits [127:108]

Reserved, **RES0**.

#### VA[55:12], bits [107:64]

Bits[55:12] of the virtual address to match. Any appropriate TLB entries that match the ASID value (if appropriate) and VA will be affected by this System instruction.

The treatment of the low-order bits of this field depends on the translation granule size, as follows:

- Where a 4KB translation granule is being used, all bits are valid and used for the invalidation.
- Where a 16KB translation granule is being used, bits [1:0] of this field are **RES0** and ignored when the instruction is executed, because VA[13:12] have no effect on the operation of the instruction.
- Where a 64KB translation granule is being used, bits [3:0] of this field are **RES0** and ignored when the instruction is executed, because VA[15:12] have no effect on the operation of the instruction.

#### ASID, bits [63:48]

ASID value to match. Any TLB entries that match the ASID value and VA value will be affected by this System instruction.

Global TLB entries that match the VA value will be affected by this System instruction, regardless of the value of the ASID field.

If the implementation supports 16 bits of ASID, then the upper 8 bits of the ASID must be written to 0 by software when the context being invalidated only uses 8 bits.

#### TTL, bits [47:44] when FEAT_TTL is implemented

Translation Table Level. Indicates the level of the translation table walk that holds the leaf entry for the address being invalidated.

| TTL | Meaning |
| --- | --- |
| 0b00xx | No information supplied as to the translation table level. Hardware must assume that the entry can be from any level. In this case, TTL\<1:0\> is **RES0**. |
| 0b01xx | The entry comes from a 4KB translation granule. The level of walk for the leaf level `0bxx` is encoded as:<br>`0b00` : Level 0.<br>`0b01` : Level 1.<br>`0b10` : Level 2.<br>`0b11` : Level 3. |
| 0b10xx | The entry comes from a 16KB translation granule. The level of walk for the leaf level `0bxx` is encoded as:<br>`0b00` : Reserved. Treat as if TTL\<3:2\> is `0b00`.<br>`0b01` : Level 1.<br>`0b10` : Level 2.<br>`0b11` : Level 3. |
| 0b11xx | The entry comes from a 64KB translation granule. The level of walk for the leaf level `0bxx` is encoded as:<br>`0b00` : Reserved. Treat as if TTL\<3:2\> is `0b00`.<br>`0b01` : Level 1.<br>`0b10` : Level 2.<br>`0b11` : Level 3. |

If an incorrect value of the TTL field is specified for the entry being invalidated by the instruction, then no entries are required by the architecture to be invalidated from the TLB.

#### Otherwise

Reserved, **RES0**.

#### Bits [43:33]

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

## Executing TLBIP VAE1IS, TLBIP VAE1ISNXS

This system instruction is an alias of the SYSP instruction.

The following pseudocode describes traps which apply to the System instruction. For information about changes to the scope of the invalidation to the instruction under different conditions, see `AArch64_TLBIP_VA()` in the Pseudocode for AArch64 operation.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
TLBIP VAE1IS{, <Xt>, <Xt2>}
```

Encoding: `(op0 = 0b01, op1 = 0b000, CRn = 0b1000, CRm = 0b0011, op2 = 0b001)`

```asl
if !((IsFeatureImplemented(FEAT_D128) || IsFeatureImplemented(FEAT_TLBID)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && (HCR_EL2().TTLB == '1' || HCR_EL2().TTLBIS == '1') && !(IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' && NVHCR_EL2().TGE == '1' && HCRX_EL2().NVnTTLBIS == '1') then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().TLBIVAE1IS == '1' then
        AArch64_SystemAccessTrap(EL2, 0x14);
    else
        AArch64_TLBIP_VA(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_ISH, TLBILevel_Any, TLBI_AllAttr, X{128}(t, t2));
    end;
elsif PSTATE.EL == EL2 then
    AArch64_TLBIP_VA(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_ISH, TLBILevel_Any, TLBI_AllAttr, X{128}(t, t2));
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL1) then
        return;
    else
        AArch64_TLBIP_VA(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_ISH, TLBILevel_Any, TLBI_AllAttr, X{128}(t, t2));
    end;
end;
```

```asm
TLBIP VAE1ISNXS{, <Xt>, <Xt2>}
```

Encoding: `(op0 = 0b01, op1 = 0b000, CRn = 0b1001, CRm = 0b0011, op2 = 0b001)`

```asl
if !((IsFeatureImplemented(FEAT_D128) || IsFeatureImplemented(FEAT_TLBID)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif !IsFeatureImplemented(FEAT_XS) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && (HCR_EL2().TTLB == '1' || HCR_EL2().TTLBIS == '1') && !(IsFeatureImplemented(FEAT_NV3) && EffectiveHCRX_EL2_NVTGE() == '1' && NVHCR_EL2().TGE == '1' && HCRX_EL2().NVnTTLBIS == '1') then
        AArch64_SystemAccessTrap(EL2, 0x14);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && IsFeatureImplemented(FEAT_HCX) && (!IsHCRXEL2Enabled() || HCRX_EL2().FGTnXS == '0') && HFGITR_EL2().TLBIVAE1IS == '1' then
        AArch64_SystemAccessTrap(EL2, 0x14);
    else
        AArch64_TLBIP_VA(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_ISH, TLBILevel_Any, TLBI_ExcludeXS, X{128}(t, t2));
    end;
elsif PSTATE.EL == EL2 then
    AArch64_TLBIP_VA(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_ISH, TLBILevel_Any, TLBI_ExcludeXS, X{128}(t, t2));
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL1) then
        return;
    else
        AArch64_TLBIP_VA(SecurityStateAtEL(EL1), Regime_EL10, VMID(), Broadcast_ISH, TLBILevel_Any, TLBI_ExcludeXS, X{128}(t, t2));
    end;
end;
```
