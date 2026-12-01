# ABS — Absolute value

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/abs.html)

This instruction calculates the absolute value of the signed integer value in the source register, and writes the result to the destination register. If the value in the source register is the most negative value, the result is the same as the value in the source register.

### Integer class (FEAT_CSSC)

| 31 | 30 | 29 | 28..21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1 | 0 (S) | 11010110 | 00000 (opcode2) | 001000 (opcode) | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
ABS <Wd>, <Wn>
```

#### 64-bit encoding (sf == 1)

```asm
ABS <Xd>, <Xn>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_CSSC) then EndOfDecode(Decode_UNDEF); end;
let datasize : integer{} = 32 << UInt(sf);
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

## Operation

```asl
let operand1 : bits(datasize) = X{datasize}(n);
let result : integer = Abs(SInt(operand1));

X{datasize}(d) = result[datasize-1:0];
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
