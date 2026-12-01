# SQCADD — Saturating complex integer add

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqcadd_z_zz.html)

This instruction adds the real and imaginary components of the integral complex numbers from the first source vector to the complex numbers from the second source vector that have first been rotated by 90 or 270 degrees in the direction from the positive real axis towards the positive imaginary axis, when considered in polar representation, equivalent to multiplying the complex numbers in the second source vector by ±j beforehand. The results are destructively placed in the corresponding elements of the first source vector. Each result element is saturated to the N-bit element's signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1. This instruction is unpredicated.

Each complex number is represented in a vector register as an even/odd pair of elements with the real part in the even-numbered element and the imaginary part in the odd-numbered element.

### SVE2 class (FEAT_SVE2 || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..17 | 16 | 15..14 | 13..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | size | 0 | 0000 | 1 (op) | 11 | 011 | rot | Zm | Zdn |

#### Encoding

```asm
SQCADD <Zdn>.<T>, <Zdn>.<T>, <Zm>.<T>, <const>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let m : integer = UInt(Zm);
let dn : integer = UInt(Zdn);
let sub_i : boolean = (rot == '0');
let sub_r : boolean = (rot == '1');
```

## Assembler Symbols

- **`<Zdn>`**: Is the name of the first source and destination scalable vector register, encoded in the "Zdn" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.
- **`<const>`**: Is the const specifier, encoded in "rot":

  | rot | \<const\> |
  | --- | --- |
  | 0 | #90 |
  | 1 | #270 |

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let pairs : integer = VL DIV (2 * esize);
let operand1 : bits(VL) = Z{}(dn);
let operand2 : bits(VL) = Z{}(m);
var result : bits(VL);

for p = 0 to pairs-1 do
    var acc_r : integer  = SInt(operand1[(2 * p + 0)*:esize]);
    var acc_i : integer  = SInt(operand1[(2 * p + 1)*:esize]);
    let elt2_r : integer = SInt(operand2[(2 * p + 0)*:esize]);
    let elt2_i : integer = SInt(operand2[(2 * p + 1)*:esize]);
    if sub_i then
        acc_r = acc_r - elt2_i;
        acc_i = acc_i + elt2_r;
    end;
    if sub_r then
        acc_r = acc_r + elt2_i;
        acc_i = acc_i - elt2_r;
    end;

    result[(2 * p + 0)*:esize] = SignedSat{esize}(acc_r);
    result[(2 * p + 1)*:esize] = SignedSat{esize}(acc_i);
end;

Z{VL}(dn) = result;
```

## Operational information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
