# ASRV — Arithmetic shift right variable

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/asrv.html)

This instruction shifts a register value right by a variable number of bits, shifting in copies of its sign bit, and writes the result to the destination register. The value of the second source register modulo the register size in bits gives the number of bits by which the first source register is right-shifted.

This instruction is used by the alias [ASR (register)](asr_asrv.md).

| 31 | 30 | 29 | 28..21 | 20..16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 | 0 (S) | 11010110 | Rm | 0010 | 10 (op2) | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
ASRV <Wd>, <Wn>, <Wm>
```

#### 64-bit encoding (sf == 1)

```asm
ASRV <Xd>, <Xn>, <Xm>
```

#### Decode (all encodings)

```asl
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let datasize : integer{} = 32 << UInt(sf);
let shift_type : ShiftType = DecodeShift(op2);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register holding a shift amount from 0 to 31 in its bottom 5 bits, encoded in the "Rm" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register holding a shift amount from 0 to 63 in its bottom 6 bits, encoded in the "Rm" field.

## Operation

```asl
let operand2 : bits(datasize) = X{datasize}(m);

X{datasize}(d) = ShiftReg{datasize}(n, shift_type, UInt(operand2) MOD datasize);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
