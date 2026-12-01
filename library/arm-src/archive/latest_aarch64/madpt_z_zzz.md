# MADPT — Multiply-add checked pointer vectors to multiplicand

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/madpt_z_zzz.html)

This instruction multiplies, with overflow check, the elements of the first and second source vectors and adds the results of multiplication, with pointer check, to elements of the third (addend) vector. The final results are destructively placed in the destination and first source (multiplicand) vector.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

### SVE2 class (FEAT_SVE && FEAT_CPA)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 0 | 11 (opc) | 0 | Zm | 1101 | 1 (o2) | 0 | Za | Zdn |

#### Encoding

```asm
MADPT <Zdn>.D, <Zm>.D, <Za>.D
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) || !IsFeatureImplemented(FEAT_CPA) then
    EndOfDecode(Decode_UNDEF);
end;
let dn : integer = UInt(Zdn);
let m : integer  = UInt(Zm);
let a : integer  = UInt(Za);
```

## Assembler Symbols

- **`<Zdn>`**: Is the name of the first source and destination scalable vector register, encoded in the "Zdn" field.
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.
- **`<Za>`**: Is the name of the third source scalable vector register, encoded in the "Za" field.

## Operation

```asl
CheckNonStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV 64;
let operand1 : bits(VL) = Z{}(dn);
let operand2 : bits(VL) = Z{}(m);
let operand3 : bits(VL) = Z{}(a);
var result : bits(VL);

for e = 0 to elements-1 do
    let element1 : integer = SInt(operand1[e*:64]);
    let element2 : integer = SInt(operand2[e*:64]);
    let product : integer = element1 * element2;
    let overflow : boolean = (product != SInt(product[63:0]));
    let addend : bits(64) = operand3[e*:64];
    result[e*:64] = PointerMultiplyAddCheck(addend + product, addend, overflow);
end;

Z{VL}(dn) = result;
```

## Operational information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
