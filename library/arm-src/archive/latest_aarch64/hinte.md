# HINTE — Hint instruction (extended)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/hinte.html)

This instruction is the extended instruction set space that is reserved for future architectural hint instructions. The encodings described here are not allocated in this revision of the architecture, and behave as NOPs. These encodings might be allocated to other hint functionality in future revisions of the architecture and therefore must not be used by software.

### System class (FEAT_HINTE)

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | L | 00 | imm3 | 0010 | imm7 | Rt |

#### Encoding (!(L == 0 && imm3 == 011 && Rt == 11111))

```asm
HINTE #<imm16>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_HINTE) then EndOfDecode(Decode_UNDEF); end;
```

## Assembler Symbols

- **`<imm16>`**: Is a 16-bit unsigned immediate, in the range 0 to 65535, excluding the values 12319 to 16383 in increments of 32, encoded in the "L:imm3:imm7:Rt" fields.

## Operation

```asl
return; // Do nothing
```
