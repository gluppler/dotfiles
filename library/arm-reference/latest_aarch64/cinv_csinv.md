# CINV — Conditional invert

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cinv_csinv.html)

This instruction returns, in the destination register, the bitwise inversion of the value of the source register if the condition is TRUE, and otherwise returns the value of the source register.

This is an alias of [CSINV](csinv.md). This means:

- The encodings in this description are named to match the encodings of [CSINV](csinv.md).
- The description of [CSINV](csinv.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30 | 29 | 28..21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1 (op) | 0 (S) | 11010100 | != 11111 (Rm) | != 111x (cond) | 0 | 0 (o2) | != 11111 (Rn) | Rd |

#### 32-bit encoding (sf == 0)

```asm
CINV <Wd>, <Wn>, <invcond>
```

*is equivalent to*

```asm
CSINV <Wd>, <Wn>, <Wm>, <cond>
```

*and is the preferred disassembly when `Rn == Rm`.*

#### 64-bit encoding (sf == 1)

```asm
CINV <Xd>, <Xn>, <invcond>
```

*is equivalent to*

```asm
CSINV <Xd>, <Xn>, <Xm>, <cond>
```

*and is the preferred disassembly when `Rn == Rm`.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" and "Rm" fields.
- **`<invcond>`**: Is one of the standard conditions, excluding AL and NV, encoded with its least significant bit inverted, and encoded in "cond":

  | cond | \<invcond\> | Description |
  | --- | --- | --- |
  | 0000 | NE | Maps to \<cond\> EQ. |
  | 0001 | EQ | Maps to \<cond\> NE. |
  | 0010 | CC\|LO | Maps to \<cond\> CS. |
  | 0011 | CS\|HS | Maps to \<cond\> CC. |
  | 0100 | PL | Maps to \<cond\> MI. |
  | 0101 | MI | Maps to \<cond\> PL. |
  | 0110 | VC | Maps to \<cond\> VS. |
  | 0111 | VS | Maps to \<cond\> VC. |
  | 1000 | LS | Maps to \<cond\> HI. |
  | 1001 | HI | Maps to \<cond\> LS. |
  | 1010 | LT | Maps to \<cond\> GE. |
  | 1011 | GE | Maps to \<cond\> LT. |
  | 1100 | LE | Maps to \<cond\> GT. |
  | 1101 | GT | Maps to \<cond\> LE. |
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" and "Rm" fields.

### Operation

The description of [CSINV](csinv.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [CSINV](csinv.md) gives the operational information for this instruction.
