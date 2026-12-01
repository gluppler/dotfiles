# LUTI4 — Lookup table read with 4-bit indices

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/luti4_advsimd.html)

This instruction copies indexed 8-bit or 16-bit elements from the one or two table vectors to the destination vector using packed 4-bit indices from a segment of the source vector. A segment corresponds to a portion of the source vector that is consumed in order to fill the destination vector. The segment is selected by the vector segment index.

### Advanced SIMD class (FEAT_AdvSIMD && FEAT_LUT)

| 31 | 30 | 29..24 | 23..22 | 21 | 20..16 | 15 | 14..13 | 12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 (Q) | 001110 | 01 (op2) | 0 | Rm | 0 | len | op | 00 | Rn | Rd |

#### Byte encoding (len == x1 && op == 0)

```asm
LUTI4 <Vd>.16B, { <Vn>.16B }, <Vm>[<index>]
```

#### Halfword encoding (op == 1)

```asm
LUTI4 <Vd>.8H, { <Vn1>.8H, <Vn2>.8H }, <Vm>[<index>]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_LUT) then
    EndOfDecode(Decode_UNDEF);
end;
if len[0] == '0' && op == '0' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);

let isize : integer{} = 4;
let esize : integer{} = 8 << UInt(op);
let ntblr : integer = 1 << UInt(op);
let part : integer = if op == '0' then UInt(len[1]) else UInt(len);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the SIMD&FP table register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the SIMD&FP source register, encoded in the "Rm" field.
- **`<index>`**: For the "Byte" variant: is the vector segment index, in the range 0 to 1, encoded in the "len\<1\>" field.
- **`<index>`**: For the "Halfword" variant: is the vector segment index, in the range 0 to 3, encoded in the "len" field.
- **`<Vn1>`**: Is the name of the first SIMD&FP table register, encoded in the "Rn" field.
- **`<Vn2>`**: Is the name of the second SIMD&FP table register, encoded as "Rn" plus 1 modulo 32.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let elements : integer = 128 DIV esize;
let ibase : integer = elements * part;
let indices : bits(128) = V{128}(m);
let table1 : bits(128)  = V{128}(n+0);
let table2 : bits(128)  = if ntblr == 2 then V{128}((n+1) MOD 32) else Zeros{128};
var result : bits(128);
var res : bits(esize);

for e = 0 to elements-1 do
    let index : integer = UInt(indices[(ibase + e)*:isize]);
    if index < elements then
        res = table1[index*:esize];
    else
        assert ntblr == 2;
        res = table2[(index - elements)*:esize];
    end;
    result[e*:esize] = res;
end;

V{128}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
