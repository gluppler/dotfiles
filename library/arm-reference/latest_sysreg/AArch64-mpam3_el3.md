# MPAM3_EL3 — MPAM3 Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-mpam3_el3.html)

Holds information to generate MPAM labels for memory requests when executing at EL3.

### Configuration

AArch64 System register MPAM3_EL3 bit [63] is architecturally mapped to AArch64 System register [MPAM2_EL2[63]](AArch64-mpam2_el2.md) when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p0 is implemented), EL3 is implemented, and EL2 is implemented.

AArch64 System register MPAM3_EL3 bit [63] is architecturally mapped to AArch64 System register [MPAM1_EL1[63]](AArch64-mpam1_el1.md) when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p0 is implemented), EL3 is implemented, and EL1 is implemented.

This register is present only when FEAT_MPAM is implemented. Otherwise, direct accesses to MPAM3_EL3 are **UNDEFINED**.

### Attributes

MPAM3_EL3 is a 64-bit register.

## Field descriptions

### When FEAT_MPAMv2 is implemented:

| Bits | Field |
| --- | --- |
| `[63:48]` | altPMG |
| `[47:32]` | PMG |
| `[31:16]` | altPARTID |
| `[15:0]` | PARTID |

#### altPMG, bits [63:48] when MPAMIDR_EL1.HAS_ALT_ID == '1'

Alternative performance monitoring group for accesses made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PMG, bits [47:32]

Performance monitoring group for accesses made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### altPARTID, bits [31:16] when MPAMIDR_EL1.HAS_ALT_ID == '1'

Alternative Partition ID for accesses made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### PARTID, bits [15:0]

Partition ID for accesses made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[63]` | MPAMEN |
| `[62]` | TRAPLOWER |
| `[61]` | SDEFLT |
| `[60]` | FORCE_NS |
| `[59:58]` | RES0 |
| `[57]` | ALTSP_HEN |
| `[56]` | ALTSP_HFC |
| `[55]` | ALTSP_EL3 |
| `[54:53]` | RES0 |
| `[52]` | RT_ALTSP_NS |
| `[51:48]` | RES0 |
| `[47:40]` | PMG_D |
| `[39:32]` | PMG_I |
| `[31:16]` | PARTID_D |
| `[15:0]` | PARTID_I |

#### MPAMEN, bit [63]

MPAM Enable. MPAM is enabled when MPAMEN == 1. When disabled, all PARTIDs and PMGs are output as their default value in the corresponding ID space.

Values of this field are:

| MPAMEN | Meaning |
| --- | --- |
| 0b0 | The default PARTID and default PMG are output in MPAM information when executing at any ELn. |
| 0b1 | MPAM information is output based on the MPAMn_ELx register for ELn according the MPAM configuration. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Access to this field is **RW**.

#### TRAPLOWER, bit [62]

Trap direct accesses to MPAM System registers that are not **UNDEFINED** from all ELn lower than EL3.

| TRAPLOWER | Meaning |
| --- | --- |
| 0b0 | Do not force trapping of direct accesses of MPAM System registers to EL3. |
| 0b1 | Force direct accesses of MPAM System registers to trap to EL3. |

> This trap is higher priority than any of the traps controlled by MPAM _EL2 registers.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'1'`.

#### SDEFLT, bit [61] when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented) and MPAMIDR_EL1.HAS_SDEFLT == '1'

SDEFLT overrides the PARTID and PMG with the default PARTID and default PMG when executing in the Secure state.

| SDEFLT | Meaning |
| --- | --- |
| 0b0 | The PARTID and PMG are determined normally in the Secure state. |
| 0b1 | When executing in the Secure state, the PARTID is always PARTID 0, and the PMG is always PMG 0. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### FORCE_NS, bit [60] when FEAT_MPAMv0p1 is implemented and MPAMIDR_EL1.HAS_FORCE_NS == '1'

FORCE_NS forces MPAM_NS to always be 1 in the Secure state.

| FORCE_NS | Meaning |
| --- | --- |
| 0b0 | MPAM_NS is 0 when executing in the Secure state. |
| 0b1 | MPAM_NS is 1 when executing in the Secure state. |

An implementation is permitted to have this field as RAO if the implementation does not support generating MPAM_NS as 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [59:58]

Reserved, **RES0**.

#### ALTSP_HEN, bit [57] when FEAT_RME is implemented and MPAMIDR_EL1.HAS_ALTSP == '1'

Hierarchical enable for alternative PARTID space controls. Alternative PARTID space controls in [MPAM2_EL2](AArch64-mpam2_el2.md) have no effect when this field is zero.

| ALTSP_HEN | Meaning |
| --- | --- |
| 0b0 | Disable alternative PARTID space controls in [MPAM2_EL2](AArch64-mpam2_el2.md). The PARTID space for PARTIDs in [MPAM2_EL2](AArch64-mpam2_el2.md), [MPAM1_EL1](AArch64-mpam1_el1.md), and [MPAM0_EL1](AArch64-mpam0_el1.md) is selected by MPAM3_EL3.ALTSP_HFC. |
| 0b1 | Enable alternative PARTID space controls in [MPAM2_EL2](AArch64-mpam2_el2.md) to control the PARTID space used for PARTIDs in [MPAM2_EL2](AArch64-mpam2_el2.md), [MPAM1_EL1](AArch64-mpam1_el1.md), and [MPAM0_EL1](AArch64-mpam0_el1.md). |

For more information, see 'In a PE with FEAT_RME, selection of primary or alternative PARTID space'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ALTSP_HFC, bit [56] when FEAT_RME is implemented and MPAMIDR_EL1.HAS_ALTSP == '1'

Hierarchical force of alternative PARTID space controls. When MPAM3_EL3.ALTSP_HEN is 0, the PARTID space for PARTIDs in [MPAM2_EL2](AArch64-mpam2_el2.md), [MPAM1_EL1](AArch64-mpam1_el1.md), and [MPAM0_EL1](AArch64-mpam0_el1.md) is selected by the value of this bit.

| ALTSP_HFC | Meaning |
| --- | --- |
| 0b0 | When MPAM3_EL3.ALTSP_HEN is 0, the PARTID space of [MPAM2_EL2](AArch64-mpam2_el2.md).PARTID, [MPAM1_EL1](AArch64-mpam1_el1.md).PARTID and [MPAM0_EL1](AArch64-mpam0_el1.md).PARTID are the primary PARTID space for the security state. |
| 0b1 | When MPAM3_EL3.ALTSP_HEN is 0, the PARTID space of [MPAM2_EL2](AArch64-mpam2_el2.md).PARTID and [MPAM1_EL1](AArch64-mpam1_el1.md).PARTID and [MPAM0_EL1](AArch64-mpam0_el1.md).PARTID are the alternative PARTID space for the security state. |

For more information, see 'In a PE with FEAT_RME, selection of primary or alternative PARTID space'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ALTSP_EL3, bit [55] when FEAT_RME is implemented and MPAMIDR_EL1.HAS_ALTSP == '1'

Select alternative PARTID space for PARTIDs in MPAM3_EL3.

| ALTSP_EL3 | Meaning |
| --- | --- |
| 0b0 | Selects the primary PARTID space of [MPAM3_EL3](AArch64-mpam3_el3.md).PARTID_I and MPAM3_EL3.PARTID_D. |
| 0b1 | Selects the alternative PARTID space of [MPAM3_EL3](AArch64-mpam3_el3.md).PARTID_I and MPAM3_EL3.PARTID_D. |

For more information, see 'In a PE with FEAT_RME, selection of primary or alternative PARTID space'.

The reset behavior of this field is:

- On a Warm reset, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [54:53]

Reserved, **RES0**.

#### RT_ALTSP_NS, bit [52] when FEAT_RME is implemented and MPAMIDR_EL1.HAS_ALTSP == '1'

Selects whether the alternative PARTID space for the Root security state is the Secure PARTID space or the Non-secure PARTID space. [MPAM3_EL3](AArch64-mpam3_el3.md).RT_ALTSP_NS selects the alternative PARTID space for the Root Security state when [MPAM3_EL3](AArch64-mpam3_el3.md).ALTSP_EL3 == 1.

| RT_ALTSP_NS | Meaning |
| --- | --- |
| 0b0 | The alternative PARTID space in the Root security state is the Secure PARTID space. |
| 0b1 | The alternative PARTID space in the Root security state is the Non-secure PARTID space. |

This field has no effect except in the Root security state (EL3).

The reset behavior of this field is:

- On a Warm reset, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [51:48]

Reserved, **RES0**.

#### PMG_D, bits [47:40]

Performance monitoring group for data accesses.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### PMG_I, bits [39:32]

Performance monitoring group for instruction accesses.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### PARTID_D, bits [31:16]

Partition ID for data accesses, including load and store accesses, made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### PARTID_I, bits [15:0]

Partition ID for instruction accesses made from EL3.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

None of the fields in this register are permitted to be cached in a TLB.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, MPAM3_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0101, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_MPAM) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = MPAM3_EL3();
end;
```

```asm
MSR MPAM3_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b1010, CRm = 0b0101, op2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_MPAM) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().MPAM3_EL3 == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        MPAM3_EL3() = X{64}(t);
    end;
end;
```
