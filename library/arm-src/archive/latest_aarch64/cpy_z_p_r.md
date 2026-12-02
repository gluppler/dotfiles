# CPY (scalar) — Copy general-purpose register to vector elements (predicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cpy_z_p_r.html)

This instruction copies the general-purpose scalar source register to each Active element in the destination vector. Inactive elements in the destination vector register remain unmodified.

This instruction is used by the alias [MOV (scalar, predicated)](mov_cpy_z_p_r.md).

### SVE class (FEAT_SVE || FEAT_SME)

| 31..24 | 23..22 | 21..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 00000101 | size | 101000101 | Pg | Rn | Zd |

#### 32-bit encoding (size != 11)

```asm
CPY <Zd>.<T>, <Pg>/M, <Wn|WSP>
```

#### 64-bit encoding (size == 11)

```asm
CPY <Zd>.D, <Pg>/M, <Xn|SP>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let g : integer = UInt(Pg);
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
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
- **`<Wn|WSP>`**: Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.
- **`<Xn|SP>`**: Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let mask : bits(PL) = P{}(g);
var result : bits(VL) = Z{}(d);
if AnyActiveElement{PL}(mask, esize) then
    var operand1 : bits(64);
    if n == 31 then
        operand1 = SP{64}();
    else
        operand1 = X{64}(n);
    end;

    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            result[e*:esize] = operand1[esize-1:0];
        end;
    end;
end;

Z{VL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of this instruction.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
