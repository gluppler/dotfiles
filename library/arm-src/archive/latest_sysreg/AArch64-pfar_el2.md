# PFAR_EL2 — Physical Fault Address Register (EL2)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pfar_el2.html)

Records the faulting physical address for a synchronous External abort, or SError exception taken to EL2.

### Configuration

This register is present only when FEAT_PFAR is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PFAR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

PFAR_EL2 is a 64-bit register.

## Field descriptions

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

Together with PFAR_EL2.NSE and PFAR_EL2.NSE2, reports the physical address space of the access that triggered the exception.

| NSE2 | NSE | NS | Meaning |
| --- | --- | --- | --- |
| `0b0` | `0b0` | `0b0` | When Secure state is implemented, Secure. Otherwise reserved. |
| `0b0` | `0b0` | `0b1` | Non-secure. |
| `0b0` | `0b1` | `0b0` | Reserved. |
| `0b0` | `0b1` | `0b1` | Realm. |
| `0b1` | `0b0` | `0b0` | System Agent. |
| `0b1` | `0b0` | `0b1` | NS Protected. |
| `0b1` | `0b1` | `0b0` | Reserved. |
| `0b1` | `0b1` | `0b1` | Reserved. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_RME is implemented

Together with PFAR_EL2.NSE, reports the physical address space of the access that triggered the exception.

| NSE | NS | Meaning |
| --- | --- | --- |
| `0b0` | `0b0` | When Secure state is implemented, Secure. Otherwise reserved. |
| `0b0` | `0b1` | Non-secure. |
| `0b1` | `0b0` | Reserved. |
| `0b1` | `0b1` | Realm. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### when EL3 is implemented or FEAT_Secure is implemented

Non-secure. Reports the physical address space of the access that triggered the exception.

| NS | Meaning |
| --- | --- |
| 0b0 | Secure physical address space. |
| 0b1 | Non-secure physical address space. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NSE, bit [62] when FEAT_RME is implemented

Together with PFAR_EL2.NS, reports the physical address space of the access that triggered the exception.

For a description of the values derived by evaluating NS and NSE together, see MFAR_EL3.NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NSE2, bit [61] when FEAT_RME_GDI is implemented and FEAT_MEC is implemented

Together with PFAR_EL2.NS and PFAR_EL2.NSE, reports the physical address space of the access that triggered the exception.

For a description of the values derived by evaluating NS, NSE, and NSE2 together, see PFAR_EL2.NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [60:56]

Reserved, **RES0**.

#### PA[55:52], bits [55:52] when FEAT_D128 is implemented

When FEAT_D128 is implemented, extension to PFAR_EL2.PA[47:0].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PA[51:48], bits [51:48] when FEAT_LPA is implemented

When FEAT_LPA is implemented, extension to PFAR_EL2.PA[47:0].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PA, bits [47:0]

Physical Address. Bits [47:0] of the aborting physical address.

For implementations with fewer than 48 physical address bits, the corresponding upper bits in this field are **RES0**.

The recorded address can be any address within the same naturally-aligned fault granule as the faulting physical address, where the size of the fault granule is **IMPLEMENTATION DEFINED** and no larger than the larger than:

- The size of the range of values permitted to be recorded in [FAR_EL2](AArch64-far_el2.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

When the Effective value of [HCR_EL2](AArch64-hcr_el2.md).E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name PFAR_EL2 or PFAR_EL1 are not guaranteed to be ordered with respect to accesses using the other accessor name.

PFAR_EL2 is not valid and reads **UNKNOWN** if [ESR_EL2](AArch64-esr_el2.md).PFV is recorded as 0.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PFAR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0110, CRm = 0b0000, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_PFAR) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PFAREn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().PFAREn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PFAR_EL2();
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PFAR_EL2();
end;
```

```asm
MSR PFAR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0110, CRm = 0b0000, op2 = 0b101)`

```asl
if !(IsFeatureImplemented(FEAT_PFAR) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PFAREn == '0' then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EffectiveHCR_EL2_NVx() IN {'xx1'} then
        AArch64_SystemAccessTrap(EL2, 0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && SCR_EL3().PFAREn == '0' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PFAR_EL2() = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PFAR_EL2() = X{64}(t);
end;
```
