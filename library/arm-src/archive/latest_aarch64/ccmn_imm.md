# CCMN (immediate) — Conditional compare negative (immediate)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ccmn_imm.html)

This instruction sets the value of the condition flags to the result of the comparison of a register value and a negated immediate value if the condition is TRUE, and an immediate value otherwise.

| 31 | 30 | 29 | 28..21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 (op) | 1 (S) | 11010010 | imm5 | cond | 1 | 0 (o2) | Rn | 0 (o3) | nzcv |

#### 32-bit encoding (sf == 0)

```asm
CCMN <Wn>, #<imm>, #<nzcv>, <cond>
```

#### 64-bit encoding (sf == 1)

```asm
CCMN <Xn>, #<imm>, #<nzcv>, <cond>
```

#### Decode (all encodings)

```asl
let n : integer{} = UInt(Rn);
let datasize : integer{} = 32 << UInt(sf);
let condition : bits(4) = cond;
var flags : bits(4) = nzcv;
let imm : bits(datasize) = ZeroExtend{}(imm5);
```

## Assembler Symbols

- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<imm>`**: Is a five bit unsigned (positive) immediate encoded in the "imm5" field.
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
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

## Operation

```asl
if ConditionHolds(condition) then
    let operand1 : bits(datasize) = X{datasize}(n);
    let operand2 : bits(datasize) = imm;

    (-, flags) = AddWithCarry{datasize}(operand1, operand2, '0');
end;
PSTATE.[N,Z,C,V] = flags;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
