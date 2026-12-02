# SYS — System instruction

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sys.html)

For more information, see *op0 == 0b01, cache maintenance, TLB maintenance, address translation, prediction restriction, BRBE, Trace Extension, Guarded Control Stack, and FEAT_RME_GPC3 instructions* for the encodings of System instructions.

This instruction is used by the aliases [APAS](apas_sys.md), [AT](at_sys.md), [BRB](brb_sys.md), [CFP](cfp_sys.md), [COSP](cosp_sys.md), [CPP](cpp_sys.md), [DC](dc_sys.md), [DVP](dvp_sys.md), [GCSPOPCX](gcspopcx_sys.md), [GCSPOPX](gcspopx_sys.md), [GCSPUSHM](gcspushm_sys.md), [GCSPUSHX](gcspushx_sys.md), [GCSSS1](gcsss1_sys.md), [GIC](gic_sys.md), [GSB](gsb_sys.md), [IC](ic_sys.md), [TLBI](tlbi_sys.md), and [TRCIT](trcit_sys.md).

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 0 (L) | 01 | op1 | CRn | CRm | op2 | Rt |

#### Encoding

```asm
SYS #<op1>, <Cn>, <Cm>, #<op2>{, <Xt>}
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

- **`<op1>`**: Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the "op1" field.
- **`<Cn>`**: Is a name 'Cn', with 'n' in the range 0 to 15, encoded in the "CRn" field.
- **`<Cm>`**: Is a name 'Cm', with 'm' in the range 0 to 15, encoded in the "CRm" field.
- **`<op2>`**: Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the "op2" field.
- **`<Xt>`**: Is the 64-bit name of the optional general-purpose source register, defaulting to '11111', encoded in the "Rt" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [APAS](apas_sys.md) | `op1 == '110' && CRn == '0111' && CRm == '0000' && op2 == '000'` |
| [AT](at_sys.md) | `CRn == '0111' && CRm IN {'100x'} && SysOp(op1, '0111', CRm, op2) == Sys_AT` |
| [BRB](brb_sys.md) | `op1 == '001' && CRn == '0111' && CRm == '0010' && SysOp('001', '0111', '0010', op2) == Sys_BRB` |
| [CFP](cfp_sys.md) | `op1 == '011' && CRn == '0111' && CRm == '0011' && op2 == '100'` |
| [COSP](cosp_sys.md) | `op1 == '011' && CRn == '0111' && CRm == '0011' && op2 == '110'` |
| [CPP](cpp_sys.md) | `op1 == '011' && CRn == '0111' && CRm == '0011' && op2 == '111'` |
| [DC](dc_sys.md) | `CRn == '0111' && SysOp(op1, '0111', CRm, op2) == Sys_DC` |
| [DVP](dvp_sys.md) | `op1 == '011' && CRn == '0111' && CRm == '0011' && op2 == '101'` |
| [GCSPOPCX](gcspopcx_sys.md) | `op1 == '000' && CRn == '0111' && CRm == '0111' && op2 == '101'` |
| [GCSPOPX](gcspopx_sys.md) | `op1 == '000' && CRn == '0111' && CRm == '0111' && op2 == '110'` |
| [GCSPUSHM](gcspushm_sys.md) | `op1 == '011' && CRn == '0111' && CRm == '0111' && op2 == '000'` |
| [GCSPUSHX](gcspushx_sys.md) | `op1 == '000' && CRn == '0111' && CRm == '0111' && op2 == '100'` |
| [GCSSS1](gcsss1_sys.md) | `op1 == '011' && CRn == '0111' && CRm == '0111' && op2 == '010'` |
| [GIC](gic_sys.md) | `CRn == '1100' && CRm IN {'0001', '0010'} && SysOp(op1, '1100', CRm, op2) == Sys_GIC` |
| [GSB](gsb_sys.md) | `op1 == '000' && CRn == '1100' && CRm == '0000' && SysOp('000', '1100', '0000', op2) == Sys_GSB` |
| [IC](ic_sys.md) | `CRn == '0111' && SysOp(op1, '0111', CRm, op2) == Sys_IC` |
| [TLBI](tlbi_sys.md) | `CRn IN {'100x'} && SysOp(op1, CRn, CRm, op2) == Sys_TLBI` |
| [TRCIT](trcit_sys.md) | `op1 == '011' && CRn == '0111' && CRm == '0010' && op2 == '111'` |

## Operation

```asl
AArch64_SysInstr(sys_op0, sys_op1, sys_crn, sys_crm, sys_op2, t);
```
