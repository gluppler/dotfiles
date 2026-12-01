# BRAA, BRAAZ, BRAB, BRABZ — Branch to register, with pointer authentication

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bra.html)

This instruction authenticates the address in the general-purpose register that is specified by \<Xn\>, using a modifier and the specified key, and branches to the authenticated address.

The modifier is:

- In the general-purpose register or stack pointer that is specified by \<Xm|SP\>, for `BRAA` and `BRAB`.
- The value zero, for `BRAAZ` and `BRABZ`.

Key A is used for `BRAA` and `BRAAZ`. Key B is used for `BRAB` and `BRABZ`.

If the authentication passes, the PE continues execution at the target of the branch. For information on behavior if the authentication fails, see *Faulting on pointer authentication*.

The authenticated address is not written back to the general-purpose register.

This instruction provides a hint that this is not a subroutine call or return.

### Integer class (FEAT_PAuth)

| 31..25 | 24 | 23 | 22..21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1101011 | Z | 0 | 00 (op) | 11111 (op2) | 0000 | 1 (A) | M | Rn | Rm |

#### Key A, register modifier encoding (Z == 1 && M == 0)

```asm
BRAA <Xn>, <Xm|SP>
```

#### Key A, zero modifier encoding (Z == 0 && M == 0 && Rm == 11111)

```asm
BRAAZ <Xn>
```

#### Key B, register modifier encoding (Z == 1 && M == 1)

```asm
BRAB <Xn>, <Xm|SP>
```

#### Key B, zero modifier encoding (Z == 0 && M == 1 && Rm == 11111)

```asm
BRABZ <Xn>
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
