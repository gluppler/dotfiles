# EXT — Extract vector from pair of vectors

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ext_z_zi.html)

This instruction copies the indexed byte up to the last byte of the first source vector to the bottom of the result vector, then fills the remainder of the result starting from the first byte of the second source vector. The result is destructively placed in the destination and first source vector, or constructively placed in the destination vector. This instruction is unpredicated.

An index that is greater than or equal to the vector length in bytes is treated as zero, resulting in the first source vector being copied to the result unchanged.

It has encodings from 2 classes: Constructive and Destructive

### Constructive class (FEAT_SVE2 || FEAT_SME)

| 31..29 | 28..25 | 24..23 | 22 | 21 | 20..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 10 | 1 | 1 | imm8h | 000 | imm8l | Zn | Zd |

#### Encoding

```asm
EXT <Zd>.B, { <Zn1>.B, <Zn2>.B }, #<imm>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8;
let dst : integer = UInt(Zd);
let s1 : integer = UInt(Zn);
let s2 : integer = (s1 + 1) MOD 32;
let position : integer{} = UInt(imm8h::imm8l) * 8;
```

### Destructive class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24..23 | 22 | 21 | 20..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 10 | 0 | 1 | imm8h | 000 | imm8l | Zm | Zdn |

#### Encoding

```asm
EXT <Zdn>.B, <Zdn>.B, <Zm>.B, #<imm>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8;
let dst : integer = UInt(Zdn);
let s1 : integer = dst;
let s2 : integer = UInt(Zm);
let position : integer{} = UInt(imm8h::imm8l) * 8;
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded in the "Zn" field.
- **`<Zn2>`**: Is the name of the second scalable vector register of the source multi-vector group, encoded in the "Zn" field.
- **`<imm>`**: Is the unsigned immediate operand, in the range 0 to 255, encoded in the "imm8h:imm8l" fields.
- **`<Zdn>`**: Is the name of the first source and destination scalable vector register, encoded in the "Zdn" field.
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let operand1 : bits(VL) = Z{}(s1);
let operand2 : bits(VL) = Z{}(s2);
var result : bits(VL);

let concat : bits(VL*2) = operand2 :: operand1;

if position >= VL then
    result = concat[VL-1:0];
else
    result = concat[(position+VL)-1:position];
end;

Z{VL}(dst) = result;
```

## Operational information

For the "Constructive" variant:

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.

For the "Destructive" variant:

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.

The destructive variant of this instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and the destructive variant of this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
