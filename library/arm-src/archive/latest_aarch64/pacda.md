# PACDA, PACDZA — Pointer Authentication Code for data address, using key A

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/pacda.html)

This instruction calculates and inserts a Pointer Authentication Code for a data address, using a modifier and key A.

The address is in the general-purpose register that is specified by \<Xd\>.

The modifier is:

- In the general-purpose register or stack pointer that is specified by \<Xn|SP\> for `PACDA`.
- The value zero, for `PACDZA`.

### Integer class (FEAT_PAuth)

| 31 | 30 | 29 | 28..21 | 20..16 | 15..14 | 13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 1 | 0 (S) | 11010110 | 00001 (opcode2) | 00 | Z | 010 | Rn | Rd |

#### PACDA encoding (Z == 0)

```asm
PACDA <Xd>, <Xn|SP>
```

#### PACDZA encoding (Z == 1 && Rn == 11111)

```asm
PACDZA <Xd>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;

var source_is_sp : boolean = FALSE;
let d : integer = UInt(Rd);
let n : integer = UInt(Rn);

if Z == '0' then // PACDA
    if n == 31 then source_is_sp = TRUE; end;
else // PACDZA
    if n != 31 then EndOfDecode(Decode_UNDEF); end;
end;
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn|SP>`**: Is the 64-bit name of the general-purpose source register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
if source_is_sp then
    X{64}(d) = AddPACDA(X{64}(d), SP{64}());
else
    X{64}(d) = AddPACDA(X{64}(d), X{64}(n));
end;
```
