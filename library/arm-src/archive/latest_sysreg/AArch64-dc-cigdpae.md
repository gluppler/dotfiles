# DC CIGDPAE — Clean and invalidate of data and allocation tags by PA to PoE

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dc-cigdpae.html)

Clean and invalidate of data and allocation tags by PA to PoE.

### Configuration

This instruction is present only when FEAT_MEC is implemented, FEAT_MTE2 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to DC CIGDPAE are **UNDEFINED**.

### Attributes

DC CIGDPAE is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | NS |
| `[62]` | NSE |
| `[61]` | NSE2 |
| `[60:56]` | RES0 |
| `[55:52]` | PA[55:52] |
| `[51:0]` | PA |

#### NS, bit [63] when FEAT_RME_GDI is implemented

Together with the NSE2 and NSE field, this field specifies the target physical address space.

| NSE2 | NSE | NS | Meaning |
| --- | --- | --- | --- |
| `0b0` | `0b0` | `0b0` | Reserved. |
| `0b0` | `0b0` | `0b1` | Reserved. |
| `0b0` | `0b1` | `0b0` | Reserved. |
| `0b0` | `0b1` | `0b1` | Realm. |
| `0b1` | `0b0` | `0b0` | System Agent. |
| `0b1` | `0b0` | `0b1` | NS Protected. |
| `0b1` | `0b1` | `0b0` | Reserved. |
| `0b1` | `0b1` | `0b1` | Reserved. |

If {NSE2, NSE, NS} is reserved, then no cache entries are required to be cleaned or invalidated.

#### Otherwise

Together with the NSE field, this field specifies the target physical address space.

| NSE | NS | Meaning |
| --- | --- | --- |
| `0b0` | `0b0` | Reserved. |
| `0b0` | `0b1` | Reserved. |
| `0b1` | `0b0` | Reserved. |
| `0b1` | `0b1` | Realm. |

If {NSE, NS} is not {1, 1}, then no cache entries are required to be cleaned or invalidated.

#### NSE, bit [62]

If FEAT_RME_GDI is implemented, this field together with the NS and NSE2 fields, specifies the target physical address space.

Otherwise, this field and the NS field specify the physical address space

For a description of the values derived by evaluating NS, NSE, and NSE2 together, see DC CIGDPAE.NS.

#### NSE2, bit [61] when FEAT_RME_GDI is implemented

Together with the NS and NSE field, this field specifies the target physical address space.

For a description of the values derived by evaluating NS and NSE together, see DC CIGDPAE.NS.

#### Otherwise

Reserved, **RES0**.

#### Bits [60:56]

Reserved, **RES0**.

#### PA[55:52], bits [55:52] when FEAT_D128 is implemented

Extension to PA[51:0] if [ID_AA64MMFR0_EL1](AArch64-id_aa64mmfr0_el1.md).PARange = 0111. For more information, see PA[51:0].

#### Otherwise

Reserved, **RES0**.

#### PA, bits [51:0]

Physical address to use. No alignment restrictions apply to this PA.

## Executing DC CIGDPAE

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
DC CIGDPAE, <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b100, CRn = 0b0111, CRm = 0b1110, op2 = 0b111)`

```asl
if !(IsFeatureImplemented(FEAT_MEC) && IsFeatureImplemented(FEAT_MTE2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    if !IsCurrentSecurityState(SS_Realm) then
        Undefined();
    else
        AArch64_DC(X{64}(t), CacheType_Data_Tag, CacheOp_CleanInvalidate, CacheOpScope_PoE);
    end;
elsif PSTATE.EL == EL3 then
    AArch64_DC(X{64}(t), CacheType_Data_Tag, CacheOp_CleanInvalidate, CacheOpScope_PoE);
end;
```
