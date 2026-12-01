# RDSVL — Read multiple of Streaming SVE vector register size to scalar register

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/rdsvl_r_i.html)

This instruction multiplies the Streaming SVE vector register size in bytes by an immediate in the range -32 to 31 and places the result in the 64-bit destination general-purpose register.

This instruction does not require the PE to be in Streaming SVE mode.

### SME class (FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..16 | 15..12 | 11 | 10..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 1 | 0 (op) | 1 | 11111 (opc2) | 0101 | 1 | imm6 | Rd |

#### Encoding

```asm
RDSVL <Xd>, #<imm>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
let d : integer = UInt(Rd);
let imm : integer = SInt(imm6);
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the destination general-purpose register, encoded in the "Rd" field.
- **`<imm>`**: Is the signed immediate operand, in the range -32 to 31, encoded in the "imm6" field.

## Operation

```asl
CheckSMEEnabled();
let SVL : integer = CurrentSVL();
let len : integer = imm * (SVL DIV 8);
X{64}(d) = len[63:0];
```
