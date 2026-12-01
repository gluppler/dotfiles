# BLRAA, BLRAAZ, BLRAB, BLRABZ — Branch with link to register, with pointer authentication

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/blra.html)

This instruction authenticates the address in the general-purpose register that is specified by \<Xn\>, using a modifier and the specified key, and calls a subroutine at the authenticated address, setting register X30 to PC+4.

The modifier is:

- In the general-purpose register or stack pointer that is specified by \<Xm|SP\>, for `BLRAA` and `BLRAB`.
- The value zero, for `BLRAAZ` and `BLRABZ`.

Key A is used for `BLRAA` and `BLRAAZ`. Key B is used for `BLRAB` and `BLRABZ`.

If the authentication passes, the PE continues execution at the target of the branch. For information on behavior if the authentication fails, see *Faulting on pointer authentication*.

The authenticated address is not written back to the general-purpose register.

This instruction provides a hint that this is a subroutine call.

### Integer class (FEAT_PAuth)

| 31..25 | 24 | 23 | 22..21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1101011 | Z | 0 | 01 (op) | 11111 (op2) | 0000 | 1 (A) | M | Rn | Rm |

#### Key A, register modifier encoding (Z == 1 && M == 0)

```asm
BLRAA <Xn>, <Xm|SP>
```

#### Key A, zero modifier encoding (Z == 0 && M == 0 && Rm == 11111)

```asm
BLRAAZ <Xn>
```

#### Key B, register modifier encoding (Z == 1 && M == 1)

```asm
BLRAB <Xn>, <Xm|SP>
```

#### Key B, zero modifier encoding (Z == 0 && M == 1 && Rm == 11111)

```asm
BLRABZ <Xn>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;

let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let use_key_a : boolean = (M == '0');
let source_is_sp : boolean = Z == '1' && m == 31;
let auth_then_branch : boolean = TRUE;
```

## Assembler Symbols

- **`<Xn>`**: Is the 64-bit name of the general-purpose register holding the address to be branched to, encoded in the "Rn" field.
- **`<Xm|SP>`**: Is the 64-bit name of the general-purpose source register or stack pointer holding the modifier, encoded in the "Rm" field.

## Operation

```asl
var target : bits(64) = X{}(n);
let modifier : bits(64) = if source_is_sp then SP{64}() else X{64}(m);

if use_key_a then
    target = AuthIA(target, modifier, auth_then_branch);
else
    target = AuthIB(target, modifier, auth_then_branch);
end;
if IsFeatureImplemented(FEAT_GCS) && GCSPCREnabled(PSTATE.EL) then
    AddGCSRecord(PC64() + 4);
end;

// Value in BTypeNext will be used to set PSTATE.BTYPE
BTypeNext = '10';

X{64}(30) = PC64() + 4;

let branch_conditional : boolean = FALSE;
BranchTo{64}(target, BranchType_INDCALL, branch_conditional);
```
