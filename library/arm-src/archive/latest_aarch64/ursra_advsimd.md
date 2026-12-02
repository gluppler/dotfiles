# URSRA — Unsigned rounding shift right and accumulate (immediate)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ursra_advsimd.html)

This instruction reads each vector element in the source SIMD&FP register, right shifts each result by an immediate value, and accumulates the final results with the vector elements of the destination SIMD&FP register. All the values in this instruction are unsigned integer values. The results are rounded. For truncated results, see *USRA*.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: Scalar and Vector

### Scalar class (FEAT_AdvSIMD)

| 31..30 | 29 | 28 | 27..25 | 24..23 | 22..19 | 18..16 | 15..14 | 13 | 12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | 1 (U) | 1 | 111 | 10 | 1xxx (immh) | immb | 00 | 1 (o1) | 1 (o0) | 0 | 1 | Rn | Rd |

#### Encoding

```asm
URSRA D<d>, D<n>, #<shift>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if immh[3] != '1' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let esize : integer{} = 8 << 3;
let datasize : integer{} = esize;
let elements : integer = 1;

let shift : integer = (esize * 2) - UInt(immh::immb);
let unsigned : boolean = TRUE;
let round : boolean = TRUE;
```

### Vector class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28 | 27..25 | 24..23 | 22..19 | 18..16 | 15..14 | 13 | 12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 1 (U) | 0 | 111 | 10 | != 0000 (immh) | immb | 00 | 1 (o1) | 1 (o0) | 0 | 1 | Rn | Rd |

#### Encoding

```asm
URSRA <Vd>.<T>, <Vn>.<T>, #<shift>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if immh[3]::Q == '10' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let esize : integer{} = 8 << HighestSetBitNZ(immh);
let datasize : integer{} = 64 << UInt(Q);
let elements : integer = datasize DIV esize;

let shift : integer = (esize * 2) - UInt(immh::immb);
let unsigned : boolean = TRUE;
let round : boolean = TRUE;
```

## Assembler Symbols

- **`<d>`**: Is the number of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<n>`**: Is the number of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<shift>`**: For the "Scalar" variant: is the right shift amount, in the range 1 to 64, encoded as 128 - UInt("immh:immb").
- **`<shift>`**: For the "Vector" variant: is the right shift amount, in the range 1 to the element width in bits, encoded in "(immh :: immb)":

  | immh | \<shift\> |
  | --- | --- |
  | 0001 | 16 - UInt(immh :: immb) |
  | 001x | 32 - UInt(immh :: immb) |
  | 01xx | 64 - UInt(immh :: immb) |
  | 1xxx | 128 - UInt(immh :: immb) |
- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<T>`**: Is an arrangement specifier, encoded in "(immh :: Q)":

  | immh | Q | \<T\> |
  | --- | --- | --- |
  | 0001 | 0 | 8B |
  | 0001 | 1 | 16B |
  | 001x | 0 | 4H |
  | 001x | 1 | 8H |
  | 01xx | 0 | 2S |
  | 01xx | 1 | 4S |
  | 1xxx | 0 | RESERVED |
  | 1xxx | 1 | 2D |
- **`<Vn>`**: Is the name of the SIMD&FP source register, encoded in the "Rn" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand : bits(datasize)  = V{}(n);
let operand2 : bits(datasize) = V{}(d);
var result : bits(datasize);
var element : integer;

for e = 0 to elements-1 do
    let opelt : bits(esize) = operand[e*:esize];
    if unsigned then
        element = RShr(UInt(opelt), shift, round);
    else
        element = RShr(SInt(opelt), shift, round);
    end;
    result[e*:esize] = operand2[e*:esize] + element[esize-1:0];
end;

V{datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
