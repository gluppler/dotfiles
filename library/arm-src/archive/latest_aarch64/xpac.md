# XPACD, XPACI, XPACLRI — Strip Pointer Authentication Code

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/xpac.html)

This instruction removes the Pointer Authentication Code from an address. The address is in the specified general-purpose register for `XPACI` and `XPACD`, and is in LR for `XPACLRI`.

The `XPACD` instruction is used for data addresses, and `XPACI` and `XPACLRI` are used for instruction addresses.

It has encodings from 2 classes: Integer and System

### Integer class (FEAT_PAuth)

| 31 | 30 | 29 | 28..21 | 20..16 | 15..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 1 | 0 (S) | 11010110 | 00001 (opcode2) | 01000 | D | 11111 (Rn) | Rd |

#### XPACD encoding (D == 1)

```asm
XPACD <Xd>
```

#### XPACI encoding (D == 0)

```asm
XPACI <Xd>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let data : boolean = D == '1';
```

### System class (FEAT_PAuth)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0000 (CRm) | 111 (op2) | 11111 |

#### Encoding

```asm
XPACLRI
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_NOP); end;

let d : integer{} = 30;
let data : boolean = FALSE;
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.

## Operation

```asl
X{64}(d) = Strip(X{64}(d), data);
```
