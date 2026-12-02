# RET — Return from subroutine

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ret.html)

This instruction branches unconditionally to an address in a register. This instruction provides a hint that this is a subroutine return.

| 31..29 | 28..26 | 25 | 24 | 23 | 22..21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 1 | 0 (Z) | 0 | 10 (op) | 11111 (op2) | 0000 | 0 (A) | 0 (M) | Rn | 00000 (Rm) |

#### Encoding

```asm
RET {<Xn>}
```

#### Decode

```asl
let n : integer{} = UInt(Rn);
```

## Assembler Symbols

- **`<Xn>`**: Is the 64-bit name of the general-purpose register holding the address to be branched to, encoded in the "Rn" field. Defaults to X30 if absent.

## Operation

```asl
var target : bits(64) = X{}(n);
if IsFeatureImplemented(FEAT_GCS) && GCSPCREnabled(PSTATE.EL) then
    target = LoadCheckGCSRecord(target, GCSInstType_PRET);
    SetCurrentGCSPointer(GetCurrentGCSPointer() + 8);
end;

// Value in BTypeNext will be used to set PSTATE.BTYPE
BTypeNext = '00';

let branch_conditional : boolean = FALSE;
BranchTo{64}(target, BranchType_RET, branch_conditional);
```
