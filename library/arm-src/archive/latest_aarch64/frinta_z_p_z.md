# FRINT<r> — Floating-point round to integral value (predicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/frinta_z_p_z.html)

This instruction rounds to an integral floating-point value with the specified rounding option from each Active floating-point element of the source vector, and places the results in the corresponding elements of the destination vector. Inactive elements in the destination vector register remain unmodified or are set to zero, depending on whether merging or zeroing predication is selected.

| \<r\> | Rounding Option |
| --- | --- |
| N | to nearest, with ties to even |
| A | to nearest, with ties away from zero |
| M | toward minus Infinity |
| P | toward plus Infinity |
| Z | toward zero |
| I | current FPCR rounding mode |
| X | current FPCR rounding mode, signaling inexact |

It has encodings from 14 classes: Current mode signaling inexact, merging , Current mode signaling inexact, zeroing , Current mode, merging , Current mode, zeroing , Nearest with ties to away, merging , Nearest with ties to away, zeroing , Nearest with ties to even, merging , Nearest with ties to even, zeroing , Toward zero, merging , Toward zero, zeroing , Toward minus infinity, merging , Toward minus infinity, zeroing , Toward plus infinity, merging and Toward plus infinity, zeroing

### Current mode signaling inexact, merging class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 0 | 00 | 110 (opc) | 101 | Pg | Zn | Zd |

#### Encoding

```asm
FRINTX <Zd>.<T>, <Pg>/M, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = TRUE;
let rounding : FPRounding = FPRoundingMode(FPCR());
let merging : boolean = TRUE;
```

### Current mode signaling inexact, zeroing class (FEAT_SVE2p2 || FEAT_SME2p2)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 0 | size | 011 | 00 | 1 (op) | 1 | 10 (opc2) | Pg | Zn | Zd |

#### Encoding

```asm
FRINTX <Zd>.<T>, <Pg>/Z, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = TRUE;
let rounding : FPRounding = FPRoundingMode(FPCR());
let merging : boolean = FALSE;
```

### Current mode, merging class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 0 | 00 | 111 (opc) | 101 | Pg | Zn | Zd |

#### Encoding

```asm
FRINTI <Zd>.<T>, <Pg>/M, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRoundingMode(FPCR());
let merging : boolean = TRUE;
```

### Current mode, zeroing class (FEAT_SVE2p2 || FEAT_SME2p2)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 0 | size | 011 | 00 | 1 (op) | 1 | 11 (opc2) | Pg | Zn | Zd |

#### Encoding

```asm
FRINTI <Zd>.<T>, <Pg>/Z, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRoundingMode(FPCR());
let merging : boolean = FALSE;
```

### Nearest with ties to away, merging class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 0 | 00 | 100 (opc) | 101 | Pg | Zn | Zd |

#### Encoding

```asm
FRINTA <Zd>.<T>, <Pg>/M, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRounding_TIEAWAY;
let merging : boolean = TRUE;
```

### Nearest with ties to away, zeroing class (FEAT_SVE2p2 || FEAT_SME2p2)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 0 | size | 011 | 00 | 1 (op) | 1 | 00 (opc2) | Pg | Zn | Zd |

#### Encoding

```asm
FRINTA <Zd>.<T>, <Pg>/Z, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRounding_TIEAWAY;
let merging : boolean = FALSE;
```

### Nearest with ties to even, merging class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 0 | 00 | 000 (opc) | 101 | Pg | Zn | Zd |

#### Encoding

```asm
FRINTN <Zd>.<T>, <Pg>/M, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRounding_TIEEVEN;
let merging : boolean = TRUE;
```

### Nearest with ties to even, zeroing class (FEAT_SVE2p2 || FEAT_SME2p2)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 0 | size | 011 | 00 | 0 (op) | 1 | 00 (opc2) | Pg | Zn | Zd |

#### Encoding

```asm
FRINTN <Zd>.<T>, <Pg>/Z, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRounding_TIEEVEN;
let merging : boolean = FALSE;
```

### Toward zero, merging class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 0 | 00 | 011 (opc) | 101 | Pg | Zn | Zd |

#### Encoding

```asm
FRINTZ <Zd>.<T>, <Pg>/M, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRounding_ZERO;
let merging : boolean = TRUE;
```

### Toward zero, zeroing class (FEAT_SVE2p2 || FEAT_SME2p2)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 0 | size | 011 | 00 | 0 (op) | 1 | 11 (opc2) | Pg | Zn | Zd |

#### Encoding

```asm
FRINTZ <Zd>.<T>, <Pg>/Z, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRounding_ZERO;
let merging : boolean = FALSE;
```

### Toward minus infinity, merging class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 0 | 00 | 010 (opc) | 101 | Pg | Zn | Zd |

#### Encoding

```asm
FRINTM <Zd>.<T>, <Pg>/M, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRounding_NEGINF;
let merging : boolean = TRUE;
```

### Toward minus infinity, zeroing class (FEAT_SVE2p2 || FEAT_SME2p2)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 0 | size | 011 | 00 | 0 (op) | 1 | 10 (opc2) | Pg | Zn | Zd |

#### Encoding

```asm
FRINTM <Zd>.<T>, <Pg>/Z, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRounding_NEGINF;
let merging : boolean = FALSE;
```

### Toward plus infinity, merging class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | size | 0 | 00 | 001 (opc) | 101 | Pg | Zn | Zd |

#### Encoding

```asm
FRINTP <Zd>.<T>, <Pg>/M, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRounding_POSINF;
let merging : boolean = TRUE;
```

### Toward plus infinity, zeroing class (FEAT_SVE2p2 || FEAT_SME2p2)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..17 | 16 | 15 | 14..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 0 | size | 011 | 00 | 0 (op) | 1 | 01 (opc2) | Pg | Zn | Zd |

#### Encoding

```asm
FRINTP <Zd>.<T>, <Pg>/Z, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let exact : boolean = FALSE;
let rounding : FPRounding = FPRounding_POSINF;
let merging : boolean = FALSE;
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let mask : bits(PL) = P{}(g);
let operand : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
var result : bits(VL) = if merging then Z{VL}(d) else Zeros{VL};

for e = 0 to elements-1 do
    if ActivePredicateElement{PL}(mask, e, esize) then
        let element : bits(esize) = operand[e*:esize];
        result[e*:esize] = FPRoundInt{esize}(element, FPCR(), rounding, exact);
    end;
end;

Z{VL}(d) = result;
```

## Operational information

For the "Current mode signaling inexact, merging" , "Current mode, merging" , "Nearest with ties to away, merging" , "Nearest with ties to even, merging" , "Toward zero, merging" , "Toward minus infinity, merging" , "Toward plus infinity, merging" variants:

The merging variant of this instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and the merging variant of this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as the merging variant of this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of the merging variant of this instruction.
- The `MOVPRFX` must specify the same destination register as the merging variant of this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of the merging variant of this instruction.
