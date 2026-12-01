# ORR (immediate) — Bitwise OR (immediate)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/orr_log_imm.html)

This instruction performs a bitwise (inclusive) OR between a register value and an immediate value, and writes the result to the destination register.

This instruction is used by the alias [MOV (bitmask immediate)](mov_orr_log_imm.md).

| 31 | 30..29 | 28..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 01 (opc) | 100100 | N | immr | imms | Rn | Rd |

#### 32-bit encoding (sf == 0 && N == 0)

```asm
ORR <Wd|WSP>, <Wn>, #<imm>
```

#### 64-bit encoding (sf == 1)

```asm
ORR <Xd|SP>, <Xn>, #<imm>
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

- **`<Wd|WSP>`**: Is the 32-bit name of the destination general-purpose register or stack pointer, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<imm>`**: Is the bitmask immediate. For encoding information, see *Logical (immediate)*.
- **`<Xd|SP>`**: Is the 64-bit name of the destination general-purpose register or stack pointer, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [MOV (bitmask immediate)](mov_orr_log_imm.md) | `Rn == '11111' && !MoveWidePreferred(sf, N, imms, immr)` |

## Operation

```asl
let operand1 : bits(datasize) = X{datasize}(n);
let operand2 : bits(datasize) = imm;
let result : bits(datasize) = operand1 OR operand2;

if d == 31 then
    SP{64}() = ZeroExtend{64}(result);
else
    X{datasize}(d) = result;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
