# PTRUE (predicate as counter) — Initialize predicate-as-counter to all active

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ptrue_pn_i.html)

This instruction sets the destination predicate as all Active elements, using the predicate-as-counter encoding.

### SVE2 class (FEAT_SME2 || FEAT_SVE2p1)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..14 | 13..11 | 10..5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | size | 1 | 00000 | 01 | 111 | 000000 | 1 | 0 | PNd |

#### Encoding

```asm
PTRUE <PNd>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let d : integer = UInt('1'::PNd);
```

## Assembler Symbols

- **`<PNd>`**: Is the name of the destination scalable predicate register PN8-PN15, with predicate-as-counter encoding, encoded as "PNd" plus 8.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |

## Operation

```asl
if IsFeatureImplemented(FEAT_SVE2p1) then CheckSVEEnabled(); else CheckStreamingSVEEnabled(); end;
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let result : bits(PL) = EncodePredCount{}(esize, elements, elements, FALSE);
P{PL}(d) = result;
```
