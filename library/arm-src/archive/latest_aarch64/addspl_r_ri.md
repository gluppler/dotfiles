# ADDSPL — Add multiple of Streaming SVE predicate register size to scalar register

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/addspl_r_ri.html)

This instruction adds the Streaming SVE predicate register size in bytes multiplied by an immediate in the range -32 to 31 to the 64-bit source general-purpose register or current stack pointer and places the result in the 64-bit destination general-purpose register or current stack pointer.

This instruction does not require the PE to be in Streaming SVE mode.

### SME class (FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..16 | 15..12 | 11 | 10..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 0 | 1 (op) | 1 | Rn | 0101 | 1 | imm6 | Rd |

#### Encoding

```asm
ADDSPL <Xd|SP>, <Xn|SP>, #<imm>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
let n : integer = UInt(Rn);
let d : integer = UInt(Rd);
let imm : integer = SInt(imm6);
```

## Assembler Symbols

- **`<Xd|SP>`**: Is the 64-bit name of the destination general-purpose register or stack pointer, encoded in the "Rd" field.
- **`<Xn|SP>`**: Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.
- **`<imm>`**: Is the signed immediate operand, in the range -32 to 31, encoded in the "imm6" field.

## Operation

```asl
CheckSMEEnabled();
let SVL : integer = CurrentSVL();
let len : integer = imm * (SVL DIV 64);
let operand1 : bits(64) = if n == 31 then SP{64}() else X{64}(n);
let result : bits(64) = operand1 + len;

if d == 31 then
    SP{64}() = result;
else
    X{64}(d) = result;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
