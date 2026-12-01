# CSINV — Conditional select invert

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/csinv.html)

This instruction returns, in the destination register, the value of the first source register if the condition is TRUE, and otherwise returns the bitwise inversion value of the second source register.

This instruction is used by the aliases [CINV](cinv_csinv.md), and [CSETM](csetm_csinv.md).

| 31 | 30 | 29 | 28..21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1 (op) | 0 (S) | 11010100 | Rm | cond | 0 | 0 (o2) | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
CSINV <Wd>, <Wn>, <Wm>, <cond>
```

#### 64-bit encoding (sf == 1)

```asm
CSINV <Xd>, <Xn>, <Xm>, <cond>
```

#### Decode (all encodings)

```asl
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let datasize : integer{} = 32 << UInt(sf);
let condition : bits(4) = cond;
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<cond>`**: Is one of the standard conditions, encoded in the standard way, and encoded in "cond":

  | cond | \<cond\> |
  | --- | --- |
  | 0000 | EQ |
  | 0001 | NE |
  | 0010 | CS\|HS |
  | 0011 | CC\|LO |
  | 0100 | MI |
  | 0101 | PL |
  | 0110 | VS |
  | 0111 | VC |
  | 1000 | HI |
  | 1001 | LS |
  | 1010 | GE |
  | 1011 | LT |
  | 1100 | GT |
  | 1101 | LE |
  | 1110 | AL |
  | 1111 | NV |
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register, encoded in the "Rm" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [CINV](cinv_csinv.md) | `Rm != '11111' && Rn != '11111' && !(cond IN {'111x'}) && Rn == Rm` |
| [CSETM](csetm_csinv.md) | `Rm == '11111' && Rn == '11111' && !(cond IN {'111x'})` |

## Operation

```asl
var result : bits(datasize);
if ConditionHolds(condition) then
    result = X{datasize}(n);
else
    result = NOT X{datasize}(m);
end;

X{datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
