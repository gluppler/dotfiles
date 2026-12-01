# HSCTLR — Hyp System Control Register

[Archive index](../README.md) · [AArch32 system registers](AArch32-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch32-hsctlr.html)

Provides top-level control of the system operation in Hyp mode.

### Configuration

AArch32 System register HSCTLR bits [31:0] are architecturally mapped to AArch64 System register [SCTLR_EL2[31:0]](AArch64-sctlr_el2.md).

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to HSCTLR are **UNDEFINED**.

If EL2 is not implemented, this register is **RES0** from EL3.

### Attributes

HSCTLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | DSSBS |
| `[30]` | TE |
| `[29:28]` | RES1 |
| `[27:26]` | RES0 |
| `[25]` | EE |
| `[24]` | RES0 |
| `[23:22]` | RES1 |
| `[21:20]` | RES0 |
| `[19]` | WXN |
| `[18]` | RES1 |
| `[17]` | RES0 |
| `[16]` | RES1 |
| `[15:13]` | RES0 |
| `[12]` | I |
| `[11]` | RES1 |
| `[10:9]` | RES0 |
| `[8]` | SED |
| `[7]` | ITD |
| `[6]` | RES0 |
| `[5]` | CP15BEN |
| `[4]` | LSMAOE |
| `[3]` | nTLSMD |
| `[2]` | C |
| `[1]` | A |
| `[0]` | M |

#### DSSBS, bit [31] when FEAT_SSBS is implemented

Default PSTATE.SSBS value on Exception Entry. The defined values are:

| DSSBS | Meaning |
| --- | --- |
| 0b0 | PSTATE.SSBS is set to 0 on an exception to Hyp mode. |
| 0b1 | PSTATE.SSBS is set to 1 on an exception to Hyp mode. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Otherwise

Reserved, **RES0**.

#### TE, bit [30]

T32 Exception Enable. This bit controls whether exceptions to EL2 are taken to A32 or T32 state:

| TE | Meaning |
| --- | --- |
| 0b0 | Exceptions, including reset, taken to A32 state. |
| 0b1 | Exceptions, including reset, taken to T32 state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Bits [29:28]

Reserved, **RES1**.

#### Bits [27:26]

Reserved, **RES0**.

#### EE, bit [25] when FEAT_MixedEnd is implemented

The value of the PSTATE.E bit on entry to Hyp mode, the endianness of stage 1 translation table walks in the EL2 translation regime, and the endianness of stage 2 translation table walks in the PL1&0 translation regime.

| EE | Meaning |
| --- | --- |
| 0b0 | Little-endian. PSTATE.E is cleared to 0 on entry to Hyp mode. Stage 1 translation table walks in the EL2 translation regime, and stage 2 translation table walks in the PL1&0 translation regime are little-endian. |
| 0b1 | Big-endian. PSTATE.E is set to 1 on entry to Hyp mode. Stage 1 translation table walks in the EL2 translation regime, and stage 2 translation table walks in the PL1&0 translation regime are big-endian. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an **IMPLEMENTATION DEFINED** value.

#### when FEAT_BigEnd is implemented

Explicit data accesses at EL1, and stage 1 translation table walks in the EL1&0 translation regime are big-endian.

Reserved, **RES1**.

#### Otherwise

Explicit data accesses at EL1, and stage 1 translation table walks in the EL1&0 translation regime are little-endian.

Reserved, **RES0**.

#### Bit [24]

Reserved, **RES0**.

#### Bits [23:22]

Reserved, **RES1**.

#### Bits [21:20]

Reserved, **RES0**.

#### WXN, bit [19]

Write permission implies XN (Execute-never). For the EL2 translation regime, this bit can force all memory regions that are writable to be treated as XN.

| WXN | Meaning |
| --- | --- |
| 0b0 | This control has no effect on memory access permissions. |
| 0b1 | Any region that is writable in the EL2 translation regime is forced to XN for accesses from software executing at EL2. |

This bit applies only when HSCTLR.M bit is set.

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bit [18]

Reserved, **RES1**.

#### Bit [17]

Reserved, **RES0**.

#### Bit [16]

Reserved, **RES1**.

#### Bits [15:13]

Reserved, **RES0**.

#### I, bit [12]

Instruction access Cacheability control, for accesses at EL2:

| I | Meaning |
| --- | --- |
| 0b0 | All instruction access to Normal memory from EL2 are Non-cacheable for all levels of instruction and unified cache.<br>If the value of HSCTLR.M is 0, instruction accesses from stage 1 of the EL2 translation regime are to Normal, Outer Shareable, Inner Non-cacheable, Outer Non-cacheable memory. |
| 0b1 | All instruction access to Normal memory from EL2 can be cached at all levels of instruction and unified cache.<br>If the value of HSCTLR.M is 0, instruction accesses from stage 1 of the EL2 translation regime are to Normal, Outer Shareable, Inner Write-Through, Outer Write-Through memory. |

This bit has no effect on the PL1&0 translation regime.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Bit [11]

Reserved, **RES1**.

#### Bits [10:9]

Reserved, **RES0**.

#### SED, bit [8]

SETEND instruction disable. Disables SETEND instructions at EL2.

| SED | Meaning |
| --- | --- |
| 0b0 | SETEND instruction execution is enabled at EL2. |
| 0b1 | SETEND instructions are **UNDEFINED** at EL2. |

If the implementation does not support mixed-endian operation at EL2, this bit is **RES1**.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### ITD, bit [7]

IT Disable. Disables some uses of IT instructions at EL2.

| ITD | Meaning |
| --- | --- |
| 0b0 | All IT instruction functionality is enabled at EL2. |
| 0b1 | Any attempt at EL2 to execute any of the following is **UNDEFINED**:<br>• All encodings of the IT instruction with hw1[3:0]!=1000.<br>• All encodings of the subsequent instruction with the following values for hw1: `0b11xxxxxxxxxxxxxx`: All 32-bit instructions, and the 16-bit instructions B, UDF, SVC, LDM, and STM. `0b1011xxxxxxxxxxxx`: All instructions in 'Miscellaneous 16-bit instructions'. `0b10100xxxxxxxxxxx`: ADD Rd, PC, #imm `0b01001xxxxxxxxxxx`: LDR Rd, [PC, #imm] `0b0100x1xxx1111xxx`: ADD Rdn, PC; CMP Rn, PC; MOV Rd, PC; BX PC; BLX PC. `0b010001xx1xxxx111`: ADD PC, Rm; CMP PC, Rm; MOV PC, Rm. This pattern also covers unpredictable cases with BLX Rn.<br>These instructions are always **UNDEFINED**, regardless of whether they would pass or fail the condition code check that applies to them as a result of being in an IT block.<br>It is **IMPLEMENTATION DEFINED** whether the IT instruction is treated as:<br>• A 16-bit instruction, that can only be followed by another 16-bit instruction.<br>• The first half of a 32-bit instruction.<br>This means that, for the situations that are **UNDEFINED**, either the second 16-bit instruction or the 32-bit instruction is **UNDEFINED**.<br>An implementation might vary dynamically as to whether IT is treated as a 16-bit instruction or the first half of a 32-bit instruction. |

If an instruction in an active IT block that would be disabled by this field sets this field to 1, then behavior is **CONSTRAINED UNPREDICTABLE**. For more information, see 'Changes to an ITD control by an instruction in an IT block'.

ITD is optional, but if it is implemented in the HSCTLR, then it must also be implemented in the [SCTLR_EL1](AArch64-sctlr_el1.md), [SCTLR_EL2](AArch64-sctlr_el2.md), and [SCTLR](AArch32-sctlr.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

When an implementation does not implement ITD, access to this field is **RAZ/WI**.

#### Bit [6]

Reserved, **RES0**.

#### CP15BEN, bit [5]

System instruction memory barrier enable. Enables accesses to the DMB, DSB, and ISB System instructions in the (coproc==`0b1111`) encoding space from EL2:

| CP15BEN | Meaning |
| --- | --- |
| 0b0 | EL2 execution of the [CP15DMB](AArch32-cp15dmb.md), [CP15DSB](AArch32-cp15dsb.md), and [CP15ISB](AArch32-cp15isb.md) instructions is **UNDEFINED**. |
| 0b1 | EL2 execution of the [CP15DMB](AArch32-cp15dmb.md), [CP15DSB](AArch32-cp15dsb.md), and [CP15ISB](AArch32-cp15isb.md) instructions is enabled. |

CP15BEN is optional, but if it is implemented in the HSCTLR, then it must also be implemented in the [SCTLR_EL1](AArch64-sctlr_el1.md), [SCTLR_EL2](AArch64-sctlr_el2.md), and [SCTLR](AArch32-sctlr.md).

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

When an implementation does not implement CP15BEN, access to this field is **RAO/WI**.

#### LSMAOE, bit [4] when FEAT_LSMAOC is implemented

Load Multiple and Store Multiple Atomicity and Ordering Enable.

| LSMAOE | Meaning |
| --- | --- |
| 0b0 | For all memory accesses at EL2, T32 and A32 Load Multiple and Store Multiple can have an interrupt taken during the sequence memory accesses, and the memory accesses are not required to be ordered. |
| 0b1 | The ordering and interrupt behavior of T32 and A32 Load Multiple and Store Multiple at EL2 is as defined for Armv8.0. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'1'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES1**.

#### nTLSMD, bit [3] when FEAT_LSMAOC is implemented

No Trap Load Multiple and Store Multiple to Device-nGRE/Device-nGnRE/Device-nGnRnE memory.

| nTLSMD | Meaning |
| --- | --- |
| 0b0 | All memory accesses by T32 and A32 Load Multiple and Store Multiple at EL2 that are marked at stage 1 as Device-nGRE/Device-nGnRE/Device-nGnRnE memory are trapped and generate a stage 1 Alignment fault. |
| 0b1 | All memory accesses by T32 and A32 Load Multiple and Store Multiple at EL2 that are marked at stage 1 as Device-nGRE/Device-nGnRE/Device-nGnRnE memory are not trapped. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'1'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES1**.

#### C, bit [2]

Cacheability control, for data accesses at EL2:

| C | Meaning |
| --- | --- |
| 0b0 | All data access to Normal memory from EL2, and all accesses to the EL2 translation tables, are Non-cacheable for all levels of data and unified cache. |
| 0b1 | All data access to Normal memory from EL2, and all accesses to the EL2 translation tables, can be cached at all levels of data and unified cache. |

This bit has no effect on the PL1&0 translation regime.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### A, bit [1]

Alignment check enable. This is the enable bit for Alignment fault checking at EL2:

| A | Meaning |
| --- | --- |
| 0b0 | Alignment fault checking disabled when executing at EL2.<br>Instructions that load or store one or more registers, other than load/store exclusive and load-acquire/store-release, do not check that the address being accessed is aligned to the size of the data element or data elements being accessed. |
| 0b1 | Alignment fault checking enabled when executing at EL2.<br>All instructions that load or store one or more registers have an alignment check that the address being accessed is aligned to the size of the data element or data elements being accessed. If this check fails it causes an Alignment fault, which is taken as a Data Abort exception. |

Load/store exclusive and load-acquire/store-release instructions have an alignment check regardless of the value of the A bit.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### M, bit [0]

MMU enable for EL2 stage 1 address translation. Possible values of this bit are:

| M | Meaning |
| --- | --- |
| 0b0 | EL2 stage 1 address translation disabled.<br>See the HSCTLR.I field for the behavior of instruction accesses to Normal memory. |
| 0b1 | EL2 stage 1 address translation enabled. |

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL2, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0001, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    R(t) = HSCTLR();
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        R(t) = HSCTLR();
    end;
end;
```

```asm
MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}
```

Encoding: `(coproc = 0b1111, opc1 = 0b100, CRn = 0b0001, CRm = 0b0000, opc2 = 0b000)`

```asl
if !IsFeatureImplemented(FEAT_AA32EL2) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T1 == '1' then
        AArch64_AArch32SystemAccessTrap(EL2, 0x03);
    elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T1 == '1' then
        AArch32_TakeHypTrapException(0x03);
    else
        Undefined();
    end;
elsif PSTATE.EL == EL2 then
    HSCTLR() = R(t);
elsif PSTATE.EL == EL3 then
    if SCR().NS == '0' then
        Undefined();
    else
        HSCTLR() = R(t);
    end;
end;
```
