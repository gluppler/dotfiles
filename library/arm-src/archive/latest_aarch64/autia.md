# AUTIA, AUTIA1716, AUTIASP, AUTIAZ, AUTIZA — Authenticate instruction address, using key A

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/autia.html)

This instruction authenticates an instruction address, using a modifier and key A.

If the authentication passes, the upper bits of the address are restored to enable subsequent use of the address. For information on behavior if the authentication fails, see *Faulting on pointer authentication*.

The address is:

- In the general-purpose register that is specified by \<Xd\> for `AUTIA` and `AUTIZA`.
- In X17, for `AUTIA1716`.
- In X30, for `AUTIASP` and `AUTIAZ`.

The modifier is:

- In the general-purpose register or stack pointer that is specified by \<Xn|SP\> for `AUTIA`.
- The value zero, for `AUTIZA` and `AUTIAZ`.
- In X16, for `AUTIA1716`.
- In SP, for `AUTIASP`.

If *FEAT_PAuth_LR* is implemented and PSTATE.PACM is 1, then `AUTIA1716` and `AUTIASP` include a second modifier that is:

- In X15, for `AUTIA1716`.
- In X16, for `AUTIASP`.

It has encodings from 2 classes: Integer and System

### Integer class (FEAT_PAuth)

| 31 | 30 | 29 | 28..21 | 20..16 | 15..14 | 13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 1 | 0 (S) | 11010110 | 00001 (opcode2) | 00 | Z | 100 | Rn | Rd |

#### AUTIA encoding (Z == 0)

```asm
AUTIA <Xd>, <Xn|SP>
```

#### AUTIZA encoding (Z == 1 && Rn == 11111)

```asm
AUTIZA <Xd>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;

let d : integer = UInt(Rd);
let n : integer = UInt(Rn);
let source_is_sp : boolean = Z == '0' && n == 31;
let autia1716 : boolean = FALSE;
let auth_combined : boolean = FALSE;
```

### System class (FEAT_PAuth)

| 31..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- |
| 11010101000000110010 | 00x1 (CRm) | 10x (op2) | 11111 |

#### AUTIA1716 encoding (CRm == 0001 && op2 == 100)

```asm
AUTIA1716
```

#### AUTIASP encoding (CRm == 0011 && op2 == 101)

```asm
AUTIASP
```

#### AUTIAZ encoding (CRm == 0011 && op2 == 100)

```asm
AUTIAZ
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_NOP); end;

var d : integer;
var n : integer;
var source_is_sp : boolean = FALSE;
var autia1716 : boolean = FALSE;
let auth_combined : boolean = FALSE;

case CRm::op2 of
    when '0011 100' => // AUTIAZ
        d = 30;
        n = 31;
    when '0011 101' => // AUTIASP
        d = 30;
        source_is_sp = TRUE;
    when '0001 100' => // AUTIA1716
        d = 17;
        n = 16;
        autia1716 = TRUE;
end;
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose source register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
if source_is_sp then
    if IsFeatureImplemented(FEAT_PAuth_LR) && PSTATE.PACM == '1' then
        X{64}(d) = AuthIA2(X{64}(d), SP{64}(), X{64}(16), auth_combined);
    else
        X{64}(d) = AuthIA(X{64}(d), SP{64}(), auth_combined);
    end;
else
    if IsFeatureImplemented(FEAT_PAuth_LR) && PSTATE.PACM == '1' && autia1716 then
        X{64}(d) = AuthIA2(X{64}(d), X{64}(n), X{64}(15), auth_combined);
    else
        X{64}(d) = AuthIA(X{64}(d), X{64}(n), auth_combined);
    end;
end;
```
