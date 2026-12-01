# PMOV (to vector) — Move predicate to vector

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/pmov_z_pi.html)

This instruction copies the source SVE predicate register elements into the destination vector register as a packed bitmap with one bit per predicate element, where bit value 0b1 represents a TRUE predicate element, and bit value 0b0 represents a FALSE predicate element.

Because the number of bits in an SVE predicate element scales with the vector element size, the behavior varies according to the specified element size.

- When the predicate element specifier is B, every bit in the predicate register is copied to the least-significant VL/8 bits of the destination vector register. The portion index, if specified, must be 0.
- When the predicate element specifier is H, every second bit in the predicate register is copied to the indexed block of VL/16 bits in the destination vector register, where the portion index is in the range 0 to 1, inclusive.
- When the predicate element specifier is S, every fourth bit in the predicate register is copied to the indexed block of VL/32 bits in the destination vector register, where the portion index is in the range 0 to 3, inclusive.
- When the predicate element specifier is D, every eighth bit in the predicate register is copied to the indexed block of VL/64 bits in the destination vector register, where the portion index is in the range 0 to 7, inclusive.

The portion index is optional, defaulting to 0 if omitted. When the index is zero, the instruction writes zeros to the most significant VL-(VL/esize) bits of the destination vector register. When a nonzero index is specified, the packed bitmap is inserted into the destination vector register, and the unindexed blocks remain unchanged.

It has encodings from 4 classes: Byte , Doubleword , Halfword and Word

### Byte class (FEAT_SVE2p1 || FEAT_SME2p1)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..17 | 16 | 15..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 00 (opc) | 1 | 01 | 01 (opc2) | 1 | 001110 | 0 | Pn | Zd |

#### Encoding

```asm
PMOV <Zd>, <Pn>.B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Pn);
let d : integer = UInt(Zd);
let esize : integer{} = 8;
let imm : integer = 0;
```

### Doubleword class (FEAT_SVE2p1 || FEAT_SME2p1)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..19 | 18..17 | 16 | 15..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 1 | i3h | 1 | 01 | i3l | 1 | 001110 | 0 | Pn | Zd |

#### Encoding

```asm
PMOV <Zd>{[<imm>]}, <Pn>.D
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Pn);
let d : integer = UInt(Zd);
let esize : integer{} = 64;
let imm : integer = UInt(i3h::i3l);
```

### Halfword class (FEAT_SVE2p1 || FEAT_SME2p1)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18 | 17 | 16 | 15..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 00 (opc) | 1 | 01 | 1 | i1 | 1 | 001110 | 0 | Pn | Zd |

#### Encoding

```asm
PMOV <Zd>{[<imm>]}, <Pn>.H
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Pn);
let d : integer = UInt(Zd);
let esize : integer{} = 16;
let imm : integer = UInt(i1);
```

### Word class (FEAT_SVE2p1 || FEAT_SME2p1)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..17 | 16 | 15..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 01 (opc) | 1 | 01 | i2 | 1 | 001110 | 0 | Pn | Zd |

#### Encoding

```asm
PMOV <Zd>{[<imm>]}, <Pn>.S
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Pn);
let d : integer = UInt(Zd);
let esize : integer{} = 32;
let imm : integer = UInt(i2);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<Pn>`**: Is the name of the source scalable predicate register, encoded in the "Pn" field.
- **`<imm>`**: For the "Doubleword" variant: is the optional portion index, in the range 0 to 7, defaulting to 0, encoded in the "i3h:i3l" fields.
- **`<imm>`**: For the "Halfword" variant: is the optional portion index, in the range 0 to 1, defaulting to 0, encoded in the "i1" field.
- **`<imm>`**: For the "Word" variant: is the optional portion index, in the range 0 to 3, defaulting to 0, encoded in the "i2" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let operand : bits(PL) = P{}(n);
var result : bits(VL);

if imm == 0 then
    result = Zeros{VL};
else
    result = Z{VL}(d);
end;

for e = 0 to elements-1 do
    result[(elements * imm) + e] = PredicateElement{PL}(operand, e, esize);
end;

Z{VL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
