# BLR — Branch with link to register

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/blr.html)

This instruction calls a subroutine at an address in a register, setting register X30 to PC+4. This instruction provides a hint that this is a subroutine call.

| 31..29 | 28..26 | 25 | 24 | 23 | 22..21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 1 | 0 (Z) | 0 | 01 (op) | 11111 (op2) | 0000 | 0 (A) | 0 (M) | Rn | 00000 (Rm) |

#### Encoding

```asm
BLR <Xn>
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
if IsFeatureImplemented(FEAT_GCS) && GCSPCREnabled(PSTATE.EL) then
    AddGCSRecord(PC64() + 4);
end;

// Value in BTypeNext will be used to set PSTATE.BTYPE
BTypeNext = '10';

X{64}(30) = PC64() + 4;

let branch_conditional : boolean = FALSE;
BranchTo{64}(target, BranchType_INDCALL, branch_conditional);
```
