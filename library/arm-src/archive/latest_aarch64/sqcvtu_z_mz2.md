# SQCVTU (two registers) — Multi-vector signed 32-bit integer saturating extract narrow to unsigned 16-bit integer

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqcvtu_z_mz2.html)

This instruction saturates the signed 32-bit integer value in each element of the two source vectors to unsigned integer value that is half the original source element width, and places the 16-bit results in the half-width destination elements.

This instruction is unpredicated.

### SME2 class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23 | 22 | 21 | 20..18 | 17..16 | 15..10 | 9..6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | 0 | 1 (op) | 1 | 000 | 11 | 111000 | Zn | 0 (U) | Zd |

#### Encoding

```asm
SQCVTU <Zd>.H, { <Zn1>.S-<Zn2>.S }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 16;
let n : integer = UInt(Zn::'0');
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 2.
- **`<Zn2>`**: Is the name of the second scalable vector register of the source multi-vector group, encoded as "Zn" times 2 plus 1.

## Operation

```asl
CheckStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV (2 * esize);
var result : bits(VL);

for r = 0 to 1 do
    let operand : bits(VL) = Z{VL}(n+r);
    for e = 0 to elements-1 do
        let element : integer = SInt(operand[e*:(2 * esize)]);
        result[(r*elements + e)*:esize] = UnsignedSat{esize}(element);
    end;
end;

Z{VL}(d) = result;
```
