# UMAX (immediate) — Unsigned maximum (immediate)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/umax_imm.html)

This instruction determines the unsigned maximum of the source register value and immediate, and writes the result to the destination register.

### Integer class (FEAT_CSSC)

| 31 | 30 | 29 | 28..22 | 21..18 | 17..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 (op) | 0 (S) | 1000111 | 0001 (opc) | imm8 | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
UMAX <Wd>, <Wn>, #<uimm>
```

#### 64-bit encoding (sf == 1)

```asm
UMAX <Xd>, <Xn>, #<uimm>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_CSSC) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let datasize : integer{} = 32 << UInt(sf);
let imm : integer = UInt(imm8);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<uimm>`**: Is an unsigned immediate, in the range 0 to 255, encoded in the "imm8" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

## Operation

```asl
let operand1 : bits(datasize) = X{datasize}(n);
let result : integer = Max(UInt(operand1), imm);

X{datasize}(d) = result[datasize-1:0];
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
