# LASTA (scalar) — Extract element after last to general-purpose register

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/lasta_r_p_z.html)

This instruction extracts the element after the Last active element to a general-purpose register. If there is an Active element, the element after the Last active element modulo the number of elements from the final source vector register is extracted. If there are no Active elements, element zero is extracted. Then the extracted element is zero-extended and placed in the destination general-purpose register.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..17 | 16 | 15..14 | 13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | size | 1 | 0 | 000 | 0 (B) | 10 | 1 | Pg | Zn | Rd |

#### Encoding

```asm
LASTA <R><d>, <Pg>, <Zn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let rsize : integer{} = if esize < 64 then 32 else 64;
let g : integer = UInt(Pg);
let n : integer = UInt(Zn);
let d : integer = UInt(Rd);
let isBefore : boolean = FALSE;
```

## Assembler Symbols

- **`<R>`**: Is a width specifier, encoded in "size":

  | size | \<R\> |
  | --- | --- |
  | 00 | W |
  | 01 | W |
  | 10 | W |
  | 11 | X |
- **`<d>`**: Is the number [0-30] of the destination general-purpose register or the name ZR (31), encoded in the "Rd" field.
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
let operand : bits(VL) = Z{}(n);
var result : bits(rsize);
var last : integer = LastActiveElement{PL}(mask, esize);

if isBefore then
    if last < 0 then last = elements - 1; end;
else
    last = last + 1;
    if last >= elements then last = 0; end;
end;
result = ZeroExtend{rsize}(operand[last*:esize]);

X{rsize}(d) = result;
```

## Operational information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
