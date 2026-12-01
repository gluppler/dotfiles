# BC.cond — Branch consistent conditionally

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bc_cond.html)

This instruction branches conditionally to a label at a PC-relative offset, with a hint that this branch is very unlikely to change direction. This instruction provides a hint that this is not a subroutine call or return.

### 19-bit signed PC-relative branch offset class (FEAT_HBC)

| 31..29 | 28..26 | 25..24 | 23..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- |
| 010 | 101 | 00 | imm19 | 1 (o0) | cond |

#### Encoding

```asm
BC.<cond> <label>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_HBC) then EndOfDecode(Decode_UNDEF); end;
let offset : bits(64) = SignExtend{}(imm19::'00');
let condition : bits(4) = cond;
```

## Assembler Symbols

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
- **`<label>`**: Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range +/-1MB, is encoded as "imm19" times 4.

## Operation

```asl
let branch_conditional : boolean = TRUE;
if ConditionHolds(condition) then
    BranchTo{64}(PC64() + offset, BranchType_DIR, branch_conditional);
else
    BranchNotTaken(BranchType_DIR, branch_conditional);
end;
```
