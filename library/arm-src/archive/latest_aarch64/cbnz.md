# CBNZ — Compare and branch on nonzero

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cbnz.html)

This instruction compares the value in a register with zero, and conditionally branches to a label at a PC-relative offset if the comparison is not equal. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

| 31 | 30..25 | 24 | 23..5 | 4..0 |
| --- | --- | --- | --- | --- |
| sf | 011010 | 1 (op) | imm19 | Rt |

#### 32-bit encoding (sf == 0)

```asm
CBNZ <Wt>, <label>
```

#### 64-bit encoding (sf == 1)

```asm
CBNZ <Xt>, <label>
```

#### Decode (all encodings)

```asl
let t : integer = UInt(Rt);
let datasize : integer{} = 32 << UInt(sf);
let offset : bits(64) = SignExtend{}(imm19::'00');
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be tested, encoded in the "Rt" field.
- **`<label>`**: Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range +/-1MB, is encoded as "imm19" times 4.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be tested, encoded in the "Rt" field.

## Operation

```asl
let branch_conditional : boolean = TRUE;
let operand1 : bits(datasize) = X{datasize}(t);
if !IsZero(operand1) then
    BranchTo{64}(PC64() + offset, BranchType_DIR, branch_conditional);
else
    BranchNotTaken(BranchType_DIR, branch_conditional);
end;
```
