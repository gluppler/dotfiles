# UMINV — Unsigned minimum reduction to scalar

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/uminv_r_p_z.html)

This instruction determines the unsigned minimum of the elements of the source vector, and places the result in the SIMD&FP scalar destination register. Inactive elements in the source vector are treated as the maximum unsigned integer for the element size.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..18 | 17 | 16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | size | 0 | 010 | 1 (op) | 1 (U) | 001 | Pg | Zn | Vd |

#### Encoding

```asm
UMINV <V><d>, <Pg>, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Vd);
let unsigned : boolean = TRUE;
```

## Assembler Symbols

- **`<V>`**: Is a width specifier, encoded in "size":

  | size | \<V\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<d>`**: Is the number [0-31] of the destination SIMD&FP register, encoded in the "Vd" field.
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let mask : bits(PL) = P{}(g);
let operand : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
var minimum : integer = if unsigned then (2^esize - 1) else (2^(esize-1) - 1);

for e = 0 to elements-1 do
    if ActivePredicateElement{PL}(mask, e, esize) then
        let opelt : bits(esize) = operand[e*:esize];
        let element : integer = if unsigned then UInt(opelt) else SInt(opelt);
        minimum = Min(minimum, element);

    end;
end;
V{esize}(d) = minimum[esize-1:0];
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
