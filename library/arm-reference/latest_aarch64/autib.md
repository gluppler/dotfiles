# AUTIB, AUTIB1716, AUTIBSP, AUTIBZ, AUTIZB — Authenticate instruction address, using key B

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/autib.html)

This instruction authenticates an instruction address, using a modifier and key B.

If the authentication passes, the upper bits of the address are restored to enable subsequent use of the address. For information on behavior if the authentication fails, see *Faulting on pointer authentication*.

The address is:

- In the general-purpose register that is specified by \<Xd\> for `AUTIB` and `AUTIZB`.
- In X17, for `AUTIB1716`.
- In X30, for `AUTIBSP` and `AUTIBZ`.

The modifier is:

- In the general-purpose register or stack pointer that is specified by \<Xn|SP\> for `AUTIB`.
- The value zero, for `AUTIZB` and `AUTIBZ`.
- In X16, for `AUTIB1716`.
- In SP, for `AUTIBSP`.

If *FEAT_PAuth_LR* is implemented and PSTATE.PACM is 1, then `AUTIB1716` and `AUTIBSP` include a second modifier that is:

- In X15, for `AUTIB1716`.
- In X16, for `AUTIBSP`.

It has encodings from 2 classes: Integer and System

### Integer class (FEAT_PAuth)

| 31 | 30 | 29 | 28..21 | 20..16 | 15..14 | 13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 1 | 0 (S) | 11010110 | 00001 (opcode2) | 00 | Z | 101 | Rn | Rd |

#### AUTIB encoding (Z == 0)

```asm
AUTIB <Xd>, <Xn|SP>
```

#### AUTIZB encoding (Z == 1 && Rn == 11111)

```asm
AUTIZB <Xd>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;

let d : integer = UInt(Rd);
let n : integer = UInt(Rn);
let source_is_sp : boolean = Z == '0' && n == 31;
let autib1716 : boolean = FALSE;
let auth_combined : boolean = FALSE;
```

### System class (FEAT_PAuth)

| 31..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- |
| 11010101000000110010 | 00x1 (CRm) | 11x (op2) | 11111 |

#### AUTIB1716 encoding (CRm == 0001 && op2 == 110)

```asm
AUTIB1716
```

#### AUTIBSP encoding (CRm == 0011 && op2 == 111)

```asm
AUTIBSP
```

#### AUTIBZ encoding (CRm == 0011 && op2 == 110)

```asm
AUTIBZ
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_NOP); end;

var d : integer;
var n : integer;
var source_is_sp : boolean = FALSE;
var autib1716 : boolean = FALSE;
let auth_combined : boolean = FALSE;

case CRm::op2 of
    when '0011 110' => // AUTIBZ
        d = 30;
        n = 31;
    when '0011 111' => // AUTIBSP
        d = 30;
        source_is_sp = TRUE;
    when '0001 110' => // AUTIB1716
        d = 17;
        n = 16;
        autib1716 = TRUE;
end;
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose source register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
if source_is_sp then
    if IsFeatureImplemented(FEAT_PAuth_LR) && PSTATE.PACM == '1' then
        X{64}(d) = AuthIB2(X{64}(d), SP{64}(), X{64}(16), auth_combined);
    else
        X{64}(d) = AuthIB(X{64}(d), SP{64}(), auth_combined);
    end;
else
    if IsFeatureImplemented(FEAT_PAuth_LR) && PSTATE.PACM == '1' && autib1716 then
        X{64}(d) = AuthIB2(X{64}(d), X{64}(n), X{64}(15), auth_combined);
    else
        X{64}(d) = AuthIB(X{64}(d), X{64}(n), auth_combined);
    end;
end;
```
