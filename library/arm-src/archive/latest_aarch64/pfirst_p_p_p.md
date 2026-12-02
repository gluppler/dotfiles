# PFIRST — Set the First active predicate element to true

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/pfirst_p_p_p.html)

This instruction sets the First active element in the destination predicate to true, otherwise elements from the source predicate are passed through unchanged. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21..20 | 19..16 | 15..14 | 13..11 | 10..9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | 0 (op) | 1 (S) | 01 | 1000 | 11 | 000 | 00 | Pg | 0 | Pdn |

#### Encoding

```asm
PFIRST <Pdn>.B, <Pg>, <Pdn>.B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8;
let g : integer = UInt(Pg);
let dn : integer = UInt(Pdn);
```

## Assembler Symbols

- **`<Pdn>`**: Is the name of the source and destination scalable predicate register, encoded in the "Pdn" field.
- **`<Pg>`**: Is the name of the governing scalable predicate register, encoded in the "Pg" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let mask : bits(PL) = P{}(g);
var result : bits(PL) = P{}(dn);
var first : integer = -1;
let psize : integer{} = esize DIV 8;

for e = 0 to elements-1 do
    if ActivePredicateElement{PL}(mask, e, esize) && first == -1 then
        first = e;
    end;
end;

if first >= 0 then
    result[first*:psize] = ZeroExtend{psize}('1');
end;

PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, esize);
P{PL}(dn) = result;
```

## Operational information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the NZCV condition flags written by this instruction might be significantly delayed.
