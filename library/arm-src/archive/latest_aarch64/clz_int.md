# CLZ — Count leading zeros

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/clz_int.html)

This instruction determines the number of consecutive binary zero bits, starting from the most significant bit in the source register, and places the result in the destination register.

| 31 | 30 | 29 | 28..21 | 20..16 | 15..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1 | 0 (S) | 11010110 | 00000 (opcode2) | 00010 | 0 (op) | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
CLZ <Wd>, <Wn>
```

#### 64-bit encoding (sf == 1)

```asm
CLZ <Xd>, <Xn>
```

#### Decode (all encodings)

```asl
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let datasize : integer{} = 32 << UInt(sf);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

## Operation

```asl
let operand1 : bits(datasize) = X{datasize}(n);
let result : integer = CountLeadingZeroBits(operand1);

X{datasize}(d) = result[datasize-1:0];
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
