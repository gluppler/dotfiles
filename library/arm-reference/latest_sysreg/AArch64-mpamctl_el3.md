# MPAMCTL_EL3 — MPAM Control Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mpamctl_el3.html)

Controls the generation of MPAM information for memory requests when executing at EL3 and at lower ELs.

### Configuration

AArch64 System register MPAMCTL_EL3 bit [63] is architecturally mapped to AArch64 System register [MPAMCTL_EL2[63]](AArch64-mpamctl_el2.md) when EL3 is implemented and EL2 is implemented.

AArch64 System register MPAMCTL_EL3 bit [63] is architecturally mapped to AArch64 System register [MPAMCTL_EL1[63]](AArch64-mpamctl_el1.md) when EL3 is implemented and EL1 is implemented.

This register is present only when FEAT_MPAMv2 is implemented. Otherwise, direct accesses to MPAMCTL_EL3 are **UNDEFINED**.

### Attributes

MPAMCTL_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | MPAMEN |
| `[62]` | nTRAPLOWER |
| `[61:53]` | RES0 |
| `[52]` | EN_ALT_IPMG |
| `[51]` | EN_ALT_IPARTID |
| `[50:32]` | RES0 |
| `[31:0]` | RES0 |

#### MPAMEN, bit [63]

MPAM Enable. MPAM is enabled when MPAMEN == 1. When disabled, all PARTIDs and PMGs are output as their default value in the corresponding ID space.

| MPAMEN | Meaning |
| --- | --- |
| 0b0 | The default PARTID and default PMG are output in MPAM information when executing at any ELn. |
| 0b1 | MPAM information is output based on the MPAMn_ELx register for ELn according the MPAM configuration. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### nTRAPLOWER, bit [62]

Trap direct accesses to MPAM System registers that are not **UNDEFINED** from all ELn lower than EL3.

| nTRAPLOWER | Meaning |
| --- | --- |
| 0b0 | Force direct accesses of MPAM System registers to trap to EL3. |
| 0b1 | Do not force trapping of direct accesses of MPAM System registers to EL3. |

> This trap is higher priority than any of the traps controlled by MPAM _EL2 registers.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Bits [61:53]

Reserved, **RES0**.

#### EN_ALT_IPMG, bit [52] when MPAMIDR_EL1.HAS_INSTR_ALT_ID == '1'

Enables use of the alternative PMG configured in [MPAM3_EL3](AArch64-mpam3_el3.md).altPMG for instruction fetch accesses originating at EL3.

| EN_ALT_IPMG | Meaning |
| --- | --- |
| 0b0 | The alternative PMG configured in [MPAM3_EL3](AArch64-mpam3_el3.md).altPMG is not used for generating MPAM information for instruction fetch accesses. |
| 0b1 | The alternative PMG configured in [MPAM3_EL3](AArch64-mpam3_el3.md).altPMG is used for generating MPAM information for instruction fetch accesses. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### EN_ALT_IPARTID, bit [51] when MPAMIDR_EL1.HAS_INSTR_ALT_ID == '1'

Enables use of the alternative PARTID configured in [MPAM3_EL3](AArch64-mpam3_el3.md).altPARTID for instruction fetch accesses originating at EL3.

| EN_ALT_IPARTID | Meaning |
| --- | --- |
| 0b0 | The alternative PARTID configured in [MPAM3_EL3](AArch64-mpam3_el3.md).altPARTID is not used for generating MPAM information for instruction fetch accesses. |
| 0b1 | The alternative PARTID configured in [MPAM3_EL3](AArch64-mpam3_el3.md).altPARTID is used for generating MPAM information for instruction fetch accesses. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [50:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MPAMCTL_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0101, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_MPAMv2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = MPAMCTL_EL3();
end;
```

```asm
MSR MPAMCTL_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0101, op2 = 0b010)`

```asl
if !IsFeatureImplemented(FEAT_MPAMv2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    MPAMCTL_EL3() = X{64}(t);
end;
```
