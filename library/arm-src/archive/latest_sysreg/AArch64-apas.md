# APAS — Associate PA space

[Archive index](../README.md) · [AArch64 system instructions](AArch64-sysindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-apas.html)

Associate a location with a specified PA space, for locations that are protected by a memory-side PAS filter.

### Configuration

This instruction is present only when FEAT_RME_GPC3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to APAS are **UNDEFINED**.

### Attributes

APAS is a 64-bit System instruction.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | NS |
| `[62]` | NSE |
| `[61:56]` | RES0 |
| `[55:6]` | PA |
| `[5:3]` | RES0 |
| `[2:0]` | TargetAttributes |

#### NS, bit [63]

Together with the NSE field, selects the target physical address space.

| NSE | NS | Meaning |
| --- | --- | --- |
| `0b0` | `0b0` | When Secure state is implemented, Secure. Otherwise reserved. |
| `0b0` | `0b1` | Non-secure. |
| `0b1` | `0b0` | Root. |
| `0b1` | `0b1` | Realm. |

#### NSE, bit [62]

Together with the NS field, selects the target physical address space.

For a description of the values derived by evaluating NS and NSE together, see APAS.NS.

#### Bits [61:56]

Reserved, **RES0**.

#### PA, bits [55:6]

Bits [55:6] of the Physical Address.

Bits of Xt corresponding to physical address bits above the implemented physical address size indicated in [ID_AA64MMFR0_EL1](AArch64-id_aa64mmfr0_el1.md).PARange are **RES0**. For example, if 44 bits of PA space are implemented, then Xt[55:44] are **RES0**.

#### Bits [5:3]

Reserved, **RES0**.

#### TargetAttributes, bits [2:0]

The Target Attributes field is encoded as follows:

| TargetAttributes | Meaning |
| --- | --- |
| 0b000 | Default behavior applies. |
| 0b001..0b111 | **IMPLEMENTATION DEFINED**. |

## Executing APAS

This instruction is not subject to any translation, permission checks, or granule protection checks.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

```asm
APAS <Xt>
```

Encoding: `(op0 = 0b01, op1 = 0b110, CRn = 0b0111, CRm = 0b0000, op2 = 0b000)`

```asl
if !(IsFeatureImplemented(FEAT_RME_GPC3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    AArch64_APAS(X{64}(t));
end;
```
