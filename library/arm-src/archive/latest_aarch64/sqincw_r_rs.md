# SQINCW (scalar) — Signed saturating increment scalar by multiple of 32-bit predicate constraint element count

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqincw_r_rs.html)

This instruction determines the number of Active 32-bit elements implied by the named predicate constraint, multiplies that by an immediate in the range 1 to 16 inclusive, and then uses the result to increment the scalar destination. The result is saturated to the source general-purpose register's signed integer range. A 32-bit saturated result is then sign-extended to 64 bits.

The named predicate constraint limits the number of Active elements in a single predicate to:

- A fixed number (VL1 to VL256)
- The largest power of two (POW2)
- The largest multiple of three or four (MUL3 or MUL4)
- All available, implicitly a multiple of two (ALL).

Unspecified or out of range constraint encodings generate an empty predicate or zero element count rather than Undefined Instruction exception.

It has encodings from 2 classes: 32-bit and 64-bit

### 32-bit class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..16 | 15..14 | 13..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 10 (size) | 1 | 0 (sf) | imm4 | 11 | 11 | 0 (D) | 0 (U) | pattern | Rdn |

#### Encoding

```asm
SQINCW <Xdn>, <Wdn>{, <pattern>{, MUL #<imm>}}
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 32;
let dn : integer = UInt(Rdn);
let pat : bits(5) = pattern;
let imm : integer = UInt(imm4) + 1;

let unsigned : boolean = FALSE;
let  ssize : integer{} = 32;
```

### 64-bit class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..16 | 15..14 | 13..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 10 (size) | 1 | 1 (sf) | imm4 | 11 | 11 | 0 (D) | 0 (U) | pattern | Rdn |

#### Encoding

```asm
SQINCW <Xdn>{, <pattern>{, MUL #<imm>}}
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 32;
let dn : integer = UInt(Rdn);
let pat : bits(5) = pattern;
let imm : integer = UInt(imm4) + 1;

let unsigned : boolean = FALSE;
let  ssize : integer{} = 64;
```

## Assembler Symbols

- **`<Xdn>`**: Is the 64-bit name of the source and destination general-purpose register, encoded in the "Rdn" field.
- **`<Wdn>`**: Is the 32-bit name of the source and destination general-purpose register, encoded in the "Rdn" field.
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
let count : integer = DecodePredCount(pat, esize);
let operand1 : bits(ssize) = X{}(dn);
var result : bits(ssize);
if unsigned then
    (result, -) = UnsignedSatQ{ssize}(UInt(operand1) + (count * imm));
else
    (result, -) = SignedSatQ{ssize}(SInt(operand1) + (count * imm));
end;
X{64}(dn) = Extend{64}(result, unsigned);
```
