# SQCVTUN — Signed 32-bit integer saturating extract narrow to interleaved unsigned 16-bit integer

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqcvtun_z_mz2.html)

This instruction saturates the signed integer value in each element of the pair of source vectors to unsigned integer value that is half the original source element width, and places the two-way interleaved results in the half-width destination elements.

This instruction is unpredicated.

### SVE2 class (FEAT_SME2 || FEAT_SVE2p1)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..19 | 18..17 | 16 | 15 | 14..13 | 12..11 | 10 | 9..6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | 0 | 0 (tszh) | 1 | 10 (tszl) | 00 | 1 | 0 | 10 | 10 (opc) | 0 | Zn | 0 | Zd |

#### Encoding

```asm
SQCVTUN <Zd>.H, { <Zn1>.S-<Zn2>.S }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
    EndOfDecode(Decode_UNDEF);
end;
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
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV (2 * esize);
var result : bits(VL);

for e = 0 to elements-1 do
    for i = 0 to 1 do
        let operand : bits(VL) = Z{}(n+i);
        let element : integer = SInt(operand[e*:(2 * esize)]);
        result[(2*e + i)*:esize] = UnsignedSat{esize}(element);
    end;
end;

Z{VL}(d) = result;
```
