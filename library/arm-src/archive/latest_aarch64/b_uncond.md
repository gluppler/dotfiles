# B — Branch

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/b_uncond.html)

This instruction branches unconditionally to a label at a PC-relative offset. This instruction provides a hint that this is not a subroutine call or return.

| 31 | 30..29 | 28..26 | 25..0 |
| --- | --- | --- | --- |
| 0 (op) | 00 | 101 | imm26 |

#### Encoding

```asm
B <label>
```

#### Decode

```asl
let offset : bits(64) = SignExtend{}(imm26::'00');
```

## Assembler Symbols

- **`<label>`**: Is the program label to be unconditionally branched to. Its offset from the address of this instruction, in the range +/-128MB, is encoded as "imm26" times 4.

## Operation

```asl
let branch_conditional : boolean = FALSE;
BranchTo{64}(PC64() + offset, BranchType_DIR, branch_conditional);
```
