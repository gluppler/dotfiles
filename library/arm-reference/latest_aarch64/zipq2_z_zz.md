# ZIPQ2 — Interleave elements from high halves of each pair of quadword vector segments

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/zipq2_z_zz.html)

This instruction interleaves alternating elements from high halves of the corresponding 128-bit vector segments of the first and second source vectors, and places them in the corresponding elements of the destination vector segment. This instruction is unpredicated.

### SVE2 class (FEAT_SVE2p1 || FEAT_SME2p1)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..13 | 12..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 0 | size | 0 | Zm | 111 | 00 | 1 (H) | Zn | Zd |

#### Encoding

```asm
ZIPQ2 <Zd>.<T>, <Zn>.<T>, <Zm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let d : integer = UInt(Zd);
let part : integer = 1;
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.

## Operation

```asl
CheckSVEEnabled();

let VL : integer{} = CurrentVL();
let segments : integer = VL DIV 128;
let elements : integer = 128 DIV esize;
let pairs : integer = elements DIV 2;
let operand1 : bits(VL) = Z{}(n);
let operand2 : bits(VL) = Z{}(m);
var result : bits(VL);

for s = 0 to segments-1 do
    let base : integer = s * elements + part * pairs;
    for p = 0 to pairs-1 do
        result[(s * elements + 2 * p + 0)*:esize] = operand1[(base + p)*:esize];
        result[(s * elements + 2 * p + 1)*:esize] = operand2[(base + p)*:esize];
    end;
end;

Z{VL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
