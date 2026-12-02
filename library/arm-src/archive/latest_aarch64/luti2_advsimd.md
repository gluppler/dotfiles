# LUTI2 — Lookup table read with 2-bit indices

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/luti2_advsimd.html)

This instruction copies indexed 8-bit or 16-bit elements from the table vector to the destination vector using packed 2-bit indices from a segment of the source vector. A segment corresponds to a portion of the source vector that is consumed in order to fill the destination vector. The segment is selected by the vector segment index.

### Advanced SIMD class (FEAT_AdvSIMD && FEAT_LUT)

| 31 | 30 | 29..24 | 23..22 | 21 | 20..16 | 15 | 14..13 | 12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 (Q) | 001110 | 1x (op2) | 0 | Rm | 0 | len | op | 00 | Rn | Rd |

#### Byte encoding (op2 == 10 && op == 1)

```asm
LUTI2 <Vd>.16B, { <Vn>.16B }, <Vm>[<index>]
```

#### Halfword encoding (op2 == 11)

```asm
LUTI2 <Vd>.8H, { <Vn>.8H }, <Vm>[<index>]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_LUT) then
    EndOfDecode(Decode_UNDEF);
end;
if op2 == '10' && op == '0' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);

let isize : integer{} = 2;
let esize : integer{} = if op2 == '10' then 8 else 16;
let part : integer = if op2 == '10' then UInt(len) else UInt(len::op);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the SIMD&FP table register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the SIMD&FP source register, encoded in the "Rm" field.
- **`<index>`**: For the "Byte" variant: is the vector segment index, in the range 0 to 3, encoded in the "len" field.
- **`<index>`**: For the "Halfword" variant: is the vector segment index, in the range 0 to 7, encoded in the "len:op" fields.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let elements : integer = 128 DIV esize;
let ibase : integer = elements * part;
let indices : bits(128) = V{128}(m);
let table : bits(128)   = V{128}(n);
var result : bits(128);

for e = 0 to elements-1 do
    let index : integer = UInt(indices[(ibase + e)*:isize]);
    result[e*:esize] = table[index*:esize];
end;

V{128}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
