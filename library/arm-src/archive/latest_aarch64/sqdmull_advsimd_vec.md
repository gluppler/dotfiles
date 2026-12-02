# SQDMULL, SQDMULL2 (vector) — Signed saturating doubling multiply long

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqdmull_advsimd_vec.html)

This instruction multiplies corresponding vector elements in the lower or upper half of the two source SIMD&FP registers, doubles the result, places the final results in a vector, and writes the vector to the destination SIMD&FP register.

If overflow occurs with any of the results, those results are saturated. If saturation occurs, the cumulative saturation bit FPSR.QC is set.

The `SQDMULL` instruction extracts each source vector from the lower half of each source register. The `SQDMULL2` instruction extracts each source vector from the upper half of each source register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: Scalar and Vector

### Scalar class (FEAT_AdvSIMD)

| 31..30 | 29 | 28 | 27..25 | 24 | 23..22 | 21 | 20..16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | 0 (U) | 1 | 111 | 0 | size | 1 | Rm | 1101 (opcode) | 00 | Rn | Rd |

#### Encoding

```asm
SQDMULL <Va><d>, <Vb><n>, <Vb><m>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if size == '00' || size == '11' then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);

let esize : integer{} = 8 << UInt(size);
let datasize : integer{} = esize;
let elements : integer = 1;
let part : integer = 0;
```

### Vector class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21 | 20..16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0 (U) | 0 | 111 | 0 | size | 1 | Rm | 1101 (opcode) | 00 | Rn | Rd |

#### Encoding

```asm
SQDMULL{2} <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.<Tb>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if size == '00' || size == '11' then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);

let esize : integer{} = 8 << UInt(size);
let datasize : integer{} = 64;
let part : integer = UInt(Q);
let elements : integer = datasize DIV esize;
```

## Assembler Symbols

- **`<Va>`**: Is the destination width specifier, encoded in "size":

  | size | \<Va\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | S |
  | 10 | D |
  | 11 | RESERVED |
- **`<d>`**: Is the number of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Vb>`**: Is the source width specifier, encoded in "size":

  | size | \<Vb\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | H |
  | 10 | S |
  | 11 | RESERVED |
- **`<n>`**: Is the number of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<m>`**: Is the number of the second SIMD&FP source register, encoded in the "Rm" field.
- **`2`**: Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in "Q":

  | Q | 2 |
  | --- | --- |
  | 0 | [absent] |
  | 1 | [present] |
- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Ta>`**: Is an arrangement specifier, encoded in "size":

  | size | \<Ta\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | 4S |
  | 10 | 2D |
  | 11 | RESERVED |
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Tb>`**: Is an arrangement specifier, encoded in "(size :: Q)":

  | size | Q | \<Tb\> |
  | --- | --- | --- |
  | 00 | x | RESERVED |
  | 01 | 0 | 4H |
  | 01 | 1 | 8H |
  | 10 | 0 | 2S |
  | 10 | 1 | 4S |
  | 11 | x | RESERVED |
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "Rm" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand1 : bits(datasize) = Vpart{}(n, part);
let operand2 : bits(datasize) = Vpart{}(m, part);
var result : bits(2*datasize);
var element1 : integer;
var element2 : integer;
var product : bits(2*esize);
var sat : boolean;

for e = 0 to elements-1 do
    element1 = SInt(operand1[e*:esize]);
    element2 = SInt(operand2[e*:esize]);
    (product, sat) = SignedSatQ{2*esize}(2 * element1 * element2);
    result[e*:(2*esize)] = product;
    if sat then FPSR().QC = '1'; end;
end;

V{2*datasize}(d) = result;
```
