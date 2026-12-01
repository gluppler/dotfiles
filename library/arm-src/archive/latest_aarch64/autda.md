# AUTDA, AUTDZA — Authenticate data address, using key A

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/autda.html)

This instruction authenticates a data address, using a modifier and key A.

The address is in the general-purpose register that is specified by \<Xd\>.

The modifier is:

- In the general-purpose register or stack pointer that is specified by \<Xn|SP\>, for `AUTDA`.
- The value zero, for `AUTDZA`.

If the authentication passes, the upper bits of the address are restored to enable subsequent use of the address. For information on behavior if the authentication fails, see *Faulting on pointer authentication*.

### Integer class (FEAT_PAuth)

| 31 | 30 | 29 | 28..21 | 20..16 | 15..14 | 13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 1 | 0 (S) | 11010110 | 00001 (opcode2) | 00 | Z | 110 | Rn | Rd |

#### AUTDA encoding (Z == 0)

```asm
AUTDA <Xd>, <Xn|SP>
```

#### AUTDZA encoding (Z == 1 && Rn == 11111)

```asm
AUTDZA <Xd>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;
let auth_combined : boolean = FALSE;

let d : integer = UInt(Rd);
let n : integer = UInt(Rn);

let source_is_sp : boolean = Z == '0' && n == 31;
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose source register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
if source_is_sp then
    X{64}(d) = AuthDA(X{64}(d), SP{64}(), auth_combined);
else
    X{64}(d) = AuthDA(X{64}(d), X{64}(n), auth_combined);
end;
```
