# SETF8, SETF16 — Evaluation of 8-bit or 16-bit flag values

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/setf.html)

This instruction sets the PSTATE.NZV flags based on the value in the specified general-purpose register. `SETF8` treats the value as an 8-bit value. `SETF16` treats the value as a 16-bit value.

The PSTATE.C flag is not affected by these instructions.

### Integer class (FEAT_FlagM)

| 31 | 30 | 29 | 28..21 | 20..15 | 14 | 13..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 (sf) | 0 (op) | 1 (S) | 11010000 | 000000 (opcode2) | sz | 0010 | Rn | 0 (o3) | 1101 (mask) |

#### SETF8 encoding (sz == 0)

```asm
SETF8 <Wn>
```

#### SETF16 encoding (sz == 1)

```asm
SETF16 <Wn>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FlagM) then EndOfDecode(Decode_UNDEF); end;
let size : integer{} = 8 << UInt(sz);
let n : integer = UInt(Rn);
```

## Assembler Symbols

- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.

## Operation

```asl
let reg : bits(32) = X{32}(n);
PSTATE.N = reg[size-1];
PSTATE.Z = if reg[size-1:0] == Zeros{size} then '1' else '0';
PSTATE.V = reg[size] XOR reg[size-1];
//PSTATE.C unchanged;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
