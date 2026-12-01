# TLBI RPALOS — TLB Range Invalidate GPT Information by PA, Last level, Outer Shareable

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-tlbi-rpalos.html)

Invalidates cached copies of GPT entries from TLBs. Details:

- The invalidation applies to TLB entries containing GPT information that relates to a physical address.
- The invalidation affects all TLBs in the Outer Shareable domain.
- Invalidates TLB entries containing GPT information from the final level of the GPT walk that relates to the supplied physical address.
- Invalidations are range-based, invalidating TLB entries starting from the address in BaseADDR, within the range as specified by SIZE.

The full set of TLB maintenance instructions that invalidate cached GPT entries is: [TLBI PAALL](AArch64-tlbi-paall.md), [TLBI PAALLOS](AArch64-tlbi-paallos.md), [TLBI RPALOS](AArch64-tlbi-rpalos.md), and [TLBI RPAOS](AArch64-tlbi-rpaos.md).

These instructions have the same ordering, observability, and completion behavior as all other TLBI instructions.

### Configuration

This instruction is present only when FEAT_RME is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TLBI RPALOS are **UNDEFINED**.

### Attributes

TLBI RPALOS is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:49]` | RES0 |
| `[48:44]` | SIZE |
| `[43:40]` | Address[55:52] |
| `[39:0]` | Address |

#### Bits [63:49]

Reserved, **RES0**.

#### SIZE, bits [48:44]

Size of the range for invalidation.

If SIZE is a reserved value, no TLB entries are required to be invalidated.

| SIZE | Meaning |
| --- | --- |
| 0b00000 | 4KB. |
| 0b00001 | 16KB. |
| 0b00010 | 64KB. |
| 0b00011 | 2MB. |
| 0b00100 | 32MB. |
| 0b00101 | 512MB. |
| 0b00110 | 1GB. |
| 0b00111 | 16GB. |
| 0b01000 | 64GB. |
| 0b01001 | 512GB. |

All other values are reserved.

If SIZE gives a range smaller than the configured physical granule size in [GPCCR_EL3](AArch64-gpccr_el3.md).PGS, then the Effective value of SIZE is taken to be the size configured by [GPCCR_EL3](AArch64-gpccr_el3.md).PGS.

If [GPCCR_EL3](AArch64-gpccr_el3.md).PGS is configured to a reserved value, no TLB entries are required to be invalidated.

If [GPCCR_EL3](AArch64-gpccr_el3.md).PGS is configured to different values at the broadcasting PE and receiving PE, no TLB entries are required to be invalidated at the receiving PE.

#### Address[55:52], bits [43:40] when FEAT_D128 is implemented

Extension to Address. For more information, see Address.

#### Otherwise

Reserved, **RES0**.

#### Address, bits [39:0]

The starting address for the range of the maintenance instruction.

This field is decoded with reference to the value of [GPCCR_EL3](AArch64-gpccr_el3.md).PGS to give BaseADDR as follows:

| GPCCR_EL3.PGS | BaseADDR |
| --- | --- |
| `0b00` (4KB) | BaseADDR[51:12] = Xt[39:0] |
| `0b10` (16KB) | BaseADDR[51:14] = Xt[39:2] |
| `0b01` (64KB) | BaseADDR[51:16] = Xt[39:4] |

Other bits of BaseADDR are treated as zero, to give the Effective value of BaseADDR.

If the Effective value of BaseADDR is not aligned to the size of the Effective value of SIZE, no TLB entries are required to be invalidated.

If the Effective value of BaseADDR targets an address above the implemented PA range that [ID_AA64MMFR0_EL1](AArch64-id_aa64mmfr0_el1.md).PARange indicates, no TLB entries are required to be invalidated.

If ID_AA64MMFR0_EL1.PARange is `0b0111`, Address[55:52] form the upper part of the BaseADDR value. Otherwise, Address[55:52] are **RES0**.

## Executing TLBI RPALOS

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
TLBI RPALOS{, <Xt>}
```

Encoding: `(op0 = 0b01, op1 = 0b110, CRn = 0b1000, CRm = 0b0100, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    AArch64_TLBI_RPA(TLBILevel_Last, X{64}(t), Broadcast_OSH);
end;
```
