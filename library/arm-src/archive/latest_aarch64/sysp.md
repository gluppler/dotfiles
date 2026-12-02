# SYSP — 128-bit system instruction

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sysp.html)

For more information, see *op0 == 0b01, cache maintenance, TLB maintenance, address translation, prediction restriction, BRBE, Trace Extension, Guarded Control Stack, and FEAT_RME_GPC3 instructions* for the encodings of System instructions.

This instruction is used by the alias [TLBIP](tlbip_sysp.md).

### System class (FEAT_SYSINSTR128)

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0101 | 0 (L) | 01 | op1 | CRn | CRm | op2 | Rt |

#### Encoding

```asm
SYSP #<op1>, <Cn>, <Cm>, #<op2>{, <Xt1>, <Xt2>}
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SYSINSTR128) then EndOfDecode(Decode_UNDEF); end;
if Rt[0] == '1' && Rt != '11111' then EndOfDecode(Decode_UNDEF); end;

let t : integer       = UInt(Rt);
let t2 : integer      = if t == 31 then 31 else t + 1;
let sys_op0 : bits(2) = '01';
let sys_op1 : bits(3) = op1;
let sys_op2 : bits(3) = op2;
let sys_crn : bits(4) = CRn;
let sys_crm : bits(4) = CRm;
```

## Assembler Symbols

- **`<op1>`**: Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the "op1" field.
- **`<Cn>`**: Is a name 'Cn', with 'n' in the range 0 to 15, encoded in the "CRn" field.
- **`<Cm>`**: Is a name 'Cm', with 'm' in the range 0 to 15, encoded in the "CRm" field.
- **`<op2>`**: Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the "op2" field.
- **`<Xt1>`**: Is the 64-bit name of the first optional general-purpose source register, defaulting to '11111', encoded in the "Rt" field.
- **`<Xt2>`**: Is the 64-bit name of the second optional general-purpose source register, defaulting to '11111', encoded as "Rt" +1. Defaults to '11111' if "Rt" = '11111'.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [TLBIP](tlbip_sysp.md) | `CRn IN {'100x'} && SysOp128(op1, CRn, CRm, op2) == Sys_TLBIP` |

## Operation

```asl
AArch64_SysInstr128(sys_op0, sys_op1, sys_crn, sys_crm, sys_op2, t, t2);
```
