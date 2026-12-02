# ADC — Add with carry

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/adc.html)

This instruction adds two register values and the Carry flag value, and writes the result to the destination register.

| 31 | 30 | 29 | 28..21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 (op) | 0 (S) | 11010000 | Rm | 000000 | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
ADC <Wd>, <Wn>, <Wm>
```

#### 64-bit encoding (sf == 1)

```asm
ADC <Xd>, <Xn>, <Xm>
```

#### Decode (all encodings)

```asl
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let datasize : integer{} = 32 << UInt(sf);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register, encoded in the "Rm" field.

## Operation

```asl
let operand1 : bits(datasize) = X{datasize}(n);
let operand2 : bits(datasize) = X{datasize}(m);

var result : bits(datasize);
(result, -) = AddWithCarry{datasize}(operand1, operand2, PSTATE.C);

X{datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
