# BRKN — Propagate break to next partition

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/brkn_p_p_pp.html)

This instruction propagates break to next partition. If the Last active element of the first source predicate is false, then the destination predicate is set to all-false. Otherwise, the destination and second source predicates are left unchanged. This instruction does not set the condition flags.

### Not setting the condition flags class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21..20 | 19..16 | 15..14 | 13..10 | 9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | 0 | 0 (S) | 01 | 1000 | 01 | Pg | 0 | Pn | 0 | Pdm |

#### Encoding

```asm
BRKN <Pdm>.B, <Pg>/Z, <Pn>.B, <Pdm>.B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let g : integer = UInt(Pg);
let n : integer = UInt(Pn);
let dm : integer = UInt(Pdm);
let setflags : boolean = FALSE;
```

## Assembler Symbols

- **`<Pdm>`**: Is the name of the second source and destination scalable predicate register, encoded in the "Pdm" field.
- **`<Pg>`**: Is the name of the governing scalable predicate register, encoded in the "Pg" field.
- **`<Pn>`**: Is the name of the first source scalable predicate register, encoded in the "Pn" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let mask : bits(PL) = P{}(g);
let operand1 : bits(PL) = P{}(n);
let operand2 : bits(PL) = P{}(dm);
var result : bits(PL);

if LastActive{PL}(mask, operand1, 8) == '1' then
    result = operand2;
else
    result = Zeros{PL};
end;

if setflags then
    PSTATE.[N,Z,C,V] = PredTest{PL}(Ones{PL}, result, 8);
end;
P{PL}(dm) = result;
```
