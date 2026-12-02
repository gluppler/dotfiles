# UABAL — Two-way unsigned absolute difference sum and accumulate long

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/uabal_z_zzz.html)

This instruction calculates the sum of the absolute difference between even-numbered unsigned elements and the absolute difference between the odd-numbered unsigned elements of each double-width container of the first and second vectors, and destructively adds the results to the overlapping double-width elements of the addend vector.

This instruction is unpredicated.

### SVE2 class (FEAT_SVE2p3 || FEAT_SME2p3)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 0 | size | 0 | Zm | 1101 | 1 (U) | 1 | Zn | Zda |

#### Encoding

```asm
UABAL <Zda>.<T>, <Zn>.<Tb>, <Zm>.<Tb>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p3) && !IsFeatureImplemented(FEAT_SME2p3) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let da : integer = UInt(Zda);
```

## Assembler Symbols

- **`<Zda>`**: Is the name of the third source and destination scalable vector register, encoded in the "Zda" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Tb>`**: Is the size specifier, encoded in "size":

  | size | \<Tb\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | B |
  | 10 | H |
  | 11 | S |
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let operand1 : bits(VL) = Z{}(n);
let operand2 : bits(VL) = Z{}(m);
var result : bits(VL) = Z{}(da);

for e = 0 to elements-1 do
    let elt1_a : integer = UInt(operand1[(2*e + 0)*:(esize DIV 2)]);
    let elt1_b : integer = UInt(operand1[(2*e + 1)*:(esize DIV 2)]);
    let elt2_a : integer = UInt(operand2[(2*e + 0)*:(esize DIV 2)]);
    let elt2_b : integer = UInt(operand2[(2*e + 1)*:(esize DIV 2)]);
    let sum = Abs(elt1_a - elt2_a) + Abs(elt1_b - elt2_b);
    result[e*:esize] = result[e*:esize] + sum[esize-1:0];
end;

Z{VL}(da) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
