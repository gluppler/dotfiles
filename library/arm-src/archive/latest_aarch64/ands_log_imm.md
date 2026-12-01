# ANDS (immediate) — Bitwise AND (immediate), setting flags

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ands_log_imm.html)

This instruction performs a bitwise AND between a register value and an immediate value, and writes the result to the destination register. It updates the condition flags based on the result.

This instruction is used by the alias [TST (immediate)](tst_ands_log_imm.md).

| 31 | 30..29 | 28..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 11 (opc) | 100100 | N | immr | imms | Rn | Rd |

#### 32-bit encoding (sf == 0 && N == 0)

```asm
ANDS <Wd>, <Wn>, #<imm>
```

#### 64-bit encoding (sf == 1)

```asm
ANDS <Xd>, <Xn>, #<imm>
```

#### Decode (all encodings)

```asl
if sf == '0' && N != '0' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let datasize : integer{} = 32 << UInt(sf);
var imm : bits(datasize);
(imm, -) = DecodeBitMasks{datasize}(N, imms, immr, TRUE);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<imm>`**: Is the bitmask immediate. For encoding information, see *Logical (immediate)*.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [TST (immediate)](tst_ands_log_imm.md) | `Rd == '11111'` |

## Operation

```asl
let operand1 : bits(datasize) = X{datasize}(n);
let operand2 : bits(datasize) = imm;
let result : bits(datasize) = operand1 AND operand2;

X{datasize}(d) = result;
PSTATE.[N,Z,C,V] = result[datasize-1]::IsZeroBit{datasize}(result)::'00';
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
