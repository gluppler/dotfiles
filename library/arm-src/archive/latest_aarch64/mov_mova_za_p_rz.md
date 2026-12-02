# MOV (vector to tile, single) — Move Z vector to ZA tile slice

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_mova_za_p_rz.html)

This instruction operates on individual horizontal or vertical slices within a named ZA tile of the specified element size. The slice number within the tile is selected by the sum of the slice index register and immediate offset, modulo the number of such elements in a vector. The immediate offset is in the range 0 to the number of elements in a 128-bit vector segment minus 1. Inactive elements in the destination slice remain unmodified.

This is an alias of [MOVA (vector to tile, single)](mova_za_p_rz.md). This means:

- The encodings in this description are named to match the encodings of [MOVA (vector to tile, single)](mova_za_p_rz.md).
- The description of [MOVA (vector to tile, single)](mova_za_p_rz.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

It has encodings from 5 classes: 8-bit , 16-bit , 32-bit , 64-bit and 128-bit

### 8-bit class (FEAT_SME)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 00 (size) | 000 | 0 | 0 | 0 (Q) | V | Rs | Pg | Zn | 0 | off4 |

#### 8-bit encoding

```asm
MOV ZA0<HV>.B[<Ws>, <offs>], <Pg>/M, <Zn>.B
```

*is equivalent to*

```asm
MOVA ZA0<HV>.B[<Ws>, <offs>], <Pg>/M, <Zn>.B
```

*and is always the preferred disassembly.*

### 16-bit class (FEAT_SME)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 01 (size) | 000 | 0 | 0 | 0 (Q) | V | Rs | Pg | Zn | 0 | ZAd | off3 |

#### 16-bit encoding

```asm
MOV <ZAd><HV>.H[<Ws>, <offs>], <Pg>/M, <Zn>.H
```

*is equivalent to*

```asm
MOVA <ZAd><HV>.H[<Ws>, <offs>], <Pg>/M, <Zn>.H
```

*and is always the preferred disassembly.*

### 32-bit class (FEAT_SME)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4 | 3..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 10 (size) | 000 | 0 | 0 | 0 (Q) | V | Rs | Pg | Zn | 0 | ZAd | off2 |

#### 32-bit encoding

```asm
MOV <ZAd><HV>.S[<Ws>, <offs>], <Pg>/M, <Zn>.S
```

*is equivalent to*

```asm
MOVA <ZAd><HV>.S[<Ws>, <offs>], <Pg>/M, <Zn>.S
```

*and is always the preferred disassembly.*

### 64-bit class (FEAT_SME)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4 | 3..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 11 (size) | 000 | 0 | 0 | 0 (Q) | V | Rs | Pg | Zn | 0 | ZAd | o1 |

#### 64-bit encoding

```asm
MOV <ZAd><HV>.D[<Ws>, <offs>], <Pg>/M, <Zn>.D
```

*is equivalent to*

```asm
MOVA <ZAd><HV>.D[<Ws>, <offs>], <Pg>/M, <Zn>.D
```

*and is always the preferred disassembly.*

### 128-bit class (FEAT_SME)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 11 (size) | 000 | 0 | 0 | 1 (Q) | V | Rs | Pg | Zn | 0 | ZAd |

#### 128-bit encoding

```asm
MOV <ZAd><HV>.Q[<Ws>, <offs>], <Pg>/M, <Zn>.Q
```

*is equivalent to*

```asm
MOVA <ZAd><HV>.Q[<Ws>, <offs>], <Pg>/M, <Zn>.Q
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<HV>`**: Is the horizontal or vertical slice indicator, encoded in "V":

  | V | \<HV\> |
  | --- | --- |
  | 0 | H |
  | 1 | V |
- **`<Ws>`**: Is the 32-bit name of the slice index register W12-W15, encoded as "Rs" plus 12.
- **`<offs>`**: For the "8-bit" variant: is the slice index offset, in the range 0 to 15, encoded in the "off4" field.
- **`<offs>`**: For the "16-bit" variant: is the slice index offset, in the range 0 to 7, encoded in the "off3" field.
- **`<offs>`**: For the "32-bit" variant: is the slice index offset, in the range 0 to 3, encoded in the "off2" field.
- **`<offs>`**: For the "64-bit" variant: is the slice index offset, in the range 0 to 1, encoded in the "o1" field.
- **`<offs>`**: For the "128-bit" variant: is the slice index offset, with implicit value 0.
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.
- **`<ZAd>`**: For the "16-bit" variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the "ZAd" field.
- **`<ZAd>`**: For the "32-bit" variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the "ZAd" field.
- **`<ZAd>`**: For the "64-bit" variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the "ZAd" field.
- **`<ZAd>`**: For the "128-bit" variant: is the name of the ZA tile ZA0-ZA15 to be accessed, encoded in the "ZAd" field.

### Operation

The description of [MOVA (vector to tile, single)](mova_za_p_rz.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [MOVA (vector to tile, single)](mova_za_p_rz.md) gives the operational information for this instruction.
