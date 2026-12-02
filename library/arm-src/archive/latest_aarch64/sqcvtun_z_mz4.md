# SQCVTUN — Multi-vector signed saturating extract narrow to interleaved unsigned integer

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqcvtun_z_mz4.html)

This instruction saturates the signed integer value in each element of the four source vectors to unsigned integer value that is quarter the original source element width, and places the four-way interleaved results in the quarter-width destination elements.

This instruction is unpredicated.

### SME2 class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23 | 22 | 21 | 20..18 | 17..16 | 15..10 | 9..7 | 6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | sz | 1 (op) | 1 | 100 | 11 | 111000 | Zn | 1 (N) | 0 (U) | Zd |

#### Encoding

```asm
SQCVTUN <Zd>.<T>, { <Zn1>.<Tb>-<Zn4>.<Tb> }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(sz);
let n : integer = UInt(Zn::'00');
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "sz":

  | sz | \<T\> |
  | --- | --- |
  | 0 | B |
  | 1 | H |
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 4.
- **`<Tb>`**: Is the size specifier, encoded in "sz":

  | sz | \<Tb\> |
  | --- | --- |
  | 0 | S |
  | 1 | D |
- **`<Zn4>`**: Is the name of the fourth scalable vector register of the source multi-vector group, encoded as "Zn" times 4 plus 3.

## Operation

```asl
CheckStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV (4 * esize);
var result : bits(VL);

for e = 0 to elements-1 do
    for i = 0 to 3 do
        let operand : bits(VL) = Z{VL}(n+i);
        let element : integer = SInt(operand[e*:(4 * esize)]);
        result[(4*e + i)*:esize] = UnsignedSat{esize}(element);
    end;
end;

Z{VL}(d) = result;
```
