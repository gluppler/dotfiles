# UMULH — Unsigned multiply high

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/umulh.html)

This instruction multiplies two 64-bit register values, and writes bits[127:64] of the 128-bit result to the 64-bit destination register.

| 31 | 30..29 | 28 | 27..25 | 24 | 23 | 22..21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 00 (op54) | 1 | 101 | 1 | 1 (U) | 10 | Rm | 0 (o0) | (1)(1)(1)(1)(1) (Ra) | Rn | Rd |

#### Encoding

```asm
UMULH <Xd>, <Xn>, <Xm>
```

#### Decode

```asl
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register holding the multiplicand, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register holding the multiplier, encoded in the "Rm" field.

## Operation

```asl
let operand1 : bits(64) = X{64}(n);
let operand2 : bits(64) = X{64}(m);

let result : integer = UInt(operand1) * UInt(operand2);

X{64}(d) = result[127:64];
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
