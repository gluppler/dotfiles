# ORR (vectors, unpredicated) — Bitwise inclusive OR (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/orr_z_zz.html)

This instruction performs a bitwise inclusive OR between the elements of the first source vector and the corresponding elements of the second source vector, and places the first in the corresponding elements of the destination vector. This instruction is unpredicated.

This instruction is used by the alias [MOV (vector, unpredicated)](mov_orr_z_zz.md).

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 01 (opc) | 1 | Zm | 001 | 100 | Zn | Zd |

#### Encoding

```asm
ORR <Zd>.D, <Zn>.D, <Zm>.D
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [MOV (vector, unpredicated)](mov_orr_z_zz.md) | `Zn == Zm` |

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let operand1 : bits(VL) = Z{}(n);
let operand2 : bits(VL) = Z{}(m);

Z{VL}(d) = operand1 OR operand2;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
