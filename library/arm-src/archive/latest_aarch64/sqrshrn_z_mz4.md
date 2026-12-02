# SQRSHRN — Multi-vector signed saturating rounding shift right narrow by immediate to interleaved integer

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqrshrn_z_mz4.html)

This instruction shifts right by an immediate value the signed integer value in each element of the four source vectors, and places the four-way interleaved rounded results in the quarter-width destination elements. Each result element is saturated to the quarter-width N-bit element's signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1. The immediate shift amount is an unsigned value in the range 1 to number of bits per source element.

This instruction is unpredicated.

### SME2 class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..13 | 12..11 | 10 | 9..7 | 6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | tsize | 1 | imm5 | 110 | 11 | 1 (N) | Zn | 0 (op) | 0 (U) | Zd |

#### Encoding

```asm
SQRSHRN <Zd>.<T>, { <Zn1>.<Tb>-<Zn4>.<Tb> }, #<const>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
if tsize == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << HighestSetBitNZ(tsize);
let n : integer = UInt(Zn::'00');
let d : integer = UInt(Zd);
let shift : integer = 8 * esize - UInt(tsize::imm5);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "tsize":

  | tsize | \<T\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | B |
  | 1x | H |
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 4.
- **`<Tb>`**: Is the size specifier, encoded in "tsize":

  | tsize | \<Tb\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | S |
  | 1x | D |
- **`<Zn4>`**: Is the name of the fourth scalable vector register of the source multi-vector group, encoded as "Zn" times 4 plus 3.
- **`<const>`**: Is the immediate shift amount, in the range 1 to number of bits per source element, encoded in "tsize:imm5".

## Operation

```asl
CheckStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV (4 * esize);
var result : bits(VL);

for e = 0 to elements-1 do
    for i = 0 to 3 do
        let operand : bits(VL) = Z{VL}(n+i);
        let element : bits(4 * esize) = operand[e*:(4 * esize)];
        let res : integer = (SInt(element) + 1 << (shift-1)) >> shift;
        result[(4*e + i)*:esize] = SignedSat{esize}(res);
    end;
end;

Z{VL}(d) = result;
```
