# MOV (tile to vector, single) — Move ZA tile slice to Z vector

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_mova_z_p_rza.html)

This instruction operates on individual horizontal or vertical slices within a named ZA tile of the specified element size. The slice number within the tile is selected by the sum of the slice index register and immediate offset, modulo the number of such elements in a vector. The immediate offset is in the range 0 to the number of elements in a 128-bit vector segment minus 1. Inactive elements in the destination vector remain unmodified.

This is an alias of [MOVA (tile to vector, single)](mova_z_p_rza.md). This means:

- The encodings in this description are named to match the encodings of [MOVA (tile to vector, single)](mova_z_p_rza.md).
- The description of [MOVA (tile to vector, single)](mova_z_p_rza.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

It has encodings from 5 classes: 8-bit , 16-bit , 32-bit , 64-bit and 128-bit

### 8-bit class (FEAT_SME)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 00 (size) | 000 | 0 | 1 | 0 (Q) | V | Rs | Pg | 0 | off4 | Zd |

#### 8-bit encoding

```asm
MOV <Zd>.B, <Pg>/M, ZA0<HV>.B[<Ws>, <offs>]
```

*is equivalent to*

```asm
MOVA <Zd>.B, <Pg>/M, ZA0<HV>.B[<Ws>, <offs>]
```

*and is always the preferred disassembly.*

### 16-bit class (FEAT_SME)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9 | 8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 01 (size) | 000 | 0 | 1 | 0 (Q) | V | Rs | Pg | 0 | ZAn | off3 | Zd |

#### 16-bit encoding

```asm
MOV <Zd>.H, <Pg>/M, <ZAn><HV>.H[<Ws>, <offs>]
```

*is equivalent to*

```asm
MOVA <Zd>.H, <Pg>/M, <ZAn><HV>.H[<Ws>, <offs>]
```

*and is always the preferred disassembly.*

### 32-bit class (FEAT_SME)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9 | 8..7 | 6..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 10 (size) | 000 | 0 | 1 | 0 (Q) | V | Rs | Pg | 0 | ZAn | off2 | Zd |

#### 32-bit encoding

```asm
MOV <Zd>.S, <Pg>/M, <ZAn><HV>.S[<Ws>, <offs>]
```

*is equivalent to*

```asm
MOVA <Zd>.S, <Pg>/M, <ZAn><HV>.S[<Ws>, <offs>]
```

*and is always the preferred disassembly.*

### 64-bit class (FEAT_SME)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9 | 8..6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 11 (size) | 000 | 0 | 1 | 0 (Q) | V | Rs | Pg | 0 | ZAn | o1 | Zd |

#### 64-bit encoding

```asm
MOV <Zd>.D, <Pg>/M, <ZAn><HV>.D[<Ws>, <offs>]
```

*is equivalent to*

```asm
MOVA <Zd>.D, <Pg>/M, <ZAn><HV>.D[<Ws>, <offs>]
```

*and is always the preferred disassembly.*

### 128-bit class (FEAT_SME)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 11 (size) | 000 | 0 | 1 | 1 (Q) | V | Rs | Pg | 0 | ZAn | Zd |

#### 128-bit encoding

```asm
MOV <Zd>.Q, <Pg>/M, <ZAn><HV>.Q[<Ws>, <offs>]
```

*is equivalent to*

```asm
MOVA <Zd>.Q, <Pg>/M, <ZAn><HV>.Q[<Ws>, <offs>]
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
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
- **`<ZAn>`**: For the "16-bit" variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the "ZAn" field.
- **`<ZAn>`**: For the "32-bit" variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the "ZAn" field.
- **`<ZAn>`**: For the "64-bit" variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the "ZAn" field.
- **`<ZAn>`**: For the "128-bit" variant: is the name of the ZA tile ZA0-ZA15 to be accessed, encoded in the "ZAn" field.

### Operation

The description of [MOVA (tile to vector, single)](mova_z_p_rza.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [MOVA (tile to vector, single)](mova_z_p_rza.md) gives the operational information for this instruction.
