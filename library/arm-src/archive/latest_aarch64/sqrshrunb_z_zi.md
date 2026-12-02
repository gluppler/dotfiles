# SQRSHRUNB — Signed saturating rounding shift right narrow by immediate to unsigned integer (bottom)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqrshrunb_z_zi.html)

This instruction shifts each signed integer value in the source vector elements right by an immediate value, and places the rounded results in the even-numbered half-width destination elements, while setting the odd-numbered elements to zero. Each result element is saturated to the half-width N-bit element's unsigned integer range 0 to (2<sup>N</sup>)-1. The immediate shift amount is an unsigned value in the range 1 to number of bits per element. This instruction is unpredicated.

### SVE2 class (FEAT_SVE2 || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..19 | 18..16 | 15 | 14 | 13 | 12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | 0 | tszh | 1 | tszl | imm3 | 0 | 0 | 0 (op) | 0 (U) | 1 (R) | 0 (T) | Zn | Zd |

#### Encoding

```asm
SQRSHRUNB <Zd>.<T>, <Zn>.<Tb>, #<const>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let tsize : bits(3) = tszh::tszl;
if tsize == '000' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << HighestSetBitNZ(tsize);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let shift : integer = (2 * esize) - UInt(tsize::imm3);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "(tszh :: tszl)":

  | tszh | tszl | \<T\> |
  | --- | --- | --- |
  | 0 | 00 | RESERVED |
  | 0 | 01 | B |
  | 0 | 1x | H |
  | 1 | xx | S |
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.
- **`<Tb>`**: Is the size specifier, encoded in "(tszh :: tszl)":

  | tszh | tszl | \<Tb\> |
  | --- | --- | --- |
  | 0 | 00 | RESERVED |
  | 0 | 01 | H |
  | 0 | 1x | S |
  | 1 | xx | D |
- **`<const>`**: Is the immediate shift amount, in the range 1 to number of bits per element, encoded in "tszh:tszl:imm3".

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV (2 * esize);
let operand : bits(VL) = Z{}(n);
var result : bits(VL);
for e = 0 to elements-1 do
    let element : bits(2*esize) = operand[e*:(2*esize)];
    let res : integer = (SInt(element) + (1 << (shift-1))) >> shift;
    result[(2*e + 0)*:esize] = UnsignedSat{esize}(res);
    result[(2*e + 1)*:esize] = Zeros{esize};

end;
Z{VL}(d) = result;
```
