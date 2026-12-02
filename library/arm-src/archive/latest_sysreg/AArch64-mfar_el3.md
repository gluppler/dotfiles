# MFAR_EL3 — Physical Fault Address Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mfar_el3.html)

Records the faulting physical address for a Granule Protection Check, synchronous External abort, or SError exception taken to EL3.

### Configuration

This register is present only when (FEAT_PFAR is implemented or FEAT_RME is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to MFAR_EL3 are **UNDEFINED**.

### Attributes

MFAR_EL3 is a 64-bit register.

## Field descriptions

### When FEAT_RME is implemented and the exception is a GPC exception:

| Bits | Field |
| --- | --- |
| `[63]` | NS |
| `[62]` | NSE |
| `[61:56]` | RES0 |
| `[55:52]` | FPA[55:52] |
| `[51:48]` | FPA[51:48] |
| `[47:12]` | FPA |
| `[11:0]` | RES0 |

#### NS, bit [63]

Together with MFAR_EL3.NSE, reports the physical address space of the access that triggered the exception.

| NSE | NS | Meaning |
| --- | --- | --- |
| `0b0` | `0b0` | When Secure state is implemented, Secure. Otherwise reserved. |
| `0b0` | `0b1` | Non-secure. |
| `0b1` | `0b0` | Root. |
| `0b1` | `0b1` | Realm. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### NSE, bit [62]

Together with MFAR_EL3.NS, reports the physical address space of the access that triggered the exception.

For a description of the values derived by evaluating NS and NSE together, see MFAR_EL3.NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [61:56]

Reserved, **RES0**.

#### FPA[55:52], bits [55:52] when FEAT_D128 is implemented

When FEAT_D128 is implemented, extension to MFAR_EL3.FPA[47:12].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FPA[51:48], bits [51:48] when FEAT_LPA is implemented

When FEAT_LPA is implemented, extension to MFAR_EL3.FPA[47:12].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FPA, bits [47:12]

Bits [47:12] of the Faulting Physical Address.

For implementations with fewer than 48 physical address bits, the corresponding upper bits in this field are **RES0**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [11:0]

Reserved, **RES0**.

### When FEAT_PFAR is implemented and the exception is a synchronous External abort or SError exception:

| Bits | Field |
| --- | --- |
| `[63]` | NS |
| `[62]` | NSE |
| `[61]` | NSE2 |
| `[60:56]` | RES0 |
| `[55:52]` | PA[55:52] |
| `[51:48]` | PA[51:48] |
| `[47:0]` | PA |

#### NS, bit [63] when FEAT_RME_GDI is implemented

Together with MFAR_EL3.NSE and MFAR_EL3.NSE2, reports the physical address space of the access that triggered the exception.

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

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_RME is implemented

Together with MFAR_EL3.NSE, reports the physical address space of the access that triggered the exception.

| NSE | NS | Meaning |
| --- | --- | --- |
| `0b0` | `0b0` | When Secure state is implemented, Secure. Otherwise reserved. |
| `0b0` | `0b1` | Non-secure. |
| `0b1` | `0b0` | Root. |
| `0b1` | `0b1` | Realm. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Non-secure. Reports the physical address space of the access that triggered the exception.

| NS | Meaning |
| --- | --- |
| 0b0 | Secure physical address space. |
| 0b1 | Non-secure physical address space. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### NSE, bit [62] when FEAT_RME is implemented

Together with MFAR_EL3.NS, reports the physical address space of the access that triggered the exception.

For a description of the values derived by evaluating NS and NSE together, see MFAR_EL3.NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NSE2, bit [61] when FEAT_RME_GDI is implemented

Together with MFAR_EL3.NS and MFAR_EL3.NSE, reports the physical address space of the access that triggered the exception.

For a description of the values derived by evaluating NS, NSE, and NSE2 together, see MFAR_EL3.NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [60:56]

Reserved, **RES0**.

#### PA[55:52], bits [55:52] when FEAT_D128 is implemented

When FEAT_D128 is implemented, extension to MFAR_EL3.PA[47:0].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PA[51:48], bits [51:48] when FEAT_LPA is implemented

When FEAT_LPA is implemented, extension to MFAR_EL3.PA[47:0].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PA, bits [47:0]

Physical Address. Bits [47:0] of the aborting physical address.

For implementations with fewer than 48 physical address bits, the corresponding upper bits in this field are **RES0**.

The recorded address can be any address within the same naturally-aligned fault granule as the faulting physical address, where the size of the fault granule is **IMPLEMENTATION DEFINED** and no larger than the larger than:

- The size of the range of values permitted to be recorded in [FAR_EL3](AArch64-far_el3.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

MFAR_EL3 is not valid and reads **UNKNOWN** if [ESR_EL3](AArch64-esr_el3.md).EC is recorded indicating an Abort or SError exception and [ESR_EL3](AArch64-esr_el3.md).PFV is recorded as 0.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MFAR_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0110, CRm = 0b0000, op2 = 0b101)`

```asl
if !((IsFeatureImplemented(FEAT_PFAR) || IsFeatureImplemented(FEAT_RME)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = MFAR_EL3();
end;
```

```asm
MSR MFAR_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0110, CRm = 0b0000, op2 = 0b101)`

```asl
if !((IsFeatureImplemented(FEAT_PFAR) || IsFeatureImplemented(FEAT_RME)) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    MFAR_EL3() = X{64}(t);
end;
```
