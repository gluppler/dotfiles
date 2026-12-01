# CCMN (register) — Conditional compare negative (register)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ccmn_reg.html)

This instruction sets the value of the condition flags to the result of the comparison of a register value and the inverse of another register value if the condition is TRUE, and an immediate value otherwise.

| 31 | 30 | 29 | 28..21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 (op) | 1 (S) | 11010010 | Rm | cond | 0 | 0 (o2) | Rn | 0 (o3) | nzcv |

#### 32-bit encoding (sf == 0)

```asm
CCMN <Wn>, <Wm>, #<nzcv>, <cond>
```

#### 64-bit encoding (sf == 1)

```asm
CCMN <Xn>, <Xm>, #<nzcv>, <cond>
```

#### Decode (all encodings)

```asl
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let datasize : integer{} = 32 << UInt(sf);
let condition : bits(4) = cond;
var flags : bits(4) = nzcv;
```

## Assembler Symbols

- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<nzcv>`**: Is the flag bit specifier, an immediate in the range 0 to 15, giving the alternative state for the 4-bit NZCV condition flags, encoded in the "nzcv" field.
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
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register, encoded in the "Rm" field.

## Operation

```asl
if ConditionHolds(condition) then
    let operand1 : bits(datasize) = X{datasize}(n);
    let operand2 : bits(datasize) = X{datasize}(m);

    (-, flags) = AddWithCarry{datasize}(operand1, operand2, '0');
end;
PSTATE.[N,Z,C,V] = flags;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
