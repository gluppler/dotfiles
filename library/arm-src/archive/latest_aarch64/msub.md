# MSUB — Multiply-subtract

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/msub.html)

This instruction multiplies two register values, subtracts the product from a third register value, and writes the result to the destination register.

This instruction is used by the alias [MNEG](mneg_msub.md).

| 31 | 30..29 | 28..24 | 23..21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 00 (op54) | 11011 | 000 (op31) | Rm | 1 (o0) | Ra | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
MSUB <Wd>, <Wn>, <Wm>, <Wa>
```

#### 64-bit encoding (sf == 1)

```asm
MSUB <Xd>, <Xn>, <Xm>, <Xa>
```

#### Decode (all encodings)

```asl
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let a : integer{} = UInt(Ra);
let datasize : integer{} = 32 << UInt(sf);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register holding the multiplicand, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register holding the multiplier, encoded in the "Rm" field.
- **`<Wa>`**: Is the 32-bit name of the third general-purpose source register holding the minuend, encoded in the "Ra" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register holding the multiplicand, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register holding the multiplier, encoded in the "Rm" field.
- **`<Xa>`**: Is the 64-bit name of the third general-purpose source register holding the minuend, encoded in the "Ra" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [MNEG](mneg_msub.md) | `Ra == '11111'` |

## Operation

```asl
let operand1 : bits(datasize) = X{datasize}(n);
let operand2 : bits(datasize) = X{datasize}(m);
let operand3 : bits(datasize) = X{datasize}(a);

let result : integer = UInt(operand3) - UInt(operand1) * UInt(operand2);

X{datasize}(d) = result[datasize-1:0];
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
