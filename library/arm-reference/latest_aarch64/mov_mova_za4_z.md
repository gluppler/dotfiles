# MOV (vector to tile, four registers) — Move Z four-vector operand to ZA four-slice operand

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_mova_za4_z.html)

This instruction operates on a horizontal or vertical ZA four-slice operand within a ZA tile of the specified element size.

The first slice of the four-slice operand is selected by rounding down the sum of the slice index register and the immediate offset to the nearest lower multiple of 4, modulo the number of slices in the tile.

The immediate offset is a multiple of 4 in the range 0 to the number of elements in a 128-bit vector segment minus 4.

This instruction is unpredicated.

This is an alias of [MOVA (vector to tile, four registers)](mova_za4_z.md). This means:

- The encodings in this description are named to match the encodings of [MOVA (vector to tile, four registers)](mova_za4_z.md).
- The description of [MOVA (vector to tile, four registers)](mova_za4_z.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

It has encodings from 4 classes: 8-bit , 16-bit , 32-bit and 64-bit

### 8-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..7 | 6..5 | 4 | 3 | 2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 00 (size) | 000 | 1 | 0 | 0 | V | Rs | 001 | Zn | 00 | 0 | 0 | 0 | off2 |

#### 8-bit encoding

```asm
MOV ZA0<HV>.B[<Ws>, <offs1>:<offs4>], { <Zn1>.B-<Zn4>.B }
```

*is equivalent to*

```asm
MOVA ZA0<HV>.B[<Ws>, <offs1>:<offs4>], { <Zn1>.B-<Zn4>.B }
```

*and is always the preferred disassembly.*

### 16-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..7 | 6..5 | 4 | 3 | 2 | 1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 01 (size) | 000 | 1 | 0 | 0 | V | Rs | 001 | Zn | 00 | 0 | 0 | 0 | ZAd | o1 |

#### 16-bit encoding

```asm
MOV <ZAd><HV>.H[<Ws>, <offs1>:<offs4>], { <Zn1>.H-<Zn4>.H }
```

*is equivalent to*

```asm
MOVA <ZAd><HV>.H[<Ws>, <offs1>:<offs4>], { <Zn1>.H-<Zn4>.H }
```

*and is always the preferred disassembly.*

### 32-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..7 | 6..5 | 4 | 3 | 2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 10 (size) | 000 | 1 | 0 | 0 | V | Rs | 001 | Zn | 00 | 0 | 0 | 0 | ZAd |

#### 32-bit encoding

```asm
MOV <ZAd><HV>.S[<Ws>, <offs1>:<offs4>], { <Zn1>.S-<Zn4>.S }
```

*is equivalent to*

```asm
MOVA <ZAd><HV>.S[<Ws>, <offs1>:<offs4>], { <Zn1>.S-<Zn4>.S }
```

*and is always the preferred disassembly.*

### 64-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..7 | 6..5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 11 (size) | 000 | 1 | 0 | 0 | V | Rs | 001 | Zn | 00 | 0 | 0 | ZAd |

#### 64-bit encoding

```asm
MOV <ZAd><HV>.D[<Ws>, <offs1>:<offs4>], { <Zn1>.D-<Zn4>.D }
```

*is equivalent to*

```asm
MOVA <ZAd><HV>.D[<Ws>, <offs1>:<offs4>], { <Zn1>.D-<Zn4>.D }
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<HV>`**: Is the horizontal or vertical slice indicator, encoded in "V":

  | V | \<HV\> |
  | --- | --- |
  | 0 | H |
  | 1 | V |
- **`<Ws>`**: Is the 32-bit name of the slice index register W12-W15, encoded as "Rs" plus 12.
- **`<offs1>`**: For the "8-bit" variant: is the first slice index offset, encoded as "off2" field times 4.
- **`<offs1>`**: For the "16-bit" variant: is the first slice index offset, encoded as "o1" field times 4.
- **`<offs1>`**: For the "32-bit" and "64-bit" variants: is the first slice index offset, with implicit value 0.
- **`<offs4>`**: For the "8-bit" variant: is the fourth slice index offset, encoded as "off2" field times 4 plus 3.
- **`<offs4>`**: For the "16-bit" variant: is the fourth slice index offset, encoded as "o1" field times 4 plus 3.
- **`<offs4>`**: For the "32-bit" and "64-bit" variants: is the fourth slice index offset, with implicit value 3.
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 4.
- **`<Zn4>`**: Is the name of the fourth scalable vector register of the source multi-vector group, encoded as "Zn" times 4 plus 3.
- **`<ZAd>`**: For the "16-bit" variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the "ZAd" field.
- **`<ZAd>`**: For the "32-bit" variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the "ZAd" field.
- **`<ZAd>`**: For the "64-bit" variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the "ZAd" field.

### Operation

The description of [MOVA (vector to tile, four registers)](mova_za4_z.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [MOVA (vector to tile, four registers)](mova_za4_z.md) gives the operational information for this instruction.
