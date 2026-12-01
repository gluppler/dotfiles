# SUNPK — Unpack and sign-extend multi-vector elements

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sunpk_mz_z.html)

This instruction unpacks and sign-extends elements from one or two source vectors, and writes the sign-extended values into the double-width elements of two or four destination vectors. This instruction is unpredicated.

It has encodings from 2 classes: Two registers and Four registers

### Two registers class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21 | 20..18 | 17..16 | 15..10 | 9..5 | 4..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | size | 1 | 001 | 01 | 111000 | Zn | Zd | 0 (U) |

#### Encoding

```asm
SUNPK { <Zd1>.<T>-<Zd2>.<T> }, <Zn>.<Tb>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd::'0');
let nreg : integer{} = 2;
let unsigned : boolean = FALSE;
```

### Four registers class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21 | 20..18 | 17..16 | 15..10 | 9..6 | 5 | 4..2 | 1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | size | 1 | 101 | 01 | 111000 | Zn | 0 | Zd | 0 | 0 (U) |

#### Encoding

```asm
SUNPK { <Zd1>.<T>-<Zd4>.<T> }, { <Zn1>.<Tb>-<Zn2>.<Tb> }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Zn::'0');
let d : integer = UInt(Zd::'00');
let nreg : integer{} = 4;
let unsigned : boolean = FALSE;
```

## Assembler Symbols

- **`<Zd1>`**: For the "Two registers" variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as "Zd" times 2.
- **`<Zd1>`**: For the "Four registers" variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as "Zd" times 4.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Zd2>`**: Is the name of the second scalable vector register of the destination multi-vector group, encoded as "Zd" times 2 plus 1.
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.
- **`<Tb>`**: Is the size specifier, encoded in "size":

  | size | \<Tb\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | B |
  | 10 | H |
  | 11 | S |
- **`<Zd4>`**: Is the name of the fourth scalable vector register of the destination multi-vector group, encoded as "Zd" times 4 plus 3.
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 2.
- **`<Zn2>`**: Is the name of the second scalable vector register of the source multi-vector group, encoded as "Zn" times 2 plus 1.

## Operation

```asl
CheckStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let hsize : integer{} = esize DIV 2;
let sreg : integer = nreg DIV 2;
var results : array [[4]] of bits(VL);

for r = 0 to sreg-1 do
    let operand : bits(VL) = Z{VL}(n+r);
    for i = 0 to 1 do
        for e = 0 to elements-1 do
            let element : bits(hsize) = operand[(i*elements + e)*:hsize];
            results[[2*r+i]][e*:esize] = Extend{esize}(element, unsigned);
        end;
    end;
end;

for r = 0 to nreg-1 do
    Z{VL}(d+r) = results[[r]];
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
