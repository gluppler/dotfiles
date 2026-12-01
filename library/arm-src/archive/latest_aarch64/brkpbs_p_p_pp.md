# BRKPBS — Break before first true condition, propagating from previous partition and setting the condition flags

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/brkpbs_p_p_pp.html)

This instruction breaks before first true condition, propagating from previous partition, and sets the condition flags. If the Last active element of the first source predicate is false, then the destination predicate is set to all-false. Otherwise, the destination predicate elements up to but not including the First active and true source element are set to true, then the subsequent elements are set to false. Inactive elements in the destination predicate register are set to zero. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

### Setting the condition flags class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21..20 | 19..16 | 15..14 | 13..10 | 9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | 0 (op) | 1 (S) | 00 | Pm | 11 | Pg | 0 | Pn | 1 (B) | Pd |

#### Encoding

```asm
BRKPBS <Pd>.B, <Pg>/Z, <Pn>.B, <Pm>.B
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
var last : boolean = (LastActive{PL}(mask, operand1, 8) == '1');

for e = 0 to elements-1 do
    if ActivePredicateElement{PL}(mask, e, 8) then
        last = last && (!ActivePredicateElement{PL}(operand2, e, 8));
        let pbit : bit = if last then '1' else '0';
        result[e*:1] = ZeroExtend{1}(pbit);
    else
        result[e*:1] = ZeroExtend{1}('0');
    end;
end;

if setflags then
    PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, esize);
end;
P{PL}(d) = result;
```

## Operational information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the NZCV condition flags written by this instruction might be significantly delayed.
