# FEXPA — Floating-point exponential accelerator

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fexpa_z_z.html)

This instruction calculates an exponentiation acceleration operation on each floating-point element in the source vector, where the result sign is zero, the result exponent field is copied from a set of significant bits of the input fraction, and the result fraction is inserted from a lookup table indexed by the least-significant input fraction bits, and returns each result in the corresponding element of the destination vector.

This instruction is fully defined by its bit-manipulation semantics, does not generate floating-point exceptions, and does not guarantee NaN propagation.

For double-precision variants, the result element exponent is copied from the source element bits\<16:6\>, and the result fraction is set based on the source element to the rounded value of 2<sup>52</sup> × (2<sup>bits\<5:0\>/64</sup> - 1).

For single-precision variants, the result element exponent is copied from the source element bits\<13:6\>, and the result fraction is set based on the source element to the rounded value of 2<sup>23</sup> × (2<sup>bits\<5:0\>/64</sup> - 1).

For half-precision variants, the result element exponent is copied from the source element bits\<9:5\>, and the result fraction is set based on the source element to the rounded value of 2<sup>10</sup> × (2<sup>bits\<4:0\>/32</sup> - 1).

This instruction is unpredicated.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled, or FEAT_SSVE_FEXPA is implemented.

> #### Note
>
> For a double-precision input value x in the range 70,368,744,177,655 <= x < 70,368,744,179,711, the operation performed by this instruction is equivalent to calculating 2<sup>x-70,368,744,178,687</sup>.
>
> For a single-precision input value x in the range 131,073 <= x < 131,327, the operation performed by this instruction is equivalent to calculating 2<sup>x-131,199</sup>.
>
> For a half-precision input value x in the range 33 <= x < 63, the operation performed by this instruction is equivalent to calculating 2<sup>x-47</sup>.

### SVE class (FEAT_SVE || FEAT_SSVE_FEXPA)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | size | 1 | 00000 (opc) | 1011 | 10 | Zn | Zd |

#### Encoding

```asm
FEXPA <Zd>.<T>, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SSVE_FEXPA) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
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
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.

## Operation

```asl
if IsFeatureImplemented(FEAT_SSVE_FEXPA) then
    CheckSVEEnabled();
else
    CheckNonStreamingSVEEnabled();
end;
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let operand : bits(VL) = Z{}(n);
var result : bits(VL);

for e = 0 to elements-1 do
    let element : bits(esize) = operand[e*:esize];
    result[e*:esize] = FPExpA{esize}(element);
end;

Z{VL}(d) = result;
```
