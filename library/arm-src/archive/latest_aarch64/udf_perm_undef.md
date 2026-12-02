# UDF — Permanently undefined

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/udf_perm_undef.html)

This instruction generates an Undefined Instruction exception (*ESR_ELx*.EC = 0b000000). The encodings for `UDF` used in this section are defined as permanently **UNDEFINED**.

| 31 | 30..29 | 28..25 | 24..16 | 15..0 |
| --- | --- | --- | --- | --- |
| 0 | 00 | 0000 | 000000000 | imm16 |

#### Encoding

```asm
UDF #<imm>
```

#### Decode

```asl
// The imm16 field is ignored by hardware.
EndOfDecode(Decode_UNDEF);
```

## Assembler Symbols

- **`<imm>`**: is a 16-bit unsigned immediate, in the range 0 to 65535, encoded in the "imm16" field. The PE ignores the value of this constant.

## Operation

```asl
// No operation.
```
