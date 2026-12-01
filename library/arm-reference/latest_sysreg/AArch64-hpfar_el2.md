# HPFAR_EL2 — Hypervisor IPA Fault Address Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-hpfar_el2.html)

Holds the faulting IPA for some aborts on a stage 2 translation taken to EL2 and GPC exceptions due to a fault on an access for a stage 2 translation.

### Configuration

AArch64 System register HPFAR_EL2 bits [31:0] are architecturally mapped to AArch32 System register [HPFAR[31:0]](AArch32-hpfar.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to HPFAR_EL2 are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

The HPFAR_EL2 is written for:

- A Translation fault, Access Flag fault, or Address Size fault on a stage 2 translation not on a stage 1 translation table walk.
- A Translation fault, Access Flag fault, Address Size fault, or Permission fault on stage 2 translation of an address accessed in a stage 1 translation table walk.
- If FEAT_RME is implemented, a Granule Protection Check fault in the second stage of translation.

For all other exceptions taken to EL2, this register is **UNKNOWN**.

> The address held in this register is an address accessed by the instruction fetch or data access that caused the exception that gave rise to the Instruction Abort exception or Data Abort exception. It is the lower address that gave rise to the fault that is reported. Where different faults from different addresses arise from the same instruction, such as for an instruction that loads or stores an unaligned address that crosses a page boundary, the architecture does not prioritize which fault is reported.

### Attributes

HPFAR_EL2 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | NS |
| `[62:48]` | RES0 |
| `[47:4]` | FIPA |
| `[3:0]` | RES0 |

Execution at EL1 or EL0 makes HPFAR_EL2 become **UNKNOWN**.

#### NS, bit [63] when FEAT_SEL2 is implemented

Faulting IPA address space.

| NS | Meaning |
| --- | --- |
| 0b0 | Faulting IPA is from the Secure IPA space. |
| 0b1 | Faulting IPA is from the Non-secure IPA space. |

For Data Abort exceptions or Instruction Abort exceptions taken to Non-secure EL2:

- This field is **RES0**.
- The address is from the Non-secure IPA space.

If FEAT_RME is implemented, for Data Abort exceptions or Instruction Abort exceptions taken to Realm EL2:

- This field is **RES0**.
- The address is from the Realm IPA space.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [62:48]

Reserved, **RES0**.

#### FIPA, bits [47:4]

### FIPA encoding when FEAT_D128 is implemented

| Bits | Field |
| --- | --- |
| `[43:0]` | FIPA |

#### FIPA, bits [43:0]

Bits [55:12] of the Faulting Intermediate Physical Address.

For implementations with fewer than 55 physical address bits, the corresponding upper bits in this field are **RES0**.

When FEAT_MOPS is implemented, the value presented in FIPA on a synchronous exception that set the HPFAR_EL2 from any of the Memory Copy and Memory Set instructions is within the address range of the current stage 2 translation granule, aligned to the size of the current stage 2 translation granule, of the address that generated the Data abort. In this case, bits[(n-1):0] of the value are **UNKNOWN**, where 2<sup>n</sup> is the current stage 2 translation granule size in bytes.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### FIPA encoding when FEAT_LPA is implemented and FEAT_D128 is not implemented

| Bits | Field |
| --- | --- |
| `[43:40]` | RES0 |
| `[39:0]` | FIPA |

#### Bits [43:40]

Reserved, **RES0**.

#### FIPA, bits [39:0]

Bits [51:12] of the Faulting Intermediate Physical Address.

For implementations with fewer than 52 physical address bits, the corresponding upper bits in this field are **RES0**.

When FEAT_MOPS is implemented, the value presented in FIPA on a synchronous exception that set the HPFAR_EL2 from any of the Memory Copy and Memory Set instructions is within the address range of the current stage 2 translation granule, aligned to the size of the current stage 2 translation granule, of the address that generated the Data abort. In this case, bits[(n-1):0] of the value are **UNKNOWN**, where 2<sup>n</sup> is the current stage 2 translation granule size in bytes.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### FIPA encoding when FEAT_LPA is not implemented

| Bits | Field |
| --- | --- |
| `[43:36]` | RES0 |
| `[35:0]` | FIPA |

#### Bits [43:36]

Reserved, **RES0**.

#### FIPA, bits [35:0]

Bits[47:12] Faulting Intermediate Physical Address.

For implementations with fewer than 48 physical address bits, the corresponding upper bits in this field are **RES0**.

When FEAT_MOPS is implemented, the value presented in FIPA on a synchronous exception that set the HPFAR_EL2 from any of the Memory Copy and Memory Set instructions is within the address range of the current stage 2 translation granule, aligned to the size of the current stage 2 translation granule, of the address that generated the Data abort. In this case, bits[(n-1):0] of the value are **UNKNOWN**, where 2<sup>n</sup> is the current stage 2 translation granule size in bytes.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [3:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, HPFAR_EL2
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0110, CRm = 0b0000, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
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
    X{64}(t) = HPFAR_EL2();
elsif PSTATE.EL == EL3 then
    X{64}(t) = HPFAR_EL2();
end;
```

```asm
MSR HPFAR_EL2, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b100, CRn = 0b0110, CRm = 0b0000, op2 = 0b100)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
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
    HPFAR_EL2() = X{64}(t);
elsif PSTATE.EL == EL3 then
    HPFAR_EL2() = X{64}(t);
end;
```
