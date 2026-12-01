# TLBIP VALE3IS, TLBIP VALE3ISNXS — TLB Invalidate Pair by VA, Last level, EL3, Inner Shareable

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tlbip-vale3is.html)

If EL3 is implemented, invalidates cached copies of translation table entries from TLBs that meet all the following requirements:

- The entry is one of the following:
  - A 128-bit stage 1 translation table entry, from the final level of the translation table walk, and one of the following applies:
    - TTL64 is 0.
    - TTL64 is 1 and TTL[3:2] is `0b00` or treated as `0b00`.
  - A 64-bit stage 1 translation table entry, from the final level of the translation table walk, and one of the following applies:
    - TTL64 is 0 and TTL[3:2] is `0b00` or treated as `0b00`.
    - TTL64 is 1.
- The entry would be required to translate the specified VA using the EL3 translation regime.

The invalidation applies to all PEs in the same Inner Shareable shareability domain as the PE that executes this System instruction.

If FEAT_XS is implemented, the nXS variant of this System instruction is defined.

It is **IMPLEMENTATION SPECIFIC** whether the TLBI System instruction with the nXS qualifier invalidates TLB entries with the XS attribute set to 1.

The TLBI System instruction without the nXS qualifier waits for all memory accesses using in-scope old translation information to complete before it is considered complete.

The TLBI System instruction with the nXS qualifier is considered complete when the subset of these memory accesses with XS attribute set to 0 are complete.

### Configuration

This instruction is present only when FEAT_D128 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBIP VALE3IS, TLBIP VALE3ISNXS are **UNDEFINED**.

### Attributes

TLBIP VALE3IS, TLBIP VALE3ISNXS is a 128-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[127:108]` | RES0 |
| `[107:64]` | VA[55:12] |
| `[63:48]` | RES0 |
| `[47:44]` | TTL |
| `[43:33]` | RES0 |
| `[32]` | TTL64 |
| `[31:0]` | RES0 |

#### Bits [127:108]

Reserved, **RES0**.

#### VA[55:12], bits [107:64]

Bits[55:12] of the virtual address to match. Any appropriate TLB entries that match the ASID value (if appropriate) and VA will be affected by this System instruction.

The treatment of the low-order bits of this field depends on the translation granule size, as follows:

- Where a 4KB translation granule is being used, all bits are valid and used for the invalidation.
- Where a 16KB translation granule is being used, bits [1:0] of this field are **RES0** and ignored when the instruction is executed, because VA[13:12] have no effect on the operation of the instruction.
- Where a 64KB translation granule is being used, bits [3:0] of this field are **RES0** and ignored when the instruction is executed, because VA[15:12] have no effect on the operation of the instruction.

#### Bits [63:48]

Reserved, **RES0**.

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

#### Bits [31:0]

Reserved, **RES0**.

## Executing TLBIP VALE3IS, TLBIP VALE3ISNXS

This system instruction is an alias of the SYSP instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
TLBIP VALE3IS{, <Xt>, <Xt2>}
```

Encoding: `(op0 = 0b01, op1 = 0b110, CRn = 0b1000, CRm = 0b0011, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_D128) && IsFeatureImplemented(FEAT_AA64)) then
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
        AArch64_TLBIP_VA(SecurityStateAtEL(EL3), Regime_EL3, VMID_NONE, Broadcast_ISH, TLBILevel_Last, TLBI_AllAttr, X{128}(t, t2));
    end;
end;
```

```asm
TLBIP VALE3ISNXS{, <Xt>, <Xt2>}
```

Encoding: `(op0 = 0b01, op1 = 0b110, CRn = 0b1001, CRm = 0b0011, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_D128) && IsFeatureImplemented(FEAT_AA64)) then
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
        AArch64_TLBIP_VA(SecurityStateAtEL(EL3), Regime_EL3, VMID_NONE, Broadcast_ISH, TLBILevel_Last, TLBI_ExcludeXS, X{128}(t, t2));
    end;
end;
```
