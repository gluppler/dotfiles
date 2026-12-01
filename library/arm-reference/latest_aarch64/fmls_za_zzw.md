# FMLS (multiple vectors) — Multi-vector floating-point fused multiply-subtract

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmls_za_zzw.html)

This instruction multiplies the corresponding floating-point elements of the two or four first and second source vectors and destructively subtracts these values without intermediate rounding from the corresponding elements of the ZA single-vector groups.

The single-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo half or quarter the number of ZA array vectors.

The vector group symbol, VGx2 or VGx4, indicates that the ZA operand consists of two or four ZA single-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME ZA-targeting floating-point behaviors.

This instruction is unpredicated.

ID_AA64SMFR0_EL1.F64F64 indicates whether the double-precision variant is implemented, and ID_AA64SMFR0_EL1.F16F16 indicates whether the half-precision variant is implemented.

It has encodings from 4 classes: Two ZA single-vectors , Two ZA single-vectors of half-precision elements , Four ZA single-vectors and Four ZA single-vectors of half-precision elements

### Two ZA single-vectors class (FEAT_SME2 && (sz == '0' || FEAT_SME_F64F64))

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21 | 20..17 | 16..15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 11 | sz | 1 | Zm | 00 | Rv | 110 | Zn | 0 | 0 | 1 (S) | off3 |

#### Encoding

```asm
FMLS ZA.<T>[<Wv>, <offs>{, VGx2}], { <Zn1>.<T>-<Zn2>.<T> }, { <Zm1>.<T>-<Zm2>.<T> }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
if sz == '1' && !IsFeatureImplemented(FEAT_SME_F64F64) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let esize : integer{} = 32 << UInt(sz);
let n : integer = UInt(Zn::'0');
let m : integer = UInt(Zm::'0');
let offset : integer = UInt(off3);
let nreg : integer{} = 2;
```

### Two ZA single-vectors of half-precision elements class (FEAT_SME_F16F16)

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21 | 20..17 | 16..15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 11 | 0 (sz) | 1 | Zm | 00 | Rv | 100 | Zn | 0 | 1 (S) | 1 | off3 |

#### Encoding

```asm
FMLS ZA.H[<Wv>, <offs>{, VGx2}], { <Zn1>.H-<Zn2>.H }, { <Zm1>.H-<Zm2>.H }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME_F16F16) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let esize : integer{} = 16;
let n : integer = UInt(Zn::'0');
let m : integer = UInt(Zm::'0');
let offset : integer = UInt(off3);
let nreg : integer{} = 2;
```

### Four ZA single-vectors class (FEAT_SME2 && (sz == '0' || FEAT_SME_F64F64))

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21 | 20..18 | 17 | 16..15 | 14..13 | 12..10 | 9..7 | 6..5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 11 | sz | 1 | Zm | 0 | 10 | Rv | 110 | Zn | 00 | 0 | 1 (S) | off3 |

#### Encoding

```asm
FMLS ZA.<T>[<Wv>, <offs>{, VGx4}], { <Zn1>.<T>-<Zn4>.<T> }, { <Zm1>.<T>-<Zm4>.<T> }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
if sz == '1' && !IsFeatureImplemented(FEAT_SME_F64F64) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let esize : integer{} = 32 << UInt(sz);
let n : integer = UInt(Zn::'00');
let m : integer = UInt(Zm::'00');
let offset : integer = UInt(off3);
let nreg : integer{} = 4;
```

### Four ZA single-vectors of half-precision elements class (FEAT_SME_F16F16)

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21 | 20..18 | 17 | 16..15 | 14..13 | 12..10 | 9..7 | 6..5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 11 | 0 (sz) | 1 | Zm | 0 | 10 | Rv | 100 | Zn | 00 | 1 (S) | 1 | off3 |

#### Encoding

```asm
FMLS ZA.H[<Wv>, <offs>{, VGx4}], { <Zn1>.H-<Zn4>.H }, { <Zm1>.H-<Zm4>.H }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME_F16F16) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let esize : integer{} = 16;
let n : integer = UInt(Zn::'00');
let m : integer = UInt(Zm::'00');
let offset : integer = UInt(off3);
let nreg : integer{} = 4;
```

## Assembler Symbols

- **`<T>`**: Is the size specifier, encoded in "sz":

  | sz | \<T\> |
  | --- | --- |
  | 0 | S |
  | 1 | D |
- **`<Wv>`**: Is the 32-bit name of the vector select register W8-W11, encoded as "Rv" plus 8.
- **`<offs>`**: Is the vector select offset, in the range 0 to 7, encoded in the "off3" field.
- **`<Zn1>`**: For the "Two ZA single-vectors of half-precision elements" and "Two ZA single-vectors" variants: is the name of the first scalable vector register of the first source multi-vector group, encoded as "Zn" times 2.
- **`<Zn1>`**: For the "Four ZA single-vectors of half-precision elements" and "Four ZA single-vectors" variants: is the name of the first scalable vector register of the first source multi-vector group, encoded as "Zn" times 4.
- **`<Zn2>`**: Is the name of the second scalable vector register of the first source multi-vector group, encoded as "Zn" times 2 plus 1.
- **`<Zm1>`**: For the "Two ZA single-vectors of half-precision elements" and "Two ZA single-vectors" variants: is the name of the first scalable vector register of the second source multi-vector group, encoded as "Zm" times 2.
- **`<Zm1>`**: For the "Four ZA single-vectors of half-precision elements" and "Four ZA single-vectors" variants: is the name of the first scalable vector register of the second source multi-vector group, encoded as "Zm" times 4.
- **`<Zm2>`**: Is the name of the second scalable vector register of the second source multi-vector group, encoded as "Zm" times 2 plus 1.
- **`<Zn4>`**: Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as "Zn" times 4 plus 3.
- **`<Zm4>`**: Is the name of the fourth scalable vector register of the second source multi-vector group, encoded as "Zm" times 4 plus 3.

## Operation

```asl
CheckStreamingSVEAndZAEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let vectors : integer = VL DIV 8;
let vstride : integer = vectors DIV nreg;
let vbase : bits(32) = X{32}(v);
var vec : integer = (UInt(vbase) + offset) MOD vstride;
var result : bits(VL);

for r = 0 to nreg-1 do
    let op1 : bits(VL) = Z{VL}(n+r);
    let op2 : bits(VL) = Z{VL}(m+r);
    let op3 : bits(VL) = ZAvector{VL}(vec);
    for e = 0 to elements-1 do
        let elem1 : bits(esize) = FPNeg{esize}(op1[e*:esize], FPCR());
        let elem2 : bits(esize) = op2[e*:esize];
        let elem3 : bits(esize) = op3[e*:esize];
        result[e*:esize] = FPMulAdd_ZA{esize}(elem3, elem1, elem2, FPCR());
    end;
    ZAvector{VL}(vec) = result;
    vec = vec + vstride;
end;
```
