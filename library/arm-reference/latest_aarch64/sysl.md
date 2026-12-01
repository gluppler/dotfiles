# SYSL — System instruction with result

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sysl.html)

For more information, see *op0 == 0b01, cache maintenance, TLB maintenance, address translation, prediction restriction, BRBE, Trace Extension, Guarded Control Stack, and FEAT_RME_GPC3 instructions* for the encodings of System instructions.

This instruction is used by the aliases [GCSPOPM](gcspopm_sysl.md), [GCSSS2](gcsss2_sysl.md), and [GICR](gicr_sysl.md).

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 1 (L) | 01 | op1 | CRn | CRm | op2 | Rt |

#### Encoding

```asm
SYSL <Xt>, #<op1>, <Cn>, <Cm>, #<op2>
```

#### Decode

```asl
let t : integer       = UInt(Rt);
let sys_op0 : bits(2) = '01';
let sys_op1 : bits(3) = op1;
let sys_op2 : bits(3) = op2;
let sys_crn : bits(4) = CRn;
let sys_crm : bits(4) = CRm;
```

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rt" field.
- **`<op1>`**: Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the "op1" field.
- **`<Cn>`**: Is a name 'Cn', with 'n' in the range 0 to 15, encoded in the "CRn" field.
- **`<Cm>`**: Is a name 'Cm', with 'm' in the range 0 to 15, encoded in the "CRm" field.
- **`<op2>`**: Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the "op2" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [GCSPOPM](gcspopm_sysl.md) | `op1 == '011' && CRn == '0111' && CRm == '0111' && op2 == '001'` |
| [GCSSS2](gcsss2_sysl.md) | `op1 == '011' && CRn == '0111' && CRm == '0111' && op2 == '011'` |
| [GICR](gicr_sysl.md) | `op1 == '000' && CRn == '1100' && CRm == '0011' && SysLOp('000', '1100', '0011', op2) == Sysl_GICR` |

## Operation

```asl
AArch64_SysInstrWithResult(sys_op0, sys_op1, sys_crn, sys_crm, sys_op2, t);
```
