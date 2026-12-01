# UMSUBL — Unsigned multiply-subtract long

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/umsubl.html)

This instruction multiplies two 32-bit register values, subtracts the product from a 64-bit register value, and writes the result to the 64-bit destination register.

This instruction is used by the alias [UMNEGL](umnegl_umsubl.md).

| 31 | 30..29 | 28 | 27..25 | 24 | 23 | 22..21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 00 (op54) | 1 | 101 | 1 | 1 (U) | 01 | Rm | 1 (o0) | Ra | Rn | Rd |

#### Encoding

```asm
UMSUBL <Xd>, <Wn>, <Wm>, <Xa>
```

#### Decode

```asl
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let a : integer{} = UInt(Ra);
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register holding the multiplicand, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register holding the multiplier, encoded in the "Rm" field.
- **`<Xa>`**: Is the 64-bit name of the third general-purpose source register holding the minuend, encoded in the "Ra" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [UMNEGL](umnegl_umsubl.md) | `Ra == '11111'` |

## Operation

```asl
let operand1 : bits(32) = X{32}(n);
let operand2 : bits(32) = X{32}(m);
let operand3 : bits(64) = X{64}(a);

let result : integer = UInt(operand3) - UInt(operand1) * UInt(operand2);

X{64}(d) = result[63:0];
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
