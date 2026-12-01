# TLBI VALE3OS, TLBI VALE3OSNXS — TLB Invalidate by VA, Last level, EL3, Outer Shareable

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tlbi-vale3os.html)

If EL3 is implemented, invalidates cached copies of translation table entries from TLBs that meet all the following requirements:

- The entry is one of the following:
  - A 64-bit stage 1 translation table entry, from the final level of the translation table walk.
  - If FEAT_D128 is implemented, a 128-bit stage 1 translation table entry, from the final level of the translation table walk, if TTL[3:2] is `0b00`.
- The entry would be required to translate the specified VA using the EL3 translation regime.

The invalidation applies to all PEs in the same Outer Shareable shareability domain as the PE that executes this System instruction.

If FEAT_XS is implemented, the nXS variant of this System instruction is defined.

It is **IMPLEMENTATION SPECIFIC** whether the TLBI System instruction with the nXS qualifier invalidates TLB entries with the XS attribute set to 1.

The TLBI System instruction without the nXS qualifier waits for all memory accesses using in-scope old translation information to complete before it is considered complete.

The TLBI System instruction with the nXS qualifier is considered complete when the subset of these memory accesses with XS attribute set to 0 are complete.

### Configuration

This instruction is present only when FEAT_TLBIOS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBI VALE3OS, TLBI VALE3OSNXS are **UNDEFINED**.

### Attributes

TLBI VALE3OS, TLBI VALE3OSNXS is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:44]` | TTL |
| `[43:0]` | VA[55:12] |

#### Bits [63:48]

Reserved, **RES0**.

#### TTL, bits [47:44] when FEAT_TTL is implemented

Translation Table Level. Indicates the level of the translation table walk that holds the leaf entry for the address being invalidated.

| TTL | Meaning |
| --- | --- |
| 0b00xx | No information supplied as to the translation table level. Hardware must assume that the entry can be from any level. In this case, TTL\<1:0\> is **RES0**. |
| 0b01xx | The entry comes from a 4KB translation granule. The level of walk for the leaf level `0bxx` is encoded as:<br>`0b00` : If FEAT_LPA2 is implemented, level 0. Otherwise, treat as if TTL\<3:2\> is `0b00`.<br>`0b01` : Level 1.<br>`0b10` : Level 2.<br>`0b11` : Level 3. |
| 0b10xx | The entry comes from a 16KB translation granule. The level of walk for the leaf level `0bxx` is encoded as:<br>`0b00` : Reserved. Treat as if TTL\<3:2\> is `0b00`.<br>`0b01` : If FEAT_LPA2 is implemented, level 1. Otherwise, treat as if TTL\<3:2\> is `0b00`.<br>`0b10` : Level 2.<br>`0b11` : Level 3. |
| 0b11xx | The entry comes from a 64KB translation granule. The level of walk for the leaf level `0bxx` is encoded as:<br>`0b00` : Reserved. Treat as if TTL\<3:2\> is `0b00`.<br>`0b01` : Level 1.<br>`0b10` : Level 2.<br>`0b11` : Level 3. |

If an incorrect value of the TTL field is specified for the entry being invalidated by the instruction, then no entries are required by the architecture to be invalidated from the TLB.

#### Otherwise

Reserved, **RES0**.

#### VA[55:12], bits [43:0]

Bits[55:12] of the virtual address to match. Any appropriate TLB entries that match the ASID value (if appropriate) and VA will be affected by this System instruction.

If the TLB maintenance instructions are targeting a translation regime that is using AArch32, and so has a VA of only 32 bits, then the software must treat bits[55:32] as **RES0**.

The treatment of the low-order bits of this field depends on the translation granule size, as follows:

- Where a 4KB translation granule is being used, all bits are valid and used for the invalidation.
- Where a 16KB translation granule is being used, bits [1:0] of this field are **RES0** and ignored when the instruction is executed, because VA[13:12] have no effect on the operation of the instruction.
- Where a 64KB translation granule is being used, bits [3:0] of this field are **RES0** and ignored when the instruction is executed, because VA[15:12] have no effect on the operation of the instruction.

## Executing TLBI VALE3OS, TLBI VALE3OSNXS

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
TLBI VALE3OS{, <Xt>}
```

Encoding: `(op0 = 0b01, op1 = 0b110, CRn = 0b1000, CRm = 0b0001, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_TLBIOS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL3) then
        return;
    else
        AArch64_TLBI_VA(SecurityStateAtEL(EL3), Regime_EL3, VMID_NONE, Broadcast_OSH, TLBILevel_Last, TLBI_AllAttr, X{64}(t));
    end;
end;
```

#### When FEAT_XS is implemented

```asm
TLBI VALE3OSNXS{, <Xt>}
```

Encoding: `(op0 = 0b01, op1 = 0b110, CRn = 0b1001, CRm = 0b0001, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_TLBIOS) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif !IsFeatureImplemented(FEAT_XS) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_RME) && !ValidSecurityStateAtEL(EL3) then
        return;
    else
        AArch64_TLBI_VA(SecurityStateAtEL(EL3), Regime_EL3, VMID_NONE, Broadcast_OSH, TLBILevel_Last, TLBI_ExcludeXS, X{64}(t));
    end;
end;
```
