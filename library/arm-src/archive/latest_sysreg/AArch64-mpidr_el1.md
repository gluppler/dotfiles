# MPIDR_EL1 — Multiprocessor Affinity Register

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mpidr_el1.html)

In a multiprocessor system, provides an additional PE identification mechanism.

### Configuration

AArch64 System register MPIDR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [MPIDR[31:0]](AArch32-mpidr.md).

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to MPIDR_EL1 are **UNDEFINED**.

In a uniprocessor system, Arm recommends that each Aff\<n\> field of this register returns a value of 0.

### Attributes

MPIDR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:40]` | RES0 |
| `[39:32]` | Aff3 |
| `[31]` | RES1 |
| `[30]` | U |
| `[29:25]` | RES0 |
| `[24]` | MT |
| `[23:16]` | Aff2 |
| `[15:8]` | Aff1 |
| `[7:0]` | Aff0 |

#### Bits [63:40]

Reserved, **RES0**.

#### Aff3, bits [39:32]

Affinity level 3. See the description of Aff0 for more information.

Aff3 is not supported in AArch32 state.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bit [31]

Reserved, **RES1**.

#### U, bit [30]

Indicates a Uniprocessor system, as distinct from PE 0 in a multiprocessor system.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| U | Meaning |
| --- | --- |
| 0b0 | Processor is part of a multiprocessor system. |
| 0b1 | Processor is part of a uniprocessor system. |

Access to this field is **RO**.

#### Bits [29:25]

Reserved, **RES0**.

#### MT, bit [24]

Indicates whether the lowest level of affinity consists of logical PEs that are implemented using an interdependent approach, such as multithreading. See the description of Aff0 for more information about affinity levels.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MT | Meaning |
| --- | --- |
| 0b0 | Performance of PEs with different affinity level 0 values, and the same values for affinity level 1 and higher, is largely independent. |
| 0b1 | Performance of PEs with different affinity level 0 values, and the same values for affinity level 1 and higher, is very interdependent. |

> This field does not indicate that multithreading is implemented and does not indicate that PEs with different affinity level 0 values, and the same values for affinity level 1 and higher are implemented.

Access to this field is **RO**.

#### Aff2, bits [23:16]

Affinity level 2. See the description of Aff0 for more information.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Aff1, bits [15:8]

Affinity level 1. See the description of Aff0 for more information.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Aff0, bits [7:0]

Affinity level 0. The value of the [MPIDR](AArch32-mpidr.md).{Aff2, Aff1, Aff0} or [MPIDR_EL1](AArch64-mpidr_el1.md).{Aff3, Aff2, Aff1, Aff0} set of fields of each PE must be unique within the system as a whole.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MPIDR_EL1
```

Encoding: `(op0 = 0b11, op1 = 0b000, CRn = 0b0000, CRm = 0b0000, op2 = 0b101)`

```asl
if !IsFeatureImplemented(FEAT_AA64) then
    UnimplementedIDRegister();
elsif PSTATE.EL == EL0 then
    if IsFeatureImplemented(FEAT_IDST) then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().MPIDR_EL1 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() then
        X{64}(t) = VMPIDR_EL2();
    else
        X{64}(t) = MPIDR_EL1();
    end;
elsif PSTATE.EL == EL2 then
    X{64}(t) = MPIDR_EL1();
elsif PSTATE.EL == EL3 then
    X{64}(t) = MPIDR_EL1();
end;
```
