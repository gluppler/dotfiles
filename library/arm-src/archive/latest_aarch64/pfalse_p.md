# PFALSE — Set all predicate elements to false

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/pfalse_p.html)

This instruction sets all elements in the destination predicate to false.

For programmer convenience, an assembler must also accept predicate-as-counter register name for the destination predicate register.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21..20 | 19..16 | 15..14 | 13..11 | 10..9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | 0 (op) | 0 (S) | 01 | 1000 | 11 | 100 | 10 | 0000 | 0 | Pd |

#### Encoding

```asm
PFALSE <Pd>.B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let d : integer = UInt(Pd);
```

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
P{PL}(d) = Zeros{PL};
```
