# DC CIGDPAPA — Clean and Invalidate of Data and Allocation Tags by PA to PoPA

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-dc-cigdpapa.html)

Clean and Invalidate data and Allocation Tags in data cache by physical address to the Point of Physical Aliasing.

> This instruction cleans and invalidates all copies of the Location specified in the Xt argument, irrespective of any MECID associated with the Location. Memory accesses resulting from the Clean operation use the MECID associated with the cache entry.

### Configuration

This instruction is present only when FEAT_RME is implemented, FEAT_MTE2 is implemented, and FEAT_AA64 is implemented. Otherwise, direct accesses to DC CIGDPAPA are **UNDEFINED**.

### Attributes

DC CIGDPAPA is a 64-bit System instruction.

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
| `0b0` | `0b0` | `0b0` | When Secure state is implemented, Secure. Otherwise reserved. |
| `0b0` | `0b0` | `0b1` | Non-secure. |
| `0b0` | `0b1` | `0b0` | Root. |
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
| `0b0` | `0b0` | When Secure state is implemented, Secure. Otherwise reserved. |
| `0b0` | `0b1` | Non-secure. |
| `0b1` | `0b0` | Root. |
| `0b1` | `0b1` | Realm. |

If FEAT_SEL2 is not implemented, and {NSE, NS} == {0, 0}, then no cache entries are required to be cleaned or invalidated

#### NSE, bit [62]

If FEAT_RME_GDI is implemented, this field together with the NS and NSE2 fields, specifies the target physical address space.

Otherwise, this field and the NS field specify the physical address space

For a description of the values derived by evaluating NS, NSE, and NSE2 together, see DC CIGDPAPA.NS.

#### NSE2, bit [61] when FEAT_RME_GDI is implemented

Together with the NS and NSE field, this field specifies the target physical address space.

For a description of the values derived by evaluating NS and NSE together, see DC CIGDPAPA.NS.

#### Otherwise

Reserved, **RES0**.

#### Bits [60:56]

Reserved, **RES0**.

#### PA[55:52], bits [55:52] when FEAT_D128 is implemented

Extension to PA[51:0] if [ID_AA64MMFR0_EL1](AArch64-id_aa64mmfr0_el1.md).PARange = 0111. For more information see PA[51:0].

#### Otherwise

Reserved, **RES0**.

#### PA, bits [51:0]

Physical address to use. No alignment restrictions apply to this PA.

## Executing DC CIGDPAPA

- This instruction is not subject to any translation, permission checks, or granule protection checks.
- This instruction affects all caches in the Outer Shareable shareability domain.
- This instruction has the same ordering, observability, and completion behavior as VA-based cache maintenance instructions issued to the Outer Shareable shareability domain.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
DC CIGDPAPA, <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b110, CRn = 0b0111, CRm = 0b1110, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_RME) && IsFeatureImplemented(FEAT_MTE2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    AArch64_DC(X{64}(t), CacheType_Data_Tag, CacheOp_CleanInvalidate, CacheOpScope_PoPA);
end;
```
