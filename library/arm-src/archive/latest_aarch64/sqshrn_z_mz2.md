# SQSHRN — Signed saturating shift right narrow by immediate to interleaved integer

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqshrn_z_mz2.html)

This instruction shifts right by an immediate value the signed integer value in each element of the two source vectors, and places the two-way interleaved truncated results in the half-width destination elements. Each result element is saturated to the half-width N-bit element's signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1. The immediate shift amount is an unsigned value in the range 1 to number of bits per destination element.

This instruction is unpredicated.

### SVE2 class (FEAT_SVE2p3 || FEAT_SME2p3)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..19 | 18..16 | 15 | 14 | 13 | 12 | 11 | 10 | 9..6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | 1 | 0 (op0) | 1 | tsize | imm3 | 0 | 0 | 0 (op1) | 0 (U) | 0 (R) | 0 | Zn | 0 | Zd |

#### Encoding

```asm
SQSHRN <Zd>.<T>, { <Zn1>.<Tb>-<Zn2>.<Tb> }, #<const>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p3) && !IsFeatureImplemented(FEAT_SME2p3) then
    EndOfDecode(Decode_UNDEF);
end;
if tsize == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << HighestSetBitNZ(tsize);
let n : integer = UInt(Zn::'0');
let d : integer = UInt(Zd);
let shift : integer = (2 * esize) - UInt(tsize::imm3);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "tsize":

  | tsize | \<T\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | B |
  | 1x | H |
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 2.
- **`<Tb>`**: Is the size specifier, encoded in "tsize":

  | tsize | \<Tb\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | H |
  | 1x | S |
- **`<Zn2>`**: Is the name of the second scalable vector register of the source multi-vector group, encoded as "Zn" times 2 plus 1.
- **`<const>`**: Is the immediate shift amount, in the range 1 to number of bits per element, encoded in the "tsize:imm3" fields.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV (2 * esize);
var result : bits(VL);

for e = 0 to elements-1 do
    for i = 0 to 1 do
        let operand : bits(VL) = Z{}(n+i);
        let element : bits(2*esize) = operand[e*:(2*esize)];
        let res : integer = SInt(element) >> shift;
        result[(2*e + i)*:esize] = SignedSat{esize}(res);
    end;
end;

Z{VL}(d) = result;
```
