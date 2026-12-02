# UQINCP (vector) — Unsigned saturating increment vector by count of true predicate elements

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/uqincp_z_p_z.html)

This instruction determines the number of true elements in the source predicate and then uses the result to increment all destination vector elements. The results are saturated to the element unsigned integer range.

The predicate size specifier may be omitted in assembler source code, but this is deprecated and will be prohibited in a future release of the architecture.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15..12 | 11 | 10..9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | size | 101 | 0 | 0 (D) | 1 (U) | 1000 | 0 | 00 (opc) | Pm | Zdn |

#### Encoding

```asm
UQINCP <Zdn>.<T>, <Pm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let m : integer = UInt(Pm);
let dn : integer = UInt(Zdn);
let unsigned : boolean = TRUE;
```

## Assembler Symbols

- **`<Zdn>`**: Is the name of the source and destination scalable vector register, encoded in the "Zdn" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Pm>`**: Is the name of the source scalable predicate register, encoded in the "Pm" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let operand1 : bits(VL) = Z{}(dn);
let operand2 : bits(PL) = P{}(m);
var result : bits(VL);
var count : integer = 0;

for e = 0 to elements-1 do
    if ActivePredicateElement{PL}(operand2, e, esize) then
        count = count + 1;
    end;
end;

for e = 0 to elements-1 do
    let opelt : bits(esize) = operand1[e*:esize];
    if unsigned then
        (result[e*:esize], -) = UnsignedSatQ{esize}(UInt(opelt) + count);
    else
        (result[e*:esize], -) = SignedSatQ{esize}(SInt(opelt) + count);
    end;
end;
Z{VL}(dn) = result;
```

## Operational information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
