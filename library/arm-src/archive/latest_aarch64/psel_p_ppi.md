# PSEL — Predicate select between predicate register or all-false

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/psel_p_ppi.html)

This instruction places the contents of the first source predicate register into the destination predicate register if the indexed element of the second source predicate is true, otherwise it sets the destination predicate to all-false. The indexed element is determined by the sum of a general-purpose index register and an immediate, modulo the number of elements. This instruction does not set the condition flags. For programmer convenience, an assembler must also accept predicate-as-counter register names for the destination predicate register and the first source predicate register.

### SVE2 class (FEAT_SME || FEAT_SVE2p1)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..18 | 17..16 | 15..14 | 13..10 | 9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | i1 | tszh | 1 | tszl | Rv | 01 | Pn | 0 (S) | Pm | 0 | Pd |

#### Encoding

```asm
PSEL <Pd>, <Pn>, <Pm>.<T>[<Wv>, <imm>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME) && !IsFeatureImplemented(FEAT_SVE2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let imm5 : bits(5) = i1::tszh::tszl;
var esize : integer;
var imm : integer;
case tszh::tszl of
    when '0000' => EndOfDecode(Decode_UNDEF);
    when '1000' => esize = 64;  imm = UInt(imm5[4]);
    when 'x100' => esize = 32;  imm = UInt(imm5[4:3]);
    when 'xx10' => esize = 16;  imm = UInt(imm5[4:2]);
    when 'xxx1' => esize = 8;   imm = UInt(imm5[4:1]);
end;
let n : integer = UInt(Pn);
let m : integer = UInt(Pm);
let d : integer = UInt(Pd);
let v : integer = UInt('011'::Rv);
```

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.
- **`<Pn>`**: Is the name of the first source scalable predicate register, encoded in the "Pn" field.
- **`<Pm>`**: Is the name of the second source scalable predicate register, encoded in the "Pm" field.
- **`<T>`**: Is the size specifier, encoded in "(tszh :: tszl)":

  | tszh | tszl | \<T\> |
  | --- | --- | --- |
  | 0 | 000 | RESERVED |
  | x | xx1 | B |
  | x | x10 | H |
  | x | 100 | S |
  | 1 | 000 | D |
- **`<Wv>`**: Is the 32-bit name of the vector select register W12-W15, encoded as "Rv" plus 12.
- **`<imm>`**: Is the element index, in the range 0 to one less than the number of vector elements in a 128-bit vector register, encoded in "i1:tszh:tszl".

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let operand1 : bits(PL) = P{}(n);
let operand2 : bits(PL) = P{}(m);
let idx : bits(32) = X{}(v);
let element : integer = (UInt(idx) + imm) MOD elements;
var result : bits(PL);

if ActivePredicateElement{PL}(operand2, element, esize) then
    result = operand1;
else
    result = Zeros{PL};
end;

P{PL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
