# RBIT — Reverse bits

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/rbit_int.html)

This instruction reverses the bit order in a register.

| 31 | 30 | 29 | 28..21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1 | 0 (S) | 11010110 | 00000 (opcode2) | 000000 (opcode) | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
RBIT <Wd>, <Wn>
```

#### 64-bit encoding (sf == 1)

```asm
RBIT <Xd>, <Xn>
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
let operand : bits(datasize) = X{datasize}(n);
var result : bits(datasize);

for i = 0 to datasize-1 do
    result[(datasize-1)-i] = operand[i];
end;

X{datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
