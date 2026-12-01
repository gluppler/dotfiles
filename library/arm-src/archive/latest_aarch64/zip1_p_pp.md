# ZIP1, ZIP2 (predicates) — Interleave elements from two half predicates

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/zip1_p_pp.html)

This instruction interleaves alternating elements from the lowest or highest halves of the first and second source predicates, and places the values in the destination predicate. This instruction is unpredicated.

It has encodings from 2 classes: High halves and Low halves

### High halves class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..16 | 15..13 | 12..11 | 10 | 9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | size | 1 | 0 | Pm | 010 | 00 (opc) | 1 (H) | 0 | Pn | 0 | Pd |

#### Encoding

```asm
ZIP2 <Pd>.<T>, <Pn>.<T>, <Pm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Pn);
let m : integer = UInt(Pm);
let d : integer = UInt(Pd);
let part : integer = 1;
```

### Low halves class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..16 | 15..13 | 12..11 | 10 | 9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | size | 1 | 0 | Pm | 010 | 00 (opc) | 0 (H) | 0 | Pn | 0 | Pd |

#### Encoding

```asm
ZIP1 <Pd>.<T>, <Pn>.<T>, <Pm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Pn);
let m : integer = UInt(Pm);
let d : integer = UInt(Pd);
let part : integer = 0;
```

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Pn>`**: Is the name of the first source scalable predicate register, encoded in the "Pn" field.
- **`<Pm>`**: Is the name of the second source scalable predicate register, encoded in the "Pm" field.

## Operation

```asl
CheckSVEEnabled();

let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let pairs : integer = VL DIV (esize * 2);
let operand1 : bits(PL) = P{}(n);
let operand2 : bits(PL) = P{}(m);
var result : bits(PL);

let base : integer = part * pairs;
for p = 0 to pairs-1 do
    result[(2*p+0)*:(esize DIV 8)] = operand1[(base+p)*:(esize DIV 8)];
    result[(2*p+1)*:(esize DIV 8)] = operand2[(base+p)*:(esize DIV 8)];
end;

P{PL}(d) = result;
```
