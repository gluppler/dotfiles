# MOV (vector to tile, two registers) — Move Z two-vector operand to ZA two-slice operand

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_mova_za2_z.html)

This instruction operates on a horizontal or vertical ZA two-slice operand within a ZA tile of the specified element size.

The first slice of the two-slice operand is selected by rounding down the sum of the slice index register and the immediate offset to the nearest lower multiple of 2, modulo the number of slices in the tile.

The immediate offset is a multiple of 2 in the range 0 to the number of elements in a 128-bit vector segment minus 2.

This instruction is unpredicated.

This is an alias of [MOVA (vector to tile, two registers)](mova_za2_z.md). This means:

- The encodings in this description are named to match the encodings of [MOVA (vector to tile, two registers)](mova_za2_z.md).
- The description of [MOVA (vector to tile, two registers)](mova_za2_z.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

It has encodings from 4 classes: 8-bit , 16-bit , 32-bit and 64-bit

### 8-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 00 (size) | 000 | 1 | 0 | 0 | V | Rs | 000 | Zn | 0 | 0 | 0 | off3 |

#### 8-bit encoding

```asm
MOV ZA0<HV>.B[<Ws>, <offs1>:<offs2>], { <Zn1>.B-<Zn2>.B }
```

*is equivalent to*

```asm
MOVA ZA0<HV>.B[<Ws>, <offs1>:<offs2>], { <Zn1>.B-<Zn2>.B }
```

*and is always the preferred disassembly.*

### 16-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 01 (size) | 000 | 1 | 0 | 0 | V | Rs | 000 | Zn | 0 | 0 | 0 | ZAd | off2 |

#### 16-bit encoding

```asm
MOV <ZAd><HV>.H[<Ws>, <offs1>:<offs2>], { <Zn1>.H-<Zn2>.H }
```

*is equivalent to*

```asm
MOVA <ZAd><HV>.H[<Ws>, <offs1>:<offs2>], { <Zn1>.H-<Zn2>.H }
```

*and is always the preferred disassembly.*

### 32-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 10 (size) | 000 | 1 | 0 | 0 | V | Rs | 000 | Zn | 0 | 0 | 0 | ZAd | o1 |

#### 32-bit encoding

```asm
MOV <ZAd><HV>.S[<Ws>, <offs1>:<offs2>], { <Zn1>.S-<Zn2>.S }
```

*is equivalent to*

```asm
MOVA <ZAd><HV>.S[<Ws>, <offs1>:<offs2>], { <Zn1>.S-<Zn2>.S }
```

*and is always the preferred disassembly.*

### 64-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 11 (size) | 000 | 1 | 0 | 0 | V | Rs | 000 | Zn | 0 | 0 | 0 | ZAd |

#### 64-bit encoding

```asm
MOV <ZAd><HV>.D[<Ws>, <offs1>:<offs2>], { <Zn1>.D-<Zn2>.D }
```

*is equivalent to*

```asm
MOVA <ZAd><HV>.D[<Ws>, <offs1>:<offs2>], { <Zn1>.D-<Zn2>.D }
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<HV>`**: Is the horizontal or vertical slice indicator, encoded in "V":

  | V | \<HV\> |
  | --- | --- |
  | 0 | H |
  | 1 | V |
- **`<Ws>`**: Is the 32-bit name of the slice index register W12-W15, encoded as "Rs" plus 12.
- **`<offs1>`**: For the "8-bit" variant: is the first slice index offset, encoded as "off3" field times 2.
- **`<offs1>`**: For the "16-bit" variant: is the first slice index offset, encoded as "off2" field times 2.
- **`<offs1>`**: For the "32-bit" variant: is the first slice index offset, encoded as "o1" field times 2.
- **`<offs1>`**: For the "64-bit" variant: is the first slice index offset, with implicit value 0.
- **`<offs2>`**: For the "8-bit" variant: is the second slice index offset, encoded as "off3" field times 2 plus 1.
- **`<offs2>`**: For the "16-bit" variant: is the second slice index offset, encoded as "off2" field times 2 plus 1.
- **`<offs2>`**: For the "32-bit" variant: is the second slice index offset, encoded as "o1" field times 2 plus 1.
- **`<offs2>`**: For the "64-bit" variant: is the second slice index offset, with implicit value 1.
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 2.
- **`<Zn2>`**: Is the name of the second scalable vector register of the source multi-vector group, encoded as "Zn" times 2 plus 1.
- **`<ZAd>`**: For the "16-bit" variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the "ZAd" field.
- **`<ZAd>`**: For the "32-bit" variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the "ZAd" field.
- **`<ZAd>`**: For the "64-bit" variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the "ZAd" field.

### Operation

The description of [MOVA (vector to tile, two registers)](mova_za2_z.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [MOVA (vector to tile, two registers)](mova_za2_z.md) gives the operational information for this instruction.
