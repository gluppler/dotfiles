# PEXT (predicate pair) — Predicate extract pair from predicate-as-counter

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/pext_pp_rr.html)

This instruction converts the source predicate-as-counter into a four register wide predicate-as-mask, and copies the two portions of the mask value selected by the portion index to the two destination predicate registers. A portion corresponds to a one predicate register fraction of the wider predicate-as-mask value.

### SVE2 class (FEAT_SME2 || FEAT_SVE2p1)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..14 | 13..11 | 10..9 | 8 | 7..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | size | 1 | 00000 | 01 | 110 | 10 | i1 | PNn | 1 | Pd |

#### Encoding

```asm
PEXT { <Pd1>.<T>, <Pd2>.<T> }, <PNn>[<imm>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt('1'::PNn);
let d0 : integer = UInt(Pd);
let d1 : integer = (UInt(Pd) + 1) MOD 16;
let part : integer = UInt(i1);
```

## Assembler Symbols

- **`<Pd1>`**: Is the name of the first destination scalable predicate register, encoded in the "Pd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Pd2>`**: Is the name of the second destination scalable predicate register, encoded in the "Pd" field.
- **`<PNn>`**: Is the name of the first source scalable predicate register PN8-PN15, with predicate-as-counter encoding, encoded as "PNn" plus 8.
- **`<imm>`**: Is the portion index, in the range 0 to 1, encoded in the "i1" field.

## Operation

```asl
if IsFeatureImplemented(FEAT_SVE2p1) then CheckSVEEnabled(); else CheckStreamingSVEEnabled(); end;
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let pred : bits(PL) = P{}(n);
let mask : bits(PL*4) = CounterToPredicate{}(pred[15:0]);
var result0 : bits(PL);
var result1 : bits(PL);
let psize : integer{} = esize DIV 8;

for e = 0 to elements-1 do
    let pbit : bit = PredicateElement{PL*4}(mask, part * 2 * elements + e, esize);
    result0[e*:psize] = ZeroExtend{psize}(pbit);
end;

for e = 0 to elements-1 do
    let pbit : bit = PredicateElement{PL*4}(mask, part * 2 * elements + elements + e, esize);
    result1[e*:psize] = ZeroExtend{psize}(pbit);
end;

P{PL}(d0) = result0;
P{PL}(d1) = result1;
```
