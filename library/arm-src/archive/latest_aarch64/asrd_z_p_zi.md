# ASRD — Arithmetic shift right for divide by immediate (predicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/asrd_z_p_zi.html)

This instruction shifts right by immediate, preserving the sign bit, each Active element of the source vector, and destructively places the results in the corresponding elements of the source vector. The result rounds toward zero as in a signed division. The immediate shift amount is an unsigned value in the range 1 to number of bits per element. Inactive elements in the destination vector register remain unmodified.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..18 | 17 | 16 | 15..13 | 12..10 | 9..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | tszh | 0 | 0 | 01 (opc) | 0 (L) | 0 (U) | 100 | Pg | tszl | imm3 | Zdn |

#### Encoding

```asm
ASRD <Zdn>.<T>, <Pg>/M, <Zdn>.<T>, #<const>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let tsize : bits(4) = tszh::tszl;
if tsize == '0000' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << HighestSetBitNZ(tsize);
let g : integer = UInt(Pg);
let dn : integer = UInt(Zdn);
let shift : integer = (2 * esize) - UInt(tsize::imm3);
```

## Assembler Symbols

- **`<Zdn>`**: Is the name of the source and destination scalable vector register, encoded in the "Zdn" field.
- **`<T>`**: Is the size specifier, encoded in "(tszh :: tszl)":

  | tszh | tszl | \<T\> |
  | --- | --- | --- |
  | 00 | 00 | RESERVED |
  | 00 | 01 | B |
  | 00 | 1x | H |
  | 01 | xx | S |
  | 1x | xx | D |
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
- **`<const>`**: Is the immediate shift amount, in the range 1 to number of bits per element, encoded in "tszh:tszl:imm3".

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let mask : bits(PL) = P{}(g);
let operand1 : bits(VL) = Z{}(dn);
var result : bits(VL);

for e = 0 to elements-1 do
    if ActivePredicateElement{PL}(mask, e, esize) then
        var element1 : integer = SInt(operand1[e*:esize]);
        if element1 < 0 then
            element1 = element1 + ((1 << shift) - 1);
        end;
        result[e*:esize] = (element1 >> shift)[esize-1:0];
    else
        result[e*:esize] = operand1[e*:esize];
    end;
end;

Z{VL}(dn) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of this instruction.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
