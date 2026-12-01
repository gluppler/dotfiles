# DECD, DECH, DECW (vector) — Decrement vector by multiple of predicate constraint element count

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/decd_z_zs.html)

This instruction determines the number of Active elements implied by the named predicate constraint, multiplies that by an immediate in the range 1 to 16 inclusive, and then uses the result to decrement all destination vector elements.

The named predicate constraint limits the number of Active elements in a single predicate to:

- A fixed number (VL1 to VL256)
- The largest power of two (POW2)
- The largest multiple of three or four (MUL3 or MUL4)
- All available, implicitly a multiple of two (ALL).

Unspecified or out of range constraint encodings generate an empty predicate or zero element count rather than Undefined Instruction exception.

It has encodings from 3 classes: Doubleword , Halfword and Word

### Doubleword class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..16 | 15..14 | 13..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 11 (size) | 1 | 1 | imm4 | 11 | 000 | 1 (D) | pattern | Zdn |

#### Encoding

```asm
DECD <Zdn>.D{, <pattern>{, MUL #<imm>}}
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 64;
let dn : integer = UInt(Zdn);
let pat : bits(5) = pattern;
let imm : integer = UInt(imm4) + 1;
```

### Halfword class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..16 | 15..14 | 13..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 01 (size) | 1 | 1 | imm4 | 11 | 000 | 1 (D) | pattern | Zdn |

#### Encoding

```asm
DECH <Zdn>.H{, <pattern>{, MUL #<imm>}}
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 16;
let dn : integer = UInt(Zdn);
let pat : bits(5) = pattern;
let imm : integer = UInt(imm4) + 1;
```

### Word class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..16 | 15..14 | 13..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 10 (size) | 1 | 1 | imm4 | 11 | 000 | 1 (D) | pattern | Zdn |

#### Encoding

```asm
DECW <Zdn>.S{, <pattern>{, MUL #<imm>}}
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 32;
let dn : integer = UInt(Zdn);
let pat : bits(5) = pattern;
let imm : integer = UInt(imm4) + 1;
```

## Assembler Symbols

- **`<Zdn>`**: Is the name of the source and destination scalable vector register, encoded in the "Zdn" field.
- **`<pattern>`**: Is the optional pattern specifier, defaulting to ALL, encoded in "pattern":

  | pattern | \<pattern\> |
  | --- | --- |
  | 00000 | POW2 |
  | 00001 | VL1 |
  | 00010 | VL2 |
  | 00011 | VL3 |
  | 00100 | VL4 |
  | 00101 | VL5 |
  | 00110 | VL6 |
  | 00111 | VL7 |
  | 01000 | VL8 |
  | 01001 | VL16 |
  | 01010 | VL32 |
  | 01011 | VL64 |
  | 01100 | VL128 |
  | 01101 | VL256 |
  | 0111x | #uimm5 |
  | 1xx00 | #uimm5 |
  | 1x0x1 | #uimm5 |
  | 1x010 | #uimm5 |
  | 101x1 | #uimm5 |
  | 10110 | #uimm5 |
  | 11101 | MUL4 |
  | 11110 | MUL3 |
  | 11111 | ALL |
- **`<imm>`**: Is the immediate multiplier, in the range 1 to 16, defaulting to 1, encoded in the "imm4" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let count : integer = DecodePredCount(pat, esize);
let operand1 : bits(VL) = Z{}(dn);
var result : bits(VL);

for e = 0 to elements-1 do
    result[e*:esize] = operand1[e*:esize] - (count * imm);

end;
Z{VL}(dn) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
