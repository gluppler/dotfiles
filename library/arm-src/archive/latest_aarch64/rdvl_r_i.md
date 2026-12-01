# RDVL — Read multiple of vector register size to scalar register

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/rdvl_r_i.html)

This instruction multiplies the current vector register size in bytes by an immediate in the range -32 to 31 and places the result in the 64-bit destination general-purpose register.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..16 | 15..12 | 11 | 10..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 1 | 0 (op) | 1 | 11111 (opc2) | 0101 | 0 | imm6 | Rd |

#### Encoding

```asm
RDVL <Xd>, #<imm>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let d : integer = UInt(Rd);
let imm : integer = SInt(imm6);
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the destination general-purpose register, encoded in the "Rd" field.
- **`<imm>`**: Is the signed immediate operand, in the range -32 to 31, encoded in the "imm6" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let len : integer = imm * (VL DIV 8);
X{64}(d) = len[63:0];
```
