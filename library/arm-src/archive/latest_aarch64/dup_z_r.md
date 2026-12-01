# DUP (scalar) — Broadcast general-purpose register to vector elements (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/dup_z_r.html)

This instruction unconditionally broadcasts the general-purpose scalar source register into each element of the destination vector. This instruction is unpredicated.

This instruction is used by the alias [MOV (scalar, unpredicated)](mov_dup_z_r.md).

### SVE class (FEAT_SVE || FEAT_SME)

| 31..24 | 23..22 | 21..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- |
| 00000101 | size | 100000001110 | Rn | Zd |

#### 32-bit encoding (size != 11)

```asm
DUP <Zd>.<T>, <Wn|WSP>
```

#### 64-bit encoding (size == 11)

```asm
DUP <Zd>.D, <Xn|SP>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Rn);
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
- **`<Wn|WSP>`**: Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.
- **`<Xn|SP>`**: Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
var operand : bits(64);
if n == 31 then
    operand = SP{64}();
else
    operand = X{64}(n);
end;
var result : bits(VL);

for e = 0 to elements-1 do
    result[e*:esize] = operand[esize-1:0];
end;

Z{VL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
