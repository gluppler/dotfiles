# CNTP (predicate as counter) — Set scalar to count from predicate-as-counter

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cntp_r_pn.html)

This instruction determines the number of true elements in the source predicate, up to the total number of elements in two or four vectors, and places the scalar result in the destination general-purpose register.

### SVE2 class (FEAT_SME2 || FEAT_SVE2p1)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..16 | 15..14 | 13..11 | 10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | size | 100 | 000 (opc) | 10 | 000 | vl | 1 | PNn | Rd |

#### Encoding

```asm
CNTP <Xd>, <PNn>.<T>, <vl>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(PNn);
let d : integer = UInt(Rd);
let width : integer = 2 << UInt(vl);
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the destination general-purpose register, encoded in the "Rd" field.
- **`<PNn>`**: Is the name of the source scalable predicate register, with predicate-as-counter encoding, encoded in the "PNn" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<vl>`**: Is the vl specifier, encoded in "vl":

  | vl | \<vl\> |
  | --- | --- |
  | 0 | VLx2 |
  | 1 | VLx4 |

## Operation

```asl
if IsFeatureImplemented(FEAT_SVE2p1) then CheckSVEEnabled(); else CheckStreamingSVEEnabled(); end;
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let pred : bits(PL) = P{}(n);
let mask : bits(PL*4) = CounterToPredicate{}(pred[15:0]);
var sum : bits(64) = Zeros{};
let maxelements : integer = elements * width;

for e = 0 to maxelements-1 do
    if ActivePredicateElement{PL*4}(mask, e, esize) then
        sum = sum + 1;
    end;
end;
X{64}(d) = sum;
```

## Operational information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
