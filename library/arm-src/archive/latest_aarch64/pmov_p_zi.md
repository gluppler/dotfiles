# PMOV (to predicate) — Move predicate from vector

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/pmov_p_zi.html)

This instruction copies a packed bitmap, where bit value 0b1 represents TRUE and bit value 0b0 represents FALSE, from a portion of the source vector register to elements of the destination SVE predicate register.

Because the number of bits in an SVE predicate element scales with the vector element size, the behavior varies according to the specified element size.

- When the predicate element specifier is B, each bit [N] from the least-significant VL/8 bits in the source vector register is copied to bit [N] of the destination predicate register. The portion index, if specified, must be 0.
- When the predicate element specifier is H, each bit [N] within the indexed block of VL/16 bits in the source vector register is copied to bit [N*2] of the destination predicate register, and the other bits in the predicate are set to zero. The portion index is in the range 0 to 1, inclusive.
- When the predicate element specifier is S, each bit [N] within the indexed block of VL/32 bits in the source vector register is copied to bit [N*4] of the destination predicate register, and the other bits in the predicate are set to zero. The portion index is in the range 0 to 3, inclusive.
- When the predicate element specifier is D, each bit [N] within the indexed block of VL/64 bits in the source vector register is copied to bit [N*8] of the destination predicate register, and the other bits in the predicate are set to zero. The portion index is in the range 0 to 7, inclusive.

The portion index is optional, defaulting to 0 if omitted.

It has encodings from 4 classes: Byte , Doubleword , Halfword and Word

### Byte class (FEAT_SVE2p1 || FEAT_SME2p1)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..17 | 16 | 15..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 00 (opc) | 1 | 01 | 01 (opc2) | 0 | 001110 | Zn | 0 | Pd |

#### Encoding

```asm
PMOV <Pd>.B, <Zn>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Zn);
let d : integer = UInt(Pd);
let esize : integer{} = 8;
let imm : integer = 0;
```

### Doubleword class (FEAT_SVE2p1 || FEAT_SME2p1)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..19 | 18..17 | 16 | 15..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 1 | i3h | 1 | 01 | i3l | 0 | 001110 | Zn | 0 | Pd |

#### Encoding

```asm
PMOV <Pd>.D, <Zn>{[<imm>]}
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Zn);
let d : integer = UInt(Pd);
let esize : integer{} = 64;
let imm : integer = UInt(i3h::i3l);
```

### Halfword class (FEAT_SVE2p1 || FEAT_SME2p1)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18 | 17 | 16 | 15..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 00 (opc) | 1 | 01 | 1 | i1 | 0 | 001110 | Zn | 0 | Pd |

#### Encoding

```asm
PMOV <Pd>.H, <Zn>{[<imm>]}
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Zn);
let d : integer = UInt(Pd);
let esize : integer{} = 16;
let imm : integer = UInt(i1);
```

### Word class (FEAT_SVE2p1 || FEAT_SME2p1)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..17 | 16 | 15..10 | 9..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 01 (opc) | 1 | 01 | i2 | 0 | 001110 | Zn | 0 | Pd |

#### Encoding

```asm
PMOV <Pd>.S, <Zn>{[<imm>]}
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Zn);
let d : integer = UInt(Pd);
let esize : integer{} = 32;
let imm : integer = UInt(i2);
```

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.
- **`<imm>`**: For the "Doubleword" variant: is the optional portion index, in the range 0 to 7, defaulting to 0, encoded in the "i3h:i3l" fields.
- **`<imm>`**: For the "Halfword" variant: is the optional portion index, in the range 0 to 1, defaulting to 0, encoded in the "i1" field.
- **`<imm>`**: For the "Word" variant: is the optional portion index, in the range 0 to 3, defaulting to 0, encoded in the "i2" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let operand : bits(VL) = Z{}(n);
var result : bits(PL);
let psize : integer{} = esize DIV 8;

for e = 0 to elements-1 do
    result[e*:psize] = ZeroExtend{psize}(operand[(elements * imm) + e]);
end;

P{PL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
