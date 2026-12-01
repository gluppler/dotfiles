# BR — Branch to register

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/br.html)

This instruction branches unconditionally to an address in a register. This instruction provides a hint that this is not a subroutine call or return.

| 31..29 | 28..26 | 25 | 24 | 23 | 22..21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 1 | 0 (Z) | 0 | 00 (op) | 11111 (op2) | 0000 | 0 (A) | 0 (M) | Rn | 00000 (Rm) |

#### Encoding

```asm
BR <Xn>
```

#### Decode

```asl
let n : integer{} = UInt(Rn);
```

## Assembler Symbols

- **`<Xn>`**: Is the 64-bit name of the general-purpose register holding the address to be branched to, encoded in the "Rn" field.

## Operation

```asl
let target : bits(64) = X{}(n);
// Value in BTypeNext will be used to set PSTATE.BTYPE
if InGuardedPage then
    if n == 16 || n == 17 then
        BTypeNext = '01';
    else
        BTypeNext = '11';
    end;
else
    BTypeNext = '01';
end;

let branch_conditional : boolean = FALSE;
BranchTo{64}(target, BranchType_INDIR, branch_conditional);
```
