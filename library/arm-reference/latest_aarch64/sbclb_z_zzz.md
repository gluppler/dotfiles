# SBCLB — Subtract with carry long (bottom)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sbclb_z_zzz.html)

This instruction subtracts the even-numbered elements of the first source vector and the inverted 1-bit carry from the least-significant bit of the odd-numbered elements of the second source vector from the even-numbered elements of the destination and accumulator vector. The 1-bit carry output is placed in the corresponding odd-numbered element of the destination vector.

### SVE2 class (FEAT_SVE2 || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..16 | 15..14 | 13..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | 1 | sz | 0 | Zm | 11 | 010 | 0 (T) | Zn | Zda |

#### Encoding

```asm
SBCLB <Zda>.<T>, <Zn>.<T>, <Zm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 32 << UInt(sz);
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let da : integer = UInt(Zda);
```

## Assembler Symbols

- **`<Zda>`**: Is the name of the third source and destination scalable vector register, encoded in the "Zda" field.
- **`<T>`**: Is the size specifier, encoded in "sz":

  | sz | \<T\> |
  | --- | --- |
  | 0 | S |
  | 1 | D |
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let pairs : integer = VL DIV (esize * 2);
let operand : bits(VL) = Z{}(n);
let carries : bits(VL) = Z{}(m);
var result : bits(VL) = Z{}(da);

for p = 0 to pairs-1 do
    let element1 : bits(esize) = result[(2*p + 0)*:esize];
    let element2 : bits(esize) = operand[(2*p + 0)*:esize];
    let carry_in : bit = carries[(2*p + 1)*:esize][0];

    let (res, nzcv) = AddWithCarry{esize}(element1, NOT(element2), carry_in);
    let carry_out : bit = nzcv[1];

    result[(2*p + 0)*:esize] = res;
    result[(2*p + 1)*:esize] = ZeroExtend{esize}(carry_out);
end;

Z{VL}(da) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
