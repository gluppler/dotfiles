# URSHL (multiple and single vector) — Multi-vector unsigned rounding shift left by vector

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/urshl_mz_zzv.html)

This instruction shifts the unsigned elements of the two or four first source vectors by the corresponding elements of the second source vector, and destructively places the rounded results in the corresponding elements of the two or four first source vectors. A positive shift amount performs a left shift, otherwise a right shift by the negated shift amount is performed.

This instruction is unpredicated.

It has encodings from 2 classes: Two registers and Four registers

### Two registers class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..20 | 19..16 | 15..11 | 10 | 9..8 | 7..5 | 4..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | size | 10 | Zm | 10100 | 0 | 10 | 001 (opc) | Zdn | 1 (U) |

#### Encoding

```asm
URSHL { <Zdn1>.<T>-<Zdn2>.<T> }, { <Zdn1>.<T>-<Zdn2>.<T> }, <Zm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let dn : integer = UInt(Zdn::'0');
let m : integer = UInt('0'::Zm);
let nreg : integer{} = 2;
```

### Four registers class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..20 | 19..16 | 15..11 | 10 | 9..8 | 7..5 | 4..2 | 1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | size | 10 | Zm | 10101 | 0 | 10 | 001 (opc) | Zdn | 0 | 1 (U) |

#### Encoding

```asm
URSHL { <Zdn1>.<T>-<Zdn4>.<T> }, { <Zdn1>.<T>-<Zdn4>.<T> }, <Zm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let dn : integer = UInt(Zdn::'00');
let m : integer = UInt('0'::Zm);
let nreg : integer{} = 4;
```

## Assembler Symbols

- **`<Zdn1>`**: For the "Two registers" variant: is the name of the first scalable vector register of the destination and first source multi-vector group, encoded as "Zdn" times 2.
- **`<Zdn1>`**: For the "Four registers" variant: is the name of the first scalable vector register of the destination and first source multi-vector group, encoded as "Zdn" times 4.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Zdn2>`**: Is the name of the second scalable vector register of the destination and first source multi-vector group, encoded as "Zdn" times 2 plus 1.
- **`<Zm>`**: Is the name of the second source scalable vector register Z0-Z15, encoded in the "Zm" field.
- **`<Zdn4>`**: Is the name of the fourth scalable vector register of the destination and first source multi-vector group, encoded as "Zdn" times 4 plus 3.

## Operation

```asl
CheckStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
var results : array [[4]] of bits(VL);

for r = 0 to nreg-1 do
    let operand1 : bits(VL) = Z{VL}(dn+r);
    let operand2 : bits(VL) = Z{VL}(m);
    for e = 0 to elements-1 do
        let element : integer = UInt(operand1[e*:esize]);
        var shift : integer = ShiftSat(SInt(operand2[e*:esize]), esize);
        var res : integer;
        if shift >= 0 then
            res = element << shift;
        else
            shift = -shift;
            res = (element + 1 << (shift - 1)) >> shift;
        end;
        results[[r]][e*:esize] = res[esize-1:0];
    end;
end;

for r = 0 to nreg-1 do
    Z{VL}(dn+r) = results[[r]];
end;
```
