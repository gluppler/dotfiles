# UQINCW (vector) — Unsigned saturating increment vector by multiple of 32-bit predicate constraint element count

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/uqincw_z_zs.html)

This instruction determines the number of Active 32-bit elements implied by the named predicate constraint, multiplies that by an immediate in the range 1 to 16 inclusive, and then uses the result to increment all destination vector elements. The results are saturated to the 32-bit unsigned integer range.

The named predicate constraint limits the number of Active elements in a single predicate to:

- A fixed number (VL1 to VL256)
- The largest power of two (POW2)
- The largest multiple of three or four (MUL3 or MUL4)
- All available, implicitly a multiple of two (ALL).

Unspecified or out of range constraint encodings generate an empty predicate or zero element count rather than Undefined Instruction exception.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..16 | 15..14 | 13..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 10 (size) | 1 | 0 | imm4 | 11 | 00 | 0 (D) | 1 (U) | pattern | Zdn |

#### Encoding

```asm
UQINCW <Zdn>.S{, <pattern>{, MUL #<imm>}}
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

let unsigned : boolean = TRUE;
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
    let op1elt : bits(esize) = operand1[e*:esize];
    if unsigned then
        (result[e*:esize], -) = UnsignedSatQ{esize}(UInt(op1elt) + (count * imm));
    else
        (result[e*:esize], -) = SignedSatQ{esize}(SInt(op1elt) + (count * imm));
    end;
end;
Z{VL}(dn) = result;
```

## Operational information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
