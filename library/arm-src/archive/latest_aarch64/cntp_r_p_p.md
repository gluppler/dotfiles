# CNTP (predicate) — Set scalar to count of true predicate elements

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cntp_r_p_p.html)

This instruction determines the number of Active and true elements in the source predicate and places the scalar result in the destination general-purpose register. Inactive predicate elements are not counted.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..16 | 15..14 | 13..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | size | 100 | 000 (opc) | 10 | Pg | 0 | Pn | Rd |

#### Encoding

```asm
CNTP <Xd>, <Pg>, <Pn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
let n : integer = UInt(Pn);
let d : integer = UInt(Rd);
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the destination general-purpose register, encoded in the "Rd" field.
- **`<Pg>`**: Is the name of the governing scalable predicate register, encoded in the "Pg" field.
- **`<Pn>`**: Is the name of the source scalable predicate register, encoded in the "Pn" field.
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
let operand : bits(PL) = P{}(n);
var sum : bits(64) = Zeros{};

for e = 0 to elements-1 do
    if (ActivePredicateElement{PL}(mask, e, esize)
         && ActivePredicateElement{PL}(operand, e, esize)) then
        sum = sum + 1;
    end;
end;
X{64}(d) = sum;
```

## Operational information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
