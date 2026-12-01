# DECP (scalar) — Decrement scalar by count of true predicate elements

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/decp_r_p_r.html)

This instruction determines the number of true elements in the source predicate and then uses the result to decrement the scalar destination.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15..12 | 11 | 10..9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | size | 101 | 1 | 0 (op) | 1 (D) | 1000 | 1 | 00 (opc2) | Pm | Rdn |

#### Encoding

```asm
DECP <Xdn>, <Pm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let m : integer = UInt(Pm);
let dn : integer = UInt(Rdn);
```

## Assembler Symbols

- **`<Xdn>`**: Is the 64-bit name of the source and destination general-purpose register, encoded in the "Rdn" field.
- **`<Pm>`**: Is the name of the source scalable predicate register, encoded in the "Pm" field.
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
let operand1 : bits(64) = X{}(dn);
let operand2 : bits(PL) = P{}(m);
var count : integer = 0;

for e = 0 to elements-1 do
    if ActivePredicateElement{PL}(operand2, e, esize) then
        count = count + 1;
    end;
end;

X{64}(dn) = operand1 - count;
```

## Operational information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
