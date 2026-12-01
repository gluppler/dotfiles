# SCTLR2_EL3 — System Control Register (EL3)

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-sctlr2_el3.html)

Provides top-level control of the system, including its memory system, at EL3.

### Configuration

This register is present only when FEAT_SCTLR2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to SCTLR2_EL3 are **UNDEFINED**.

### Attributes

SCTLR2_EL3 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:25]` | RES0 |
| `[24]` | BTD |
| `[23:12]` | RES0 |
| `[11]` | CPTM |
| `[10]` | RES0 |
| `[9]` | CPTA |
| `[8]` | RES0 |
| `[7]` | EnPACM |
| `[6:5]` | RES0 |
| `[4]` | EnANERR |
| `[3]` | EnADERR |
| `[2]` | RES0 |
| `[1]` | EMEC |
| `[0]` | RES0 |

#### Bits [63:25]

Reserved, **RES0**.

#### BTD, bit [24] when FEAT_PAuth_EnhCtl is implemented

Controls the implicit BTI behavior of the following instructions at EL3:

- `PACIASP` and `PACIBSP`

| BTD | Meaning |
| --- | --- |
| 0b0 | The implicit BTI behavior of the instructions is unaffected. |
| 0b1 | When the instructions are executed, they have no implicit BTI behavior. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bits [23:12]

Reserved, **RES0**.

#### CPTM, bit [11] when FEAT_CPA2 is implemented

This field controls Checked Pointer Arithmetic for Multiplication at EL3.

| CPTM | Meaning |
| --- | --- |
| 0b0 | Pointer Arithmetic for Multiplication is not checked. |
| 0b1 | Pointer Arithmetic for Multiplication is checked. |

If the Effective value of [SCTLR2_EL3](AArch64-sctlr2_el3.md).CPTA is 0, then the Effective value of this field is 0.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bit [10]

Reserved, **RES0**.

#### CPTA, bit [9] when FEAT_CPA2 is implemented

This field controls Checked Pointer Arithmetic for Addition at EL3.

| CPTA | Meaning |
| --- | --- |
| 0b0 | Pointer Arithmetic for Addition is not checked. |
| 0b1 | Pointer Arithmetic for Addition is checked. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bit [8]

Reserved, **RES0**.

#### EnPACM, bit [7] when FEAT_PAuth_LR is implemented

PACM Enable at EL3. Controls the effect of a PACM instruction at EL3.

| EnPACM | Meaning |
| --- | --- |
| 0b0 | The effects of PACM are disabled at EL3. |
| 0b1 | A PACM instruction at EL3 causes PSTATE.PACM to be set to 1. |

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bits [6:5]

Reserved, **RES0**.

#### EnANERR, bit [4] when FEAT_ANERR is implemented

Enable Asynchronous Normal Read Error.

| EnANERR | Meaning |
| --- | --- |
| 0b0 | External aborts on Normal memory reads generate synchronous Data Abort exceptions in the EL3 translation regime. |
| 0b1 | External aborts on Normal memory reads generate synchronous Data Abort or asynchronous SError exceptions in the EL3 translation regime. |

Implementation-specific exceptions to applications of this field are described in 'Taking error exceptions'.

Setting this field to 0 does not guarantee that the PE is able to take a synchronous Data Abort exception for an External abort on a Normal memory read in every case. There might be implementation-specific circumstances when an error on a load cannot be taken synchronously. These circumstances should be rare enough that treating such occurrences as fatal does not cause a significant increase in failure rate.

If FEAT_SVE is implemented, SCTLR2_EL3.EnANERR is 0, and the access generating the External abort is due to any Active element of an SVE Non-fault vector load instruction or an Active element that is not the First active element of an SVE First-fault vector load instruction, then no exception is generated and the External abort is reported in the FFR.

Setting this field to 0 might have a performance impact for Normal memory reads.

This field is ignored by the PE and treated as one when all of the following are true:

- FEAT_ADERR is implemented.
- [ID_AA64MMFR3_EL1](AArch64-id_aa64mmfr3_el1.md).ANERR reads as `0b0010`.
- SCTLR2_EL3.EnADERR is 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Otherwise

Reserved, **RES0**.

#### EnADERR, bit [3] when FEAT_ADERR is implemented

Enable Asynchronous Device Read Error.

| EnADERR | Meaning |
| --- | --- |
| 0b0 | External aborts on Device memory reads generate synchronous Data Abort exceptions in the EL3 translation regime. |
| 0b1 | External aborts on Device memory reads generate synchronous Data Abort or asynchronous SError exceptions in the EL3 translation regime. |

Implementation-specific exceptions to applications of this field are described in 'Taking error exceptions'.

Setting this field to 0 does not guarantee that the PE is able to take a synchronous Data Abort exception for an External abort on a Device memory read in every case. There might be implementation-specific circumstances when an error on a load cannot be taken synchronously. These circumstances should be rare enough that treating such occurrences as fatal does not cause a significant increase in failure rate.

If FEAT_SVE is implemented, SCTLR2_EL3.EnADERR is 0, and the access generating the External abort is due to any Active element of an SVE Non-fault vector load instruction or an Active element that is not the First active element of an SVE First-fault vector load instruction, then no exception is generated and the External abort is reported in the FFR.

Setting this field to 0 might have a performance impact for Device memory reads.

This field is ignored by the PE and treated as one when all of the following are true:

- FEAT_ANERR is implemented.
- [ID_AA64MMFR3_EL1](AArch64-id_aa64mmfr3_el1.md).ADERR reads as `0b0010`.
- SCTLR2_EL3.EnANERR is 1.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [2]

Reserved, **RES0**.

#### EMEC, bit [1] when FEAT_MEC is implemented

Enables MEC. When enabled, memory accesses to the Realm physical address space are associated with [MECID_RL_A_EL3](AArch64-mecid_rl_a_el3.md).

| EMEC | Meaning |
| --- | --- |
| 0b0 | MEC is not enabled for the Realm physical address space. |
| 0b1 | MEC is enabled for the Realm physical address space. |

This bit is permitted to be cached in a TLB.

The reset behavior of this field is:

- On a Warm reset, when the highest implemented Exception level is EL3, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bit [0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, SCTLR2_EL3
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0000, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SCTLR2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    X{64}(t) = SCTLR2_EL3();
end;
```

```asm
MSR SCTLR2_EL3, <Xt>
```

Encoding: `(op0 = 0b11, op1 = 0b110, CRn = 0b0001, CRm = 0b0000, op2 = 0b011)`

```asl
if !(IsFeatureImplemented(FEAT_SCTLR2) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif PSTATE.EL == EL0 then
    Undefined();
elsif PSTATE.EL == EL1 then
    Undefined();
elsif PSTATE.EL == EL2 then
    Undefined();
elsif PSTATE.EL == EL3 then
    if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().SCTLR2_EL3 == '1' then
        AArch64_SystemAccessTrap(EL3, 0x18);
    else
        SCTLR2_EL3() = X{64}(t);
    end;
end;
```
