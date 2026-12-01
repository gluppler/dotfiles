# SQXTUNB — Signed saturating extract narrow to unsigned integer (bottom)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqxtunb_z_zz.html)

This instruction saturates the signed integer value in each source element to an unsigned integer value that is half the original source element width, and places the results in the even-numbered half-width destination elements, while setting the odd-numbered elements to zero.

### SVE2 class (FEAT_SVE2 || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..19 | 18..17 | 16 | 15 | 14..13 | 12..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | 0 | tszh | 1 | tszl | 00 | 0 | 0 | 10 | 10 (opc) | 0 (T) | Zn | Zd |

#### Encoding

```asm
SQXTUNB <Zd>.<T>, <Zn>.<Tb>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let tsize : bits(3) = tszh::tszl;
if !(tsize IN {'001', '010', '100'}) then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 16 << HighestSetBitNZ(tsize);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "(tszh :: tszl)":

  | tszh | tszl | \<T\> |
  | --- | --- | --- |
  | 0 | 00 | RESERVED |
  | 0 | 01 | B |
  | 0 | 10 | H |
  | 0 | 11 | RESERVED |
  | 1 | 00 | S |
  | 1 | 01 | RESERVED |
  | 1 | 1x | RESERVED |
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.
- **`<Tb>`**: Is the size specifier, encoded in "(tszh :: tszl)":

  | tszh | tszl | \<Tb\> |
  | --- | --- | --- |
  | 0 | 00 | RESERVED |
  | 0 | 01 | H |
  | 0 | 10 | S |
  | 0 | 11 | RESERVED |
  | 1 | 00 | D |
  | 1 | 01 | RESERVED |
  | 1 | 1x | RESERVED |

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let operand1 : bits(VL) = Z{}(n);
var result : bits(VL);
let halfesize : integer{} = esize DIV 2;

for e = 0 to elements-1 do
    let element1 : integer = SInt(operand1[e*:esize]);
    let res : bits(halfesize) = UnsignedSat{halfesize}(element1);
    result[(2*e + 0)*:halfesize] = res;
    result[(2*e + 1)*:halfesize] = Zeros{halfesize};

end;
Z{VL}(d) = result;
```
