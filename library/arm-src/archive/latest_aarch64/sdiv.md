# SDIV (quotient) — Signed divide

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sdiv.html)

This instruction divides the first signed source register value by the second signed source register value, and writes the result to the destination register. Dividing by zero writes the value zero to the destination register. The condition flags are not affected.

| 31 | 30 | 29 | 28..21 | 20..16 | 15..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 | 0 (S) | 11010110 | Rm | 00001 | 1 (o1) | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
SDIV <Wd>, <Wn>, <Wm>
```

#### 64-bit encoding (sf == 1)

```asm
SDIV <Xd>, <Xn>, <Xm>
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
let dividend : integer = SInt(operand1);
let divisor : integer = SInt(operand2);

var result : integer;
if divisor == 0 then
    result = 0;
elsif dividend < 0 == divisor < 0 then
    result = Abs(dividend) DIVRM Abs(divisor);    // same signs - positive result
else
    result = -(Abs(dividend) DIVRM Abs(divisor)); // different signs - negative result
end;

X{datasize}(d) = result[datasize-1:0];
```
