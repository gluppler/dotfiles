# EXTR — Extract register

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/extr.html)

This instruction extracts a register from a pair of registers.

This instruction is used by the alias [ROR (immediate)](ror_extr.md).

| 31 | 30..29 | 28..23 | 22 | 21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 00 (op21) | 100111 | N | 0 (o0) | Rm | imms | Rn | Rd |

#### 32-bit encoding (sf == 0 && N == 0 && imms == 0xxxxx)

```asm
EXTR <Wd>, <Wn>, <Wm>, #<lsb>
```

#### 64-bit encoding (sf == 1 && N == 1)

```asm
EXTR <Xd>, <Xn>, <Xm>, #<lsb>
```

#### Decode (all encodings)

```asl
if N != sf then EndOfDecode(Decode_UNDEF); end;
if sf == '0' && imms[5] == '1' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let datasize : integer{} = 32 << UInt(sf);
let lsb : integer{} = UInt(imms);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<lsb>`**: For the "32-bit" variant: is the least significant bit position from which to extract, in the range 0 to 31, encoded in the "imms" field.
- **`<lsb>`**: For the "64-bit" variant: is the least significant bit position from which to extract, in the range 0 to 63, encoded in the "imms" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register, encoded in the "Rm" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [ROR (immediate)](ror_extr.md) | `Rn == Rm` |

## Operation

```asl
var result : bits(datasize);
let operand1 : bits(datasize) = X{datasize}(n);
let operand2 : bits(datasize) = X{datasize}(m);
let concat : bits(2*datasize) = operand1::operand2;

result = concat[(lsb+datasize)-1:lsb];

X{datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
