# ORRS — Bitwise inclusive OR predicates, setting the condition flags

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/orrs_p_p_pp.html)

This instruction performs a bitwise inclusive OR between the Active elements of the first source predicate and the corresponding elements of the second source predicate, and places the results in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

This instruction is used by the alias [MOVS (unpredicated)](movs_orrs_p_p_pp.md).

### Setting the condition flags class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21..20 | 19..16 | 15..14 | 13..10 | 9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | 1 (op) | 1 (S) | 00 | Pm | 01 | Pg | 0 (o2) | Pn | 0 (o3) | Pd |

#### Encoding

```asm
ORRS <Pd>.B, <Pg>/Z, <Pn>.B, <Pm>.B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8;
let g : integer = UInt(Pg);
let n : integer = UInt(Pn);
let m : integer = UInt(Pm);
let d : integer = UInt(Pd);
let setflags : boolean = TRUE;
```

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.
- **`<Pg>`**: Is the name of the governing scalable predicate register, encoded in the "Pg" field.
- **`<Pn>`**: Is the name of the first source scalable predicate register, encoded in the "Pn" field.
- **`<Pm>`**: Is the name of the second source scalable predicate register, encoded in the "Pm" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [MOVS (unpredicated)](movs_orrs_p_p_pp.md) | `S == '1' && Pn == Pm && Pm == Pg` |

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let mask : bits(PL) = P{}(g);
let operand1 : bits(PL) = P{}(n);
let operand2 : bits(PL) = P{}(m);
var result : bits(PL);
let psize : integer{} = esize DIV 8;

for e = 0 to elements-1 do
    let element1 : bit = PredicateElement{PL}(operand1, e, esize);
    let element2 : bit = PredicateElement{PL}(operand2, e, esize);
    if ActivePredicateElement{PL}(mask, e, esize) then
        result[e*:psize] = ZeroExtend{psize}(element1 OR element2);
    else
        result[e*:psize] = ZeroExtend{psize}('0');
    end;
end;

if setflags then
    PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, esize);
end;
P{PL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the NZCV condition flags written by this instruction might be significantly delayed.
